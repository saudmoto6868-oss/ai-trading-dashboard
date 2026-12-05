"""Cumulative volume delta over trades with ts <= as_of."""
from core.evidence import Evidence
from core.guard import no_lookahead

ENGINE_VERSION = "0.1.0"


def cvd(trades, as_of):
    rows = no_lookahead(trades, as_of)
    total = 0.0
    for t in rows:
        if t["side"] == "buy":
            total += t["qty"]
        elif t["side"] == "sell":
            total -= t["qty"]
        else:
            raise ValueError(f"bad side: {t['side']}")
    return Evidence(
        engine="cvd",
        engine_version=ENGINE_VERSION,
        value=total,
        as_of=as_of,
        source="caller-supplied trades",
        delay_class="unknown",
        quality="ok" if rows else "partial",
        assumptions=("trades are signed by aggressor side",),
    )
