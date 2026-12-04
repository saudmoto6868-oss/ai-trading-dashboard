"""H3 2.6 zones preview: runs research/strategies/2.6/h3_zones.py on candles from market_cache.

Research only, shown in the owner's Preview page. Not validated, no edge claimed. The preview uses the
same timeframe as its own trend filter (single-TF demo), so roles here are not the full HTF rule.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

_SRC = Path(__file__).resolve().parents[1] / "research" / "strategies" / "2.6" / "h3_zones.py"


def _h3():
    spec = importlib.util.spec_from_file_location("h3_zones", _SRC)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def zones_from_df(df, atr_k: float = 1.5) -> list[dict]:
    """Candles (DataFrame with open/high/low/close, time index) -> one row per candidate zone."""
    h3 = _h3()
    bars = [h3.Bar(str(ts), float(r["open"]), float(r["high"]), float(r["low"]), float(r["close"]))
            for ts, r in df.iterrows()]
    rows = []
    for z in h3.classify_zones(bars, atr_k=atr_k):
        rows.append({
            "side": z.leg_side, "leg start": round(z.leg_start, 6), "leg end": round(z.leg_end, 6),
            "inside (38.5%)": round(z.inside, 6), "outside (138.5%)": round(z.outside, 6),
            "band +/-": round(z.band, 6), "state": z.state, "trend": z.htf_trend,
            "role": z.role, "trade side": z.action_side, "invalid below/above": round(z.invalidation, 6),
        })
    return rows
