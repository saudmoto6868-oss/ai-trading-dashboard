"""Independent, auditable order-flow measurements for 6868 X.

These are descriptive heuristics, not trade signals or probabilities. The
module consumes executed prints and OHLCV candles; it does not alter Footprint
or the Workspace rendering pipeline.
"""
from __future__ import annotations

import math
from typing import Any

import numpy as np
import pandas as pd


TRADE_COLUMNS = {"ts", "price", "size", "side"}
CANDLE_COLUMNS = {"open", "high", "low", "close", "volume"}


def _require_columns(frame: pd.DataFrame, required: set[str], label: str) -> None:
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"{label} missing columns: {', '.join(sorted(missing))}")


def _positive(value: float, name: str) -> float:
    value = float(value)
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be a finite positive number")
    return value


def _clean_trades(trades: pd.DataFrame) -> pd.DataFrame:
    _require_columns(trades, TRADE_COLUMNS, "trades")
    if trades.empty:
        return trades.copy()
    t = trades.copy()
    for col in ("ts", "price", "size"):
        t[col] = pd.to_numeric(t[col], errors="coerce")
    t["side"] = t["side"].astype(str).str.lower()
    valid = (
        np.isfinite(t[["ts", "price", "size"]]).all(axis=1)
        & (t["price"] > 0)
        & (t["size"] > 0)
        & t["side"].isin(("buy", "sell"))
    )
    return t.loc[valid].sort_values("ts").reset_index(drop=True)


def volume_profile(trades: pd.DataFrame, tick: float, big_mult: float = 3.0) -> dict:
    """Aggregate executed volume and signed delta into tick-sized price bins."""
    tick = _positive(tick, "tick")
    big_mult = _positive(big_mult, "big_mult")
    t = _clean_trades(trades)
    if t.empty:
        return {"poc": None, "total": 0.0, "bins": [], "big": []}

    px = np.floor(t["price"].to_numpy(dtype=float) / tick + 0.5) * tick
    sz = t["size"].to_numpy(dtype=float)
    sgn = np.where(t["side"].to_numpy() == "buy", 1.0, -1.0)
    df = pd.DataFrame({"px": px, "vol": sz, "delta": sz * sgn})
    grouped = df.groupby("px", sort=True).agg(
        vol=("vol", "sum"), delta=("delta", "sum")
    ).reset_index()
    median = float(grouped.loc[grouped["vol"] > 0, "vol"].median())
    grouped["big"] = grouped["vol"] >= big_mult * median
    # idxmax is deterministic because bins are sorted ascending (lowest wins ties).
    poc = float(grouped.loc[grouped["vol"].idxmax(), "px"])
    bins = [
        {"price": float(r.px), "vol": float(r.vol), "delta": float(r.delta), "big": bool(r.big)}
        for r in grouped.itertuples()
    ]
    return {
        "poc": poc,
        "total": float(grouped["vol"].sum()),
        "bins": bins,
        "big": [row for row in bins if row["big"]],
    }


def absorption_events(
    trades: pd.DataFrame,
    window_s: float = 60.0,
    vol_mult: float = 3.0,
    range_pct: float = 0.05,
    min_prints: int = 4,
    tick: float = 0.01,
) -> list[dict]:
    """Find heavy one-price trading in a low-range, non-overlapping time window.

    strength_pct is that level's share of window volume, never a win probability.
    Aggressor direction is only a candidate interpretation; "unclear" is retained
    whenever prints and price progress do not support a directional reading.
    """
    window_s = _positive(window_s, "window_s")
    vol_mult = _positive(vol_mult, "vol_mult")
    range_pct = _positive(range_pct, "range_pct")
    tick = _positive(tick, "tick")
    if isinstance(min_prints, bool) or int(min_prints) != min_prints or min_prints < 1:
        raise ValueError("min_prints must be a positive integer")

    t = _clean_trades(trades)
    if t.empty:
        return []
    t["bucket"] = np.floor(t["ts"].to_numpy(dtype=float) / window_s).astype(np.int64)
    out: list[dict] = []
    for bucket, window in t.groupby("bucket", sort=True):
        if len(window) < min_prints:
            continue
        high, low = float(window["price"].max()), float(window["price"].min())
        mid = (high + low) / 2
        if mid <= 0 or (high - low) / mid * 100 > range_pct:
            continue
        window = window.assign(
            px=np.floor(window["price"].to_numpy(dtype=float) / tick + 0.5) * tick
        )
        level_volume = window.groupby("px")["size"].sum()
        if level_volume.empty or float(level_volume.max()) <= 0:
            continue
        median = float(level_volume.median())
        if median <= 0 or float(level_volume.max()) < vol_mult * median:
            continue

        level = float(level_volume.idxmax())
        at_level = window[window["px"] == level]
        buy = float(at_level.loc[at_level["side"] == "buy", "size"].sum())
        sell = float(at_level.loc[at_level["side"] == "sell", "size"].sum())
        total = float(window["size"].sum())
        first, last = float(window["price"].iloc[0]), float(window["price"].iloc[-1])
        if sell > buy and last >= first:
            side = "bullish"
        elif buy > sell and last <= first:
            side = "bearish"
        else:
            side = "unclear"
        out.append({
            "ts": float(bucket * window_s),
            "level": level,
            "strength_pct": round(100 * float(level_volume.max()) / total, 2) if total > 0 else 0.0,
            "ratio_vs_median": round(float(level_volume.max()) / median, 2),
            "side": side,
            "range_pct": round((high - low) / mid * 100, 4),
            "prints": int(len(window)),
        })
    return out


def order_blocks(
    candles: pd.DataFrame,
    atr_n: int = 14,
    impulse_atr: float = 1.5,
    break_n: int = 10,
    rank_n: int = 100,
) -> list[dict]:
    """Find the last strictly opposite candle before a range-breaking impulse.

    Output indices refer to the input row order. Strength is a historical
    percentile composite (volume and displacement), not a probability. The
    mitigated flag is retrospective over bars following the impulse.
    """
    _require_columns(candles, CANDLE_COLUMNS, "candles")
    for name, value in (("atr_n", atr_n), ("break_n", break_n), ("rank_n", rank_n)):
        if isinstance(value, bool) or int(value) != value or value < 1:
            raise ValueError(f"{name} must be a positive integer")
    impulse_atr = _positive(impulse_atr, "impulse_atr")
    c = candles.reset_index(drop=True).copy()
    if c.empty:
        return []
    for col in CANDLE_COLUMNS:
        c[col] = pd.to_numeric(c[col], errors="coerce")
    if not np.isfinite(c[list(CANDLE_COLUMNS)]).all().all():
        raise ValueError("candles contain missing or non-finite OHLCV values")
    if (c["volume"] < 0).any() or (c["high"] < c["low"]).any():
        raise ValueError("candles contain invalid volume or OHLC ranges")
    if len(c) < max(atr_n, break_n) + 2:
        return []

    high, low, close, open_, volume = (
        c["high"], c["low"], c["close"], c["open"], c["volume"]
    )
    true_range = pd.concat(
        [high - low, (high - close.shift()).abs(), (low - close.shift()).abs()],
        axis=1,
    ).max(axis=1)
    atr = true_range.rolling(atr_n, min_periods=atr_n).mean()
    body = (close - open_).abs()
    out: list[dict] = []

    for i in range(max(atr_n, break_n) + 1, len(c)):
        current_atr = float(atr.iloc[i])
        if not math.isfinite(current_atr) or current_atr <= 0:
            continue
        prior_high = float(high.iloc[i - break_n:i].max())
        prior_low = float(low.iloc[i - break_n:i].min())
        impulse_body = float(body.iloc[i])
        if impulse_body < impulse_atr * current_atr:
            continue

        side = None
        if close.iloc[i] > open_.iloc[i] and close.iloc[i] > prior_high:
            side = "bullish"
            ob_index = _last_opposite(c, i, bearish=True)
        elif close.iloc[i] < open_.iloc[i] and close.iloc[i] < prior_low:
            side = "bearish"
            ob_index = _last_opposite(c, i, bearish=False)
        else:
            continue
        if ob_index is None:
            continue

        rank_start = max(0, i - rank_n)
        vol_rank = _pct_rank(volume.iloc[rank_start:i].to_numpy(), float(volume.iloc[i]))
        atr_body = body / atr
        disp_rank = _pct_rank(
            atr_body.iloc[rank_start:i].replace([np.inf, -np.inf], np.nan).dropna().to_numpy(),
            impulse_body / current_atr,
        )
        zone_high, zone_low = float(high.iloc[ob_index]), float(low.iloc[ob_index])
        out.append({
            "ts_index": int(ob_index),
            "impulse_index": int(i),
            "side": side,
            "zone_high": zone_high,
            "zone_low": zone_low,
            "strength_pct": round((vol_rank + disp_rank) / 2, 1),
            "mitigated": _mitigated(c, ob_index, i, side, zone_high, zone_low),
        })
    return out


def nearest_target(
    price: float, direction: str, levels: list[float], atr: float, min_atr: float = 0.5
) -> dict | None:
    """Return the closest finite level in the requested direction and ATR distance."""
    price = float(price)
    atr = _positive(atr, "atr")
    min_atr = float(min_atr)
    if not math.isfinite(price) or not math.isfinite(min_atr) or min_atr < 0:
        raise ValueError("price must be finite and min_atr must be finite and non-negative")
    if direction not in ("up", "down"):
        raise ValueError("direction must be 'up' or 'down'")
    finite_levels = [float(level) for level in levels if math.isfinite(float(level))]
    if direction == "up":
        candidates = [level for level in finite_levels if level - price >= min_atr * atr]
    else:
        candidates = [level for level in finite_levels if price - level >= min_atr * atr]
    if not candidates:
        return None
    best = min(candidates, key=lambda level: abs(level - price))
    return {"level": float(best), "distance_atr": round(abs(best - price) / atr, 2)}


def _last_opposite(candles: pd.DataFrame, index: int, bearish: bool) -> int | None:
    for j in range(index - 1, max(-1, index - 6), -1):
        is_bearish = candles["close"].iloc[j] < candles["open"].iloc[j]
        is_bullish = candles["close"].iloc[j] > candles["open"].iloc[j]
        if (bearish and is_bearish) or (not bearish and is_bullish):
            return j
    return None


def _pct_rank(history: np.ndarray, value: float) -> float:
    values = np.asarray(history, dtype=float)
    values = values[np.isfinite(values)]
    if len(values) == 0:
        return 50.0
    return 100.0 * float(np.mean(values <= value))


def _mitigated(
    candles: pd.DataFrame, ob_index: int, impulse_index: int,
    side: str, zone_high: float, zone_low: float
) -> bool:
    for j in range(impulse_index + 1, len(candles)):
        close = float(candles["close"].iloc[j])
        if side == "bullish" and close <= zone_high:
            return True
        if side == "bearish" and close >= zone_low:
            return True
    return False
