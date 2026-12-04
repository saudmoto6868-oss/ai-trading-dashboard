"""Light summary panel over modules/own_orderflow.py.

Descriptive output only. Returns levels, zones and distances. It never
returns entries, sizes or orders, and it does not call any exchange.
Only pass executed prints when you have them; daily candles alone
cannot feed volume_profile or absorption_events.
"""
from __future__ import annotations

from typing import Any

import pandas as pd

from modules import own_orderflow as of


def build_panel(
    candles: pd.DataFrame,
    trades: pd.DataFrame | None = None,
    tick: float | None = None,
    price: float | None = None,
) -> dict[str, Any]:
    """Summarise order blocks, and optionally volume and absorption, for one symbol."""
    if candles is None or candles.empty:
        raise ValueError("candles are required")

    last = float(price) if price is not None else float(candles["close"].iloc[-1])
    atr = float((candles["high"] - candles["low"]).tail(14).mean())
    if atr <= 0:
        raise ValueError("ATR must be positive; check the candle data")

    blocks = of.order_blocks(candles, atr_n=14, impulse_atr=1.5, break_n=10, rank_n=100)
    zones = [
        {
            "side": b["side"],
            "low": b["zone_low"],
            "high": b["zone_high"],
            "strength_pct": b["strength_pct"],
            "mitigated": b["mitigated"],
        }
        for b in blocks
    ]

    profile: dict[str, Any] | None = None
    absorption: list[dict] = []
    if trades is not None and not trades.empty and tick is not None:
        profile = of.volume_profile(trades, tick=tick)
        absorption = of.absorption_events(trades, tick=tick)

    # Levels come from the caller's data only: zone edges, plus POC when we have trades.
    levels = [z["low"] for z in zones] + [z["high"] for z in zones]
    if profile and profile.get("poc") is not None:
        levels.append(profile["poc"])
    up = of.nearest_target(last, "up", levels, atr)
    down = of.nearest_target(last, "down", levels, atr)

    return {
        "price": last,
        "atr14": round(atr, 2),
        "zones": zones,
        "volume_profile": {"poc": profile["poc"], "big_orders": len(profile["big"])} if profile else None,
        "absorption_events": absorption,
        "nearest_up": up,
        "nearest_down": down,
        "note": "descriptive levels only; not trade signals",
    }
