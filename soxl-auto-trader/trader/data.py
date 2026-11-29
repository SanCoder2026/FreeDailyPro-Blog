"""Market data: hourly bars (yfinance, free) + latest price (Alpaca if keys, else yfinance)."""
from __future__ import annotations

import os
import time

import pandas as pd

from .core import ET, has_alpaca


def _norm(df: pd.DataFrame) -> pd.DataFrame:
    df = df.rename(columns=str.lower)[["open", "high", "low", "close", "volume"]].dropna(subset=["close"])
    idx = df.index
    idx = idx.tz_localize("UTC") if idx.tz is None else idx
    df.index = idx.tz_convert(ET)
    return df[~df.index.duplicated(keep="last")].sort_index()


def fetch_bars(symbols: list[str], interval="1h", days=729, prepost=True, retries=3) -> dict[str, pd.DataFrame]:
    import yfinance as yf
    out: dict[str, pd.DataFrame] = {}
    for sym in symbols:
        for attempt in range(retries):
            try:
                df = yf.Ticker(sym).history(period=f"{days}d", interval=interval, prepost=prepost,
                                             auto_adjust=True, actions=False)
                if len(df):
                    out[sym] = _norm(df)
                    break
            except Exception as e:  # network hiccup / rate limit
                print(f"[data] {sym} attempt {attempt+1} failed: {e}")
            time.sleep(2 * (attempt + 1))
        if sym not in out:
            raise RuntimeError(f"no data for {sym}")
    return out


def aligned_pair(bars: dict[str, pd.DataFrame], bull: str, bear: str) -> pd.DataFrame:
    """One frame with bull_* and bear_* columns on common timestamps."""
    a = bars[bull].add_prefix("bull_")
    b = bars[bear].add_prefix("bear_")
    return a.join(b, how="inner").dropna()


def latest_price(sym: str) -> tuple[float, pd.Timestamp]:
    """Most recent trade price and its timestamp (ET)."""
    if has_alpaca():
        try:
            from alpaca.data.historical import StockHistoricalDataClient
            from alpaca.data.requests import StockLatestTradeRequest
            c = StockHistoricalDataClient(os.environ["ALPACA_API_KEY"], os.environ["ALPACA_SECRET_KEY"])
            t = c.get_stock_latest_trade(StockLatestTradeRequest(symbol_or_symbols=sym))[sym]
            ts = pd.Timestamp(t.timestamp).tz_convert(ET)
            return float(t.price), ts
        except Exception as e:
            print(f"[data] alpaca latest trade failed for {sym}: {e}; using yfinance")
    import yfinance as yf
    df = yf.Ticker(sym).history(period="1d", interval="1m", prepost=True, auto_adjust=True)
    if not len(df):
        df = yf.Ticker(sym).history(period="5d", interval="1m", prepost=True, auto_adjust=True)
    df = _norm(df)
    return float(df["close"].iloc[-1]), df.index[-1]
