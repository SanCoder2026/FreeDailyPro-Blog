"""Order execution. AlpacaPaperBroker sends real orders to your Alpaca *paper* account;
SimBroker fills internally at the live price plus slippage (used when no Alpaca keys are set).
Either way the bot only ever uses its own $5,000 ledger, not the broker's full balance."""
from __future__ import annotations

import math
import os
import time
from dataclasses import dataclass


@dataclass
class Fill:
    symbol: str
    side: str      # buy / sell
    qty: float
    price: float
    broker: str


class SimBroker:
    name = "simulator"

    def __init__(self, slip_bps: float):
        self.slip = slip_bps / 1e4

    def order(self, symbol, side, qty, ref_price, session) -> Fill | None:
        px = ref_price * (1 + self.slip if side == "buy" else 1 - self.slip)
        return Fill(symbol, side, round(qty, 6), round(px, 4), self.name)


class AlpacaPaperBroker:
    name = "alpaca-paper"

    def __init__(self, cfg_exec: dict):
        from alpaca.trading.client import TradingClient
        self.c = TradingClient(os.environ["ALPACA_API_KEY"], os.environ["ALPACA_SECRET_KEY"], paper=True)
        self.cfg = cfg_exec

    def _submit(self, symbol, side, qty, ref_price, session):
        from alpaca.trading.enums import OrderSide, TimeInForce
        from alpaca.trading.requests import LimitOrderRequest, MarketOrderRequest
        s = OrderSide.BUY if side == "buy" else OrderSide.SELL
        if session == "regular":
            req = MarketOrderRequest(symbol=symbol, qty=qty, side=s, time_in_force=TimeInForce.DAY)
        else:  # extended hours require limit orders
            off = self.cfg["limit_offset_pct"]
            lim = round(ref_price * (1 + off if side == "buy" else 1 - off), 2)
            req = LimitOrderRequest(symbol=symbol, qty=qty, side=s, time_in_force=TimeInForce.DAY,
                                    limit_price=lim, extended_hours=True)
        return self.c.submit_order(req)

    def order(self, symbol, side, qty, ref_price, session) -> Fill | None:
        qty = round(qty, 6)
        try:
            o = self._submit(symbol, side, qty, ref_price, session)
        except Exception as e:  # e.g. fractional not allowed in this session → retry whole shares
            whole = math.floor(qty)
            print(f"[broker] order rejected ({e}); retrying with {whole} whole shares")
            if whole < 1:
                return None
            o = self._submit(symbol, side, whole, ref_price, session)
        deadline = time.time() + self.cfg["fill_wait_seconds"]
        def st(x):
            return getattr(x.status, "value", str(x.status)).lower()
        while time.time() < deadline:
            o = self.c.get_order_by_id(o.id)
            if st(o) in ("filled", "canceled", "rejected", "expired"):
                break
            time.sleep(2)
        filled = float(o.filled_qty or 0)
        if st(o) != "filled":
            try:
                self.c.cancel_order_by_id(o.id)
            except Exception:
                pass
            o = self.c.get_order_by_id(o.id)
            filled = float(o.filled_qty or 0)
        if filled <= 0:
            return None
        return Fill(symbol, side, filled, float(o.filled_avg_price), self.name)


def make_broker(cfg: dict):
    from .core import has_alpaca
    if has_alpaca():
        return AlpacaPaperBroker(cfg["execution"])
    return SimBroker(cfg["costs"]["slippage_bps_extended"])
