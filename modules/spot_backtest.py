"""Spot strategy backtest (owner 2026-12-04): long only, closed bars, fees + slippage from spot_config.
Uses the SAME strategy functions as the live tab (spot_strategies.evaluate) and the SAME follow-up rules
(spot_follow), so a backtest result describes what the tab would have shown.
Evidence rule: 'evidence' only with n >= 30 and |t| >= 3 after costs. Otherwise 'not evidence'.
Mock/synthetic tested only in this sandbox: no exchange data is reachable here."""
from __future__ import annotations

import math

import pandas as pd

from modules import spot_config as C
from modules import spot_follow as F
from modules import spot_strategies as S

MIN_N, MIN_T = 30, 3.0


def evidence(n: int, t: float | None) -> str:
    return "evidence" if (n >= MIN_N and t is not None and abs(t) >= MIN_T) else "not evidence"


def _stats(rs: list[float]) -> dict:
    n = len(rs)
    if n == 0:
        return {"n": 0, "mean_R": None, "win_pct": None, "t": None, "label": "not evidence"}
    m = sum(rs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in rs) / (n - 1)) if n > 1 else 0.0
    t = m / (sd / math.sqrt(n)) if sd > 0 else None
    return {"n": n, "mean_R": round(m, 3), "win_pct": round(100 * sum(1 for x in rs if x > 0) / n, 1),
            "t": None if t is None else round(t, 2), "label": evidence(n, t)}


def run(sid: str, sig: pd.DataFrame, ctx: dict, preset: str = "binance_base", slippage: float = C.SLIPPAGE_DEFAULT) -> dict:
    """sig: the signal timeframe bars (oldest first). ctx: {'1h': df, '1d': df, ...} other timeframes (oldest first).
    Entry is the bar AFTER the signal (no look-ahead). Cost is charged on entry and exit, as R units."""
    rs, rows = [], []
    cost = C.round_trip_cost(preset, slippage)
    for i in range(30, len(sig) - 1):
        frames = {"sig_tf": sig.iloc[: i + 1].reset_index(drop=True)}
        t_now = sig["time"].iloc[i]
        for k, v in ctx.items():
            frames[k] = v[v["time"] <= t_now].reset_index(drop=True)
        frames_map = _map_frames(sid, frames)
        setup = S.evaluate(sid, frames_map)
        if not setup:
            continue
        st = F.new(setup, str(t_now))
        future = [{"time": str(sig["time"].iloc[j]), "high": sig["high"].iloc[j], "low": sig["low"].iloc[j], "close": sig["close"].iloc[j]}
                  for j in range(i + 1, len(sig))]
        st = F.run(st, future)
        cost_R = cost * setup["entry"] / (setup["entry"] - setup["stop"])
        r = F.outcome_R(st, cost_R)
        if r is None:
            continue
        rs.append(r)
        rows.append({"time": str(t_now), "state": st["state"], "R": round(r, 3)})
    out = _stats(rs)
    out.update({"id": sid, "preset": preset, "slippage": slippage, "trades": rows[-50:]})
    return out


def _map_frames(sid: str, frames: dict) -> dict:
    """Map the generic frames to the names each strategy expects (signal TF + its context TF)."""
    sig = frames.get("sig_tf")
    if sid == "scalp_5m":
        return {"5m": sig, "15m": frames.get("15m")}
    if sid == "scalp_15m":
        return {"15m": sig, "1h": frames.get("1h")}
    if sid == "day_4h":
        return {"4h": sig, "1d": frames.get("1d")}
    if sid == "swing_1d":
        return {"1d": sig, "1w": frames.get("1w")}
    if sid == "monthly_1w":
        return {"1w": sig}
    return {}
