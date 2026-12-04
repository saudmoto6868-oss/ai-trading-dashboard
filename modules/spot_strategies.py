"""Spot strategy registry (owner 2026-12-04: all strategies in one place, by timeframe).
Pure functions: candles in, a setup dict or None out. No network, no orders. Every strategy is 'not evidence'
until spot_backtest reports n >= 30 and |t| >= 3 after costs.

Rules shared by all:
- Closed candles only: the last (possibly forming) bar is dropped before any check (no repainting).
- Long only (spot cannot short). Stop is below entry, targets above it.
- A setup expires after expiry_bars closed bars if it has not triggered.
"""
from __future__ import annotations

import pandas as pd

from modules import spot_ind as I

NOT_EVIDENCE = "not evidence"


def _closed(df: pd.DataFrame) -> pd.DataFrame:
    return df.iloc[:-1].reset_index(drop=True) if df is not None and len(df) > 2 else pd.DataFrame()


def _setup(sid, side_ar, entry, stop, risk_mult_t1, risk_mult_t2, expiry, reason):
    r = entry - stop
    if r <= 0 or entry <= 0:
        return None
    return {"id": sid, "side": "buy", "side_ar": side_ar, "entry": round(entry, 8), "stop": round(stop, 8),
            "t1": round(entry + risk_mult_t1 * r, 8), "t2": round(entry + risk_mult_t2 * r, 8),
            "rr": risk_mult_t1, "expiry_bars": expiry, "reason": reason, "evidence": NOT_EVIDENCE}


def _ctx_up(df_ctx: pd.DataFrame) -> bool:
    c = _closed(df_ctx)
    if len(c) < 25:
        return False
    e20 = I.ema(c["close"], 20)
    return bool(c["close"].iloc[-1] > e20.iloc[-1])


# ---- scalp: pullback to EMA21 in an uptrend, close back above it (signal TF + context TF)
def _scalp(df_sig: pd.DataFrame, df_ctx: pd.DataFrame, sid: str, tf_label: str, ctx_label: str) -> dict | None:
    s = _closed(df_sig)
    if len(s) < 30 or not _ctx_up(df_ctx):
        return None
    c = s["close"]
    e9, e21 = I.ema(c, 9), I.ema(c, 21)
    rsi = I.rsi(c, 14)
    atr = I.atr(s, 14)
    if not (s["low"].iloc[-1] <= e21.iloc[-1] < c.iloc[-1]) or rsi[-1] < 45 or e9.iloc[-1] < e21.iloc[-1]:
        return None
    swing_low = float(s["low"].iloc[-6:].min())          # includes the signal bar: the pullback low is the swing
    stop = swing_low - 0.25 * float(atr[-1])
    return _setup(sid, f"سكالب {tf_label}: ارتداد على EMA21 فوق اتجاه {ctx_label}", float(c.iloc[-1]), stop, 1.5, 2.5, 8,
                  f"{ctx_label} فوق EMA20، و{tf_label} لمس EMA21 وقفل فوقه، RSI ≥ 45")


def scalp_15m(df15: pd.DataFrame, df1h: pd.DataFrame) -> dict | None:
    return _scalp(df15, df1h, "scalp_15m", "15m", "1H")


def scalp_5m(df5: pd.DataFrame, df15: pd.DataFrame) -> dict | None:
    return _scalp(df5, df15, "scalp_5m", "5m", "15m")


# ---- day (4h signal, 1d context): pullback to EMA20 in an uptrend
def day_4h(df4: pd.DataFrame, df1d: pd.DataFrame) -> dict | None:
    s = _closed(df4)
    if len(s) < 30 or not _ctx_up(df1d):
        return None
    c = s["close"]
    e20 = I.ema(c, 20)
    atr = I.atr(s, 14)
    if not (s["low"].iloc[-1] <= e20.iloc[-1] < c.iloc[-1]):
        return None
    stop = float(s["low"].iloc[-6:].min()) - 0.5 * float(atr[-1])   # includes the signal bar (pullback low)
    return _setup("day_4h", "يومي: ارتداد على EMA20 (4 ساعات) فوق اتجاه اليوم", float(c.iloc[-1]), stop, 1.5, 3.0, 6,
                  "1D فوق EMA20، و4H لمس EMA20 وقفل فوقه")


# ---- swing (1d signal, 1w context): breakout above the prior 20-day high
def swing_1d(df1d: pd.DataFrame, df1w: pd.DataFrame) -> dict | None:
    s = _closed(df1d)
    if len(s) < 25 or not _ctx_up(df1w):
        return None
    prior_high = float(s["high"].iloc[-21:-1].max())
    last = float(s["close"].iloc[-1])
    if last <= prior_high:
        return None
    atr = float(I.atr(s, 14)[-1])
    stop = last - 1.5 * atr
    return _setup("swing_1d", "سوينج: كسر أعلى 20 يوم (يومي) فوق اتجاه الأسبوع", last, stop, 2.0, 3.0, 5,
                  "إغلاق يومي فوق أعلى 20 يوم، والأسبوعي فوق EMA20")


# ---- monthly (1w signal): weekly close back above EMA20 after 4 weeks below it
def monthly_1w(df1w: pd.DataFrame) -> dict | None:
    s = _closed(df1w)
    if len(s) < 30:
        return None
    c = s["close"]
    e20 = I.ema(c, 20)
    below = (c.iloc[-5:-1] < e20.iloc[-5:-1]).all()
    if not below or c.iloc[-1] <= e20.iloc[-1]:
        return None
    stop = float(s["low"].iloc[-10:-1].min())
    return _setup("monthly_1w", "شهري: إغلاق أسبوعي فوق EMA20 بعد 4 أسابيع تحته", float(c.iloc[-1]), stop, 2.0, 4.0, 4,
                  "4 أسابيع تحت EMA20 ثم إغلاق فوقه")


REGISTRY = {
    "scalp_5m": {"fn": scalp_5m, "tfs": "5m (15m context)", "horizon_ar": "سكالب 5م→15م"},
    "scalp_15m": {"fn": scalp_15m, "tfs": "15m (1h context)", "horizon_ar": "سكالب 15م→1س"},
    "day_4h": {"fn": day_4h, "tfs": "4h (1d context)", "horizon_ar": "يومي 4س→1ي"},
    "swing_1d": {"fn": swing_1d, "tfs": "1d (1w context)", "horizon_ar": "سوينج 1ي→1أ"},
    "monthly_1w": {"fn": monthly_1w, "tfs": "1w", "horizon_ar": "شهري 1أ→1ش"},
}


def evaluate(sid: str, frames: dict) -> dict | None:
    """frames: {'15m': df, '1h': df, '4h': df, '1d': df, '1w': df}. Missing frames -> None (never guessed)."""
    if sid == "scalp_5m":
        return scalp_5m(frames.get("5m"), frames.get("15m")) if frames.get("5m") is not None and frames.get("15m") is not None else None
    if sid == "scalp_15m":
        return scalp_15m(frames.get("15m"), frames.get("1h")) if frames.get("15m") is not None and frames.get("1h") is not None else None
    if sid == "day_4h":
        return day_4h(frames.get("4h"), frames.get("1d")) if frames.get("4h") is not None and frames.get("1d") is not None else None
    if sid == "swing_1d":
        return swing_1d(frames.get("1d"), frames.get("1w")) if frames.get("1d") is not None and frames.get("1w") is not None else None
    if sid == "monthly_1w":
        return monthly_1w(frames.get("1w")) if frames.get("1w") is not None else None
    return None
