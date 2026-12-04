"""Follow-up state machine for Spot ideas (owner 2026-12-04). Pure transitions + a small JSON store.

States: waiting -> triggered -> t1_hit -> (t2_hit | be_exit | stopped); waiting -> expired | invalidated.
Rules (long only, applied bar by bar on CLOSED bars only):
- waiting: a limit at entry fills when a bar's low reaches entry. Expires after expiry_bars bars.
  A close below the stop before triggering = invalidated (the idea is dead).
- triggered: a low at or below stop = stopped (stop first, if both stop and target are in one bar).
- t1_hit: stop is moved to entry (suggestion only). Low at entry = be_exit. High at t2 = t2_hit.
Nothing here places an order. It only records what the plan would have done.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORE = ROOT / "data" / "spot" / "open_setups.json"
TERMINAL = {"expired", "invalidated", "stopped", "be_exit", "t2_hit"}


def new(setup: dict, opened_at: str) -> dict:
    return {**setup, "state": "waiting", "opened_at": opened_at, "bars_seen": 0, "stop_now": setup["stop"], "log": []}


def _log(st, what, bar_time):
    st["log"].append({"at": bar_time, "what": what})


def step(st: dict, bar: dict) -> dict:
    """bar = {'time', 'high', 'low', 'close'} (closed). Returns the updated copy; terminal states never change."""
    st = dict(st, log=list(st.get("log", [])))
    if st["state"] in TERMINAL:
        return st
    t, hi, lo, cl = bar["time"], float(bar["high"]), float(bar["low"]), float(bar["close"])
    st["bars_seen"] += 1
    if st["state"] == "waiting":
        if cl < st["stop"]:
            st["state"] = "invalidated"; _log(st, "close under stop before entry", t)
        elif lo <= st["entry"]:
            st["state"] = "triggered"; _log(st, "entry filled", t)
            if lo <= st["stop"]:                       # same bar: stop first (conservative)
                st["state"] = "stopped"; _log(st, "stop hit on the fill bar", t)
            elif hi >= st["t1"]:
                st["state"] = "t1_hit"; st["stop_now"] = st["entry"]; _log(st, "T1 reached on the fill bar; stop to entry", t)
        elif st["bars_seen"] >= st["expiry_bars"]:
            st["state"] = "expired"; _log(st, "not triggered in time", t)
        return st
    if st["state"] == "triggered":
        if lo <= st["stop_now"]:
            st["state"] = "stopped"; _log(st, "stop hit", t)
        elif hi >= st["t1"]:
            st["state"] = "t1_hit"; st["stop_now"] = st["entry"]; _log(st, "T1 reached; stop to entry (suggestion)", t)
        return st
    if st["state"] == "t1_hit":
        if hi >= st["t2"]:
            st["state"] = "t2_hit"; _log(st, "T2 reached", t)
        elif lo <= st["stop_now"]:
            st["state"] = "be_exit"; _log(st, "back to entry after T1", t)
    return st


def run(st: dict, bars: list[dict]) -> dict:
    for b in bars:
        st = step(st, b)
        if st["state"] in TERMINAL:
            break
    return st


def outcome_R(st: dict, cost_R: float = 0.0) -> float | None:
    """Result in R after cost_R (cost converted to R by the caller). None = not a trade yet or still open.
    Counted: stopped (at stop_now), be_exit (at entry), t2_hit (at T2). Not counted: expired, invalidated, open."""
    r = st["entry"] - st["stop"]
    if r <= 0:
        return None
    exit_px = {"stopped": st["stop_now"], "be_exit": st["stop_now"], "t2_hit": st["t2"]}.get(st["state"])
    if exit_px is None:
        return None
    return (exit_px - st["entry"]) / r - cost_R


def load(path: Path = STORE) -> list[dict]:
    try:
        return json.loads(Path(path).read_text(encoding="utf8"))
    except Exception:
        return []                                     # missing or corrupt file = empty list, never a crash


def save(rows: list[dict], path: Path = STORE) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf8")
    os.replace(tmp, p)                                # atomic on the same filesystem
