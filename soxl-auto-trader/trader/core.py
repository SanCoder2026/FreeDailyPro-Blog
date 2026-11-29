"""Shared config, paths and small state helpers."""
from __future__ import annotations

import json
import os
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

ROOT = Path(__file__).resolve().parent.parent
STATE = Path(os.getenv("TRADER_STATE", ROOT / "state"))
REPORTS = Path(os.getenv("TRADER_REPORTS", ROOT / "reports"))
ET = ZoneInfo("America/New_York")

STATE.mkdir(exist_ok=True)
REPORTS.mkdir(exist_ok=True)


def load_config() -> dict:
    with open(ROOT / "config.yaml") as f:
        return yaml.safe_load(f)


def now_et() -> datetime:
    return datetime.now(ET)


def session_of(ts: datetime) -> str:
    """pre / regular / post / closed (weekends + overnight). Holidays are caught by data staleness."""
    ts = ts.astimezone(ET)
    if ts.weekday() >= 5:
        return "closed"
    m = ts.hour * 60 + ts.minute
    if 4 * 60 <= m < 9 * 60 + 30:
        return "pre"
    if 9 * 60 + 30 <= m < 16 * 60:
        return "regular"
    if 16 * 60 <= m < 20 * 60:
        return "post"
    return "closed"


def read_json(name: str, default):
    p = STATE / name
    if p.exists():
        try:
            return json.loads(p.read_text())
        except Exception:
            return default
    return default


def write_json(name: str, obj) -> None:
    (STATE / name).write_text(json.dumps(obj, indent=2, default=str))


def append_jsonl(name: str, obj) -> None:
    with open(STATE / name, "a") as f:
        f.write(json.dumps(obj, default=str) + "\n")


def read_jsonl(name: str) -> list[dict]:
    p = STATE / name
    if not p.exists():
        return []
    out = []
    for line in p.read_text().splitlines():
        try:
            out.append(json.loads(line))
        except Exception:
            pass
    return out


def has_alpaca() -> bool:
    return bool(os.getenv("ALPACA_API_KEY") and os.getenv("ALPACA_SECRET_KEY"))


def has_claude() -> bool:
    return bool(os.getenv("ANTHROPIC_API_KEY"))


def log_learning(kind: str, detail: str, evidence: dict | None = None) -> None:
    append_jsonl("learning_log.jsonl", {
        "ts": now_et().isoformat(timespec="seconds"),
        "type": kind, "detail": detail, "evidence": evidence or {},
    })


def claude_call(model: str, max_tokens: int, messages: list, system: str | None = None):
    """One Claude call, token-lean: extended thinking off where supported. Returns (text, usage)."""
    import anthropic
    client = anthropic.Anthropic()
    kw = dict(model=model, max_tokens=max_tokens, messages=messages)
    if system:
        kw["system"] = system
    try:
        msg = client.messages.create(thinking={"type": "disabled"}, **kw)
    except anthropic.BadRequestError:
        msg = client.messages.create(**kw)
    text = "".join(getattr(b, "text", "") for b in msg.content if getattr(b, "type", "") == "text")
    return text, msg.usage
