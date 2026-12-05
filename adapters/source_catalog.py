"""Read-only adapter: source descriptors from the dashboard's TIA module (no copy)."""
from adapters.dashboard import load_dashboard_module

TIA_MODULE = "modules/tia_market_evidence.py"


def load_source_catalog():
    """Return (source_id, provider, access, limitations) tuples from the dashboard."""
    mod = load_dashboard_module(TIA_MODULE)
    return [
        (s.source_id, s.provider, s.access, s.known_limitations)
        for s in mod.SOURCE_CATALOG
    ]
