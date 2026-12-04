"""Spot Radar settings in one place (owner 2026-12-04). Pure constants and helpers, no network.

Choices the owner made:
- universe for the lists: default 20, the owner allowed going above it; hard cap 30 here to keep calls light.
- risk per idea: default 1%, options 0.5 / 1 / 2 / 3 / 5 / custom.
- max open risk across all open ideas: default 5%, options 1 / 2 / 3 / 5 / 10 / custom.
- checklist: NO numeric threshold for the lists. Only the hard gates block an idea (data, levels, invalidation,
  size, plan side). The checklist score is shown, not used as a cut-off.
- fees: presets for Binance and OKX, or custom (editable). Slippage default 0.05% per side.
- timeframes: 5m, 15m, 1h, 4h, 1d, 1w, 1mo (intraday added for scalp).
"""
from __future__ import annotations

UNIVERSE_DEFAULT = 20
UNIVERSE_MAX = 30
RISK_OPTIONS = (0.5, 1.0, 2.0, 3.0, 5.0)           # percent of capital per idea; 'custom' allowed in the UI
RISK_DEFAULT = 1.0
MAX_OPEN_RISK_OPTIONS = (1.0, 2.0, 3.0, 5.0, 10.0)  # percent of capital across all open ideas
MAX_OPEN_RISK_DEFAULT = 5.0
SLIPPAGE_DEFAULT = 0.0005                           # 0.05% per side

# Fee presets, per side, as fractions. "verify" = not confirmed against the live fee page yet.
FEE_PRESETS = {
    "binance_base": {"maker": 0.0010, "taker": 0.0010, "note": "Binance spot regular tier, 0.1% (official schedule)"},
    "binance_bnb":  {"maker": 0.00075, "taker": 0.00075, "note": "Binance spot paying fees in BNB, 25% off (official schedule)"},
    "okx_base":     {"maker": 0.0008, "taker": 0.0010, "note": "OKX spot entry tier, verify: OKX tables differ by region"},
    "custom":       {"maker": 0.0010, "taker": 0.0010, "note": "owner value"},
}
TIMEFRAMES = ("5m", "15m", "1h", "4h", "1d", "1w", "1mo")


def clamp_universe(n: int) -> int:
    return max(1, min(int(n), UNIVERSE_MAX))


def fee_per_side(preset: str, maker: bool = False, custom: dict | None = None) -> float:
    p = dict(FEE_PRESETS.get(preset, FEE_PRESETS["custom"]))
    if preset == "custom" and custom:
        p.update(custom)
    return float(p["maker"] if maker else p["taker"])


def round_trip_cost(preset: str = "binance_base", slippage: float = SLIPPAGE_DEFAULT, custom: dict | None = None) -> float:
    """Cost of buying and selling once (taker both sides + slippage both sides), as a fraction of the position."""
    return 2 * (fee_per_side(preset, False, custom) + slippage)
