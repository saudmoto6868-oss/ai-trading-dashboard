"""Volume profile from the dashboard's own_orderflow.py (read-only adapter). Needs pandas at call time."""
from adapters.dashboard import load_dashboard_module
from core.evidence import Evidence

ENGINE_VERSION = "0.1.0"


def orderflow_profile(inp, as_of):
    """inp: dict with trades (DataFrame, already as-of), tick, delay_class."""
    of = load_dashboard_module("modules/own_orderflow.py")
    trades = inp["trades"]
    quality = "ok" if len(trades) else "partial"
    return Evidence(
        engine="orderflow_profile",
        engine_version=ENGINE_VERSION,
        value=of.volume_profile(trades, inp["tick"]),
        as_of=as_of,
        source="AI Trading Dashboard modules/own_orderflow.py",
        delay_class=inp.get("delay_class", "unknown"),
        quality=quality,
        license="dashboard-internal",
        assumptions=("tick size supplied by caller",),
    )
