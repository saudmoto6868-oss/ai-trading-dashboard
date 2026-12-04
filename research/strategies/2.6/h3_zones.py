#!/usr/bin/env python3
"""H3 - 2.6 zone classifier (research only, causal, no edge claimed).

For each confirmed impulse leg (adjacent opposite-kind pivots) of size
R = |end - start| it marks two candidate zones derived from the single
division R / RATIO:

* inside  : end -/+ R/RATIO  (retracement zone, ~38.5 % of the leg)
* outside : end +/- R/RATIO  (extension zone, ~138.5 % of the leg)

Which zone is relevant is decided by the leg state and the higher-timeframe
(HTF) trend, not by the ratio itself:

* pullback state (no close has traded beyond the leg end yet)
    - HTF agrees with leg      -> role "entry_inside"
    - HTF opposes leg          -> role "reversal_watch" (side = HTF)
* broken state (a close beyond the leg end happened after confirmation)
    - HTF agrees with leg      -> role "target_outside"
    - HTF opposes leg          -> role "reversal_candidate" (side = HTF)

Each level is a band of +/- 0.1 x ATR around the exact price.
Every leg is invalidated if a close trades beyond its start. Pivots are
confirmed only after `right` later bars, and ATR is computed from bars up to
the confirmation bar, so nothing uses future data.
"""
import argparse
import csv
import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path

RATIO = 2.6


@dataclass
class Bar:
    dt: str
    open: float
    high: float
    low: float
    close: float


@dataclass
class Pivot:
    idx: int
    kind: str  # "H" or "L"
    price: float
    known_at: int


@dataclass
class Zone:
    leg_side: str          # "BUY" = up leg (L->H), "SELL" = down leg (H->L)
    leg_start_dt: str
    leg_end_dt: str
    leg_start: float
    leg_end: float
    leg_range: float
    known_at_dt: str
    state: str             # "pullback" | "broken"
    htf_trend: str         # "UP" | "DOWN" | "FLAT"
    inside: float
    outside: float
    role: str
    action_side: str       # "BUY" | "SELL"
    band: float            # +/- half-width around each level (0.1 x ATR)
    invalidation: float
    atr: float


def load_bars(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        need = {"datetime", "open", "high", "low", "close"}
        if not need.issubset(set(reader.fieldnames or [])):
            raise ValueError("CSV requires datetime,open,high,low,close")
        for n, row in enumerate(reader, start=2):
            try:
                b = Bar(str(row["datetime"]).strip(), float(row["open"]),
                        float(row["high"]), float(row["low"]), float(row["close"]))
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Invalid data on CSV line {n}: {exc}") from exc
            vals = (b.open, b.high, b.low, b.close)
            if not all(math.isfinite(v) and v > 0 for v in vals):
                raise ValueError(f"Non-positive or non-finite price at line {n}")
            if not (b.low <= min(b.open, b.close) <= max(b.open, b.close) <= b.high):
                raise ValueError(f"Invalid OHLC at line {n}")
            rows.append(b)
    if len(rows) < 100:
        raise ValueError("At least 100 bars required")
    return rows


def confirmed_pivots(bars, left=3, right=3):
    out = []
    for idx in range(left, len(bars) - right):
        win = bars[idx - left: idx + right + 1]
        hi, lo = bars[idx].high, bars[idx].low
        is_h = hi == max(b.high for b in win) and sum(b.high == hi for b in win) == 1
        is_l = lo == min(b.low for b in win) and sum(b.low == lo for b in win) == 1
        if is_h and is_l:
            continue  # ambiguous intrabar order: skip rather than invent it
        if is_h:
            out.append(Pivot(idx, "H", hi, idx + right))
        if is_l:
            out.append(Pivot(idx, "L", lo, idx + right))
    out.sort(key=lambda p: (p.known_at, p.idx, p.kind))
    return out


def atr_at(bars, idx, length=14):
    """Simple mean true range over the `length` bars ending at idx (inclusive)."""
    start = max(1, idx - length + 1)
    trs = []
    for i in range(start, idx + 1):
        b, prev = bars[i], bars[i - 1]
        trs.append(max(b.high - b.low, abs(b.high - prev.close), abs(b.low - prev.close)))
    return sum(trs) / len(trs) if trs else 0.0


def htf_trend_at(closes, idx, fast=50, slow=200):
    """Trend from SMA(fast) vs SMA(slow) of closes up to idx; FLAT if not enough data."""
    if idx + 1 < slow:
        return "FLAT"
    f = sum(closes[idx + 1 - fast: idx + 1]) / fast
    s = sum(closes[idx + 1 - slow: idx + 1]) / slow
    if f > s:
        return "UP"
    if f < s:
        return "DOWN"
    return "FLAT"


def classify_zones(bars, left=3, right=3, atr_k=1.5, atr_len=14, ratio=RATIO,
                   htf_bars=None, htf_fast=50, htf_slow=200):
    """Return candidate zones. htf_bars: optional list of closes on the HTF
    already aligned to bar index (same length as bars, closed-bar values only).
    If omitted, the trend is computed from the bar's own closes (single-TF demo)."""
    closes = [b.close for b in bars]
    trend_series = htf_bars if htf_bars is not None else closes
    pivots = confirmed_pivots(bars, left, right)
    zones = []
    for first, second in zip(pivots, pivots[1:]):
        if first.kind == second.kind:
            continue
        if first.kind == "L":
            side, rng = "BUY", second.price - first.price
        else:
            side, rng = "SELL", first.price - second.price
        if rng <= 0:
            continue
        known_at = max(first.known_at, second.known_at)
        if known_at >= len(bars) - 1:
            continue
        atr = atr_at(bars, known_at, atr_len)
        if atr <= 0 or rng < atr_k * atr:
            continue  # noise filter: leg must be large relative to volatility
        end_price = second.price
        start_price = first.price
        up = side == "BUY"

        # Invalidation: a later close beyond the leg start drops the leg.
        broken_at = None
        invalid = False
        for j in range(known_at + 1, len(bars)):
            c = bars[j].close
            if (up and c < start_price) or (not up and c > start_price):
                invalid = True
                break
            if broken_at is None and ((up and c > end_price) or (not up and c < end_price)):
                broken_at = j
        if invalid:
            continue
        state = "broken" if broken_at is not None else "pullback"
        # HTF trend as of the leg confirmation bar (closed-bar data only)
        trend = htf_trend_at(trend_series, known_at, htf_fast, htf_slow)
        leg_dir = "UP" if up else "DOWN"
        agrees = trend == leg_dir
        if state == "pullback":
            role = "entry_inside" if agrees else "reversal_watch"
        else:
            role = "target_outside" if agrees else "reversal_candidate"
        if role in ("entry_inside", "target_outside"):
            action_side = "BUY" if up else "SELL"   # trade with the leg
        else:
            action_side = "BUY" if trend == "UP" else "SELL"  # trade with HTF
        step = rng / ratio
        inside = end_price - step if up else end_price + step
        outside = end_price + step if up else end_price - step
        zones.append(Zone(
            leg_side=side,
            leg_start_dt=bars[first.idx].dt, leg_end_dt=bars[second.idx].dt,
            leg_start=start_price, leg_end=end_price, leg_range=rng,
            known_at_dt=bars[known_at].dt, state=state, htf_trend=trend,
            inside=round(inside, 10), outside=round(outside, 10),
            role=role, action_side=action_side,
            band=round(0.1 * atr, 10),
            invalidation=start_price, atr=round(atr, 10),
        ))
    return zones


def main():
    p = argparse.ArgumentParser(description="H3 2.6 zone classifier (research only)")
    p.add_argument("csv")
    p.add_argument("--atr-k", type=float, default=1.5)
    p.add_argument("--out", default="research/strategies/2.6/output_h3")
    a = p.parse_args()
    bars = load_bars(a.csv)
    zones = classify_zones(bars, atr_k=a.atr_k)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    with (out / "zones_h3.json").open("w", encoding="utf-8") as fh:
        json.dump([asdict(z) for z in zones], fh, indent=2)
    print(json.dumps({"bars": len(bars), "zones": len(zones)}, indent=2))


if __name__ == "__main__":
    main()
