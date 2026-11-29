"""SOXL/SOXS self-learning trader — dashboard (Streamlit, phone-friendly).
Reads the bot's state files. On Streamlit Cloud it pulls fresh files from GitHub every 5 minutes
if GH_REPO (and GH_TOKEN for private repos) are set in the app's secrets; otherwise reads local files."""
import io
import json
import os
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import requests
import streamlit as st

st.set_page_config(page_title="SOXL/SOXS Auto-Trader", page_icon="📈", layout="wide")
ROOT = Path(__file__).parent
START, GOAL = 5000, 10000


def _secret(k):
    try:
        return st.secrets.get(k) or os.getenv(k)
    except Exception:
        return os.getenv(k)


REPO = _secret("GH_REPO") or "SanCoder2026/FreeDailyPro-Blog"
BRANCH = _secret("GH_BRANCH") or "soxl-bot-data"


@st.cache_data(ttl=300)
def fetch(path: str):
    """Bot state lives on the soxl-bot-data branch (public raw URLs, no token needed)."""
    try:
        r = requests.get(f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{path}", timeout=15)
        if r.status_code == 200:
            return r.text
    except Exception:
        pass
    p = ROOT / path
    return p.read_text() if p.exists() else None


@st.cache_data(ttl=300)
def list_reports():
    try:
        r = requests.get(f"https://api.github.com/repos/{REPO}/contents/reports?ref={BRANCH}", timeout=15)
        if r.status_code == 200:
            return sorted([x["name"] for x in r.json() if x["name"].endswith(".md")], reverse=True)
    except Exception:
        pass
    d = ROOT / "reports"
    return sorted([p.name for p in d.glob("*.md")], reverse=True) if d.exists() else []


def csv(name):
    t = fetch(f"state/{name}")
    return pd.read_csv(io.StringIO(t)) if t else pd.DataFrame()


def js(name, default=None):
    t = fetch(f"state/{name}")
    return json.loads(t) if t else default


ledger = js("ledger.json", {})
brain = js("brain.json", {})
eq, trades, sig, news = csv("equity.csv"), csv("trades.csv"), csv("signals.csv"), csv("news.csv")
bt_full, bt_oos = js("backtest_full.json", {}), js("backtest_oos.json", {})
log_t = fetch("state/learning_log.jsonl") or ""
learn_log = [json.loads(x) for x in log_t.splitlines() if x.strip()]

equity = float(eq.equity.iloc[-1]) if len(eq) else START
st.title("📈 SOXL / SOXS Self-Learning Trader")
mode = ledger.get("broker", "not started")
st.caption(f"Paper trading · engine: **{mode}** · last update: {ledger.get('updated', '—')} ET · "
           f"brain v{brain.get('version', 0)} · refreshes every 5 min")
if ledger.get("goal_reached"):
    st.success(f"🎯 Goal reached on {ledger['goal_reached'][:10]} — ready to discuss live trading.")

c1, c2, c3 = st.columns(3)
c1.metric("Paper equity", f"${equity:,.2f}", f"{equity / START - 1:+.2%}")
pos = ledger.get("position")
c2.metric("Position", pos["symbol"] if pos else "CASH", f"{pos['qty']:.3f} sh @ ${pos['entry_px']:.2f}" if pos else None)
c3.metric("Goal $10,000", f"{min(max((equity - START) / (GOAL - START), 0), 1):.0%}")
st.progress(min(max((equity - START) / (GOAL - START), 0.0), 1.0))

n = len(trades)
wins = trades[trades.pnl > 0] if n else trades
loss = trades[trades.pnl <= 0] if n else trades
k1, k2, k3, k4 = st.columns(4)
k1.metric("Win rate", f"{len(wins) / n:.0%}" if n else "—", f"{n} trades")
k2.metric("Avg win", f"${wins.pnl.mean():,.0f}" if len(wins) else "—")
k3.metric("Avg loss", f"${loss.pnl.mean():,.0f}" if len(loss) else "—")
dd = float((eq.equity / eq.equity.cummax() - 1).min()) if len(eq) else 0
k4.metric("Max drawdown", f"{dd:.1%}")
try:
    import numpy as _np
    _today = pd.Timestamp.now(tz="America/New_York").date().isoformat()
    _used = sum(1 for x in ledger.get("day_trades", []) if _np.busday_count(x, _today) < 5)
except Exception:
    _used = 0
st.caption(f"Rules: regular hours only (9:30–4:00 ET) · day trades used {_used}/3 in last 5 business days")

tabs = st.tabs(["Equity", "Trades", "🧠 Learning", "Backtest", "News", "Reports"])

with tabs[0]:
    if len(eq):
        e = eq.copy()
        e["ts"] = pd.to_datetime(e.ts, utc=True).dt.tz_convert("America/New_York")
        e["soxl_bh"] = START * e.bull_px / e.bull_px.iloc[0]
        fig = go.Figure()
        fig.add_scatter(x=e.ts, y=e.equity, name="Bot", line=dict(width=2.5))
        fig.add_scatter(x=e.ts, y=e.soxl_bh, name="SOXL buy & hold", line=dict(dash="dot"))
        fig.add_hline(y=GOAL, line_dash="dash", annotation_text="Goal $10k")
        fig.update_layout(height=380, margin=dict(l=0, r=0, t=10, b=0), legend=dict(orientation="h"))
        st.plotly_chart(fig, width="stretch")
    else:
        st.info("Paper trading starts on the first market-hours cycle (weekdays 4:00 am – 8:00 pm ET).")
    if len(sig):
        last = sig.iloc[-1]
        st.markdown(f"**Latest decision** ({last.ts}): blended signal **{last.raw:+.2f}** → "
                    f"{ {1: 'SOXL', -1: 'SOXS', 0: 'CASH'}[int(last.dir)] } at {last.frac:.0%} of equity · reason: {last.why}")

with tabs[1]:
    if n:
        t = trades.copy()
        t["pnl"] = t.pnl.round(2)
        t["pnl_pct"] = (t.pnl_pct * 100).round(2)
        st.dataframe(t[["side", "entry_time", "entry_px", "exit_time", "exit_px", "qty", "pnl", "pnl_pct", "reason", "bucket"]]
                     .iloc[::-1], width="stretch", hide_index=True)
        st.bar_chart(trades.reason.value_counts())
    else:
        st.info("No closed trades yet.")

with tabs[2]:
    if brain:
        st.subheader("Strategy weights (learned)")
        w = pd.Series(brain.get("weights", {}))
        st.bar_chart(w)
        st.subheader("Setups the bot has learned to avoid")
        st.write(brain.get("blocks") or "None yet — needs ≥20 trades in a setup before judging it.")
        hist = pd.DataFrame(brain.get("history", []))
        if len(hist):
            st.subheader("Out-of-sample score over time")
            st.line_chart(hist.set_index("ts")[["oos_score"]])
        with st.expander("Current parameters"):
            st.json(brain.get("params", {}))
    st.subheader("Learning log")
    for x in reversed(learn_log[-40:]):
        st.markdown(f"**{x['ts'][:16]}** · `{x['type']}` — {x['detail']}")
        if x.get("evidence"):
            with st.expander("evidence"):
                st.json(x["evidence"])

with tabs[3]:
    if bt_full:
        st.markdown("Walk-forward backtest on ~2 years of hourly bars incl. pre/post-market, $5,000 start, "
                    "with slippage. **Out-of-sample** = newest 25%, never used for tuning — the honest number.")
        rows = ["total_return", "buy_hold_soxl_return", "win_rate", "trades", "avg_win_usd", "avg_loss_usd",
                "profit_factor", "max_drawdown", "sharpe"]
        st.dataframe(pd.DataFrame({"Full period": bt_full, "Out-of-sample": bt_oos}).loc[rows], width="stretch")
        be = csv("backtest_equity.csv")
        if len(be):
            be = be.rename(columns={be.columns[0]: "date"})
            st.line_chart(be.set_index("date")[["equity", "soxl_buy_hold"]])
    else:
        st.info("Backtest runs nightly; first results appear after the first learning run.")

with tabs[4]:
    spend = js("llm_spend.json", {})
    if spend:
        budget = 100.0
        sp = float(spend.get("spent", 0))
        mode = "stopped" if sp >= 0.95 * budget else ("saver" if sp >= 0.8 * budget else "full")
        b1, b2, b3 = st.columns(3)
        b1.metric("Claude spend this cycle", f"${sp:,.2f}", f"since {spend.get('cycle_start', '?')}")
        b2.metric("Monthly budget", f"${budget:,.0f}", f"{sp / budget:.1%} used")
        b3.metric("Mode", mode, f"{spend.get('calls', 0)} calls")
        st.progress(min(sp / budget, 1.0))
        if spend.get("by_model"):
            st.dataframe(pd.DataFrame(spend["by_model"]).T, width="stretch")
    if len(news):
        nn = news.copy()
        nn["ts"] = pd.to_datetime(nn.ts, utc=True)
        st.line_chart(nn.set_index("ts")[["score", "event_risk"]])
        st.dataframe(nn[["ts", "score", "confidence", "event_risk", "drivers", "in_tokens", "out_tokens"]].iloc[::-1],
                     width="stretch", hide_index=True)
        st.caption(f"Claude tokens used for news so far: {int(nn.in_tokens.sum()):,} in / {int(nn.out_tokens.sum()):,} out")
    else:
        st.info("News scoring starts once ANTHROPIC_API_KEY is set.")

with tabs[5]:
    reps = list_reports()
    if reps:
        pick = st.selectbox("Report", reps)
        st.markdown(fetch(f"reports/{pick}") or "")
    else:
        st.info("Daily learning reports appear after the first nightly run; Claude's weekly review on Saturdays.")

if st.button("🔄 Refresh now"):
    st.cache_data.clear()
    st.rerun()
