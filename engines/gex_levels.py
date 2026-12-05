"""GEX levels via the dashboard's gex.py (read-only adapter). Needs pandas at call time."""
from adapters.dashboard import load_dashboard_module
from core.evidence import Evidence

ENGINE_VERSION = "0.1.0"


def gex_levels(inp, as_of):
    """inp: dict with chain (DataFrame), spot, today, delay_class. Chain must already be as-of."""
    gex = load_dashboard_module("modules/gex.py")
    chain = inp["chain"]
    quality = "ok" if len(chain) else "partial"
    return Evidence(
        engine="gex_levels",
        engine_version=ENGINE_VERSION,
        value=gex.levels(chain, inp["spot"], inp["today"]),
        as_of=as_of,
        source="AI Trading Dashboard modules/gex.py",
        delay_class=inp.get("delay_class", "unknown"),
        quality=quality,
        license="dashboard-internal",
        assumptions=("dealer sign is an assumption (gex.py)",),
    )
