"""Dense Spot HTML views: scalar prices and zone prices must both render safely.
Run: PYTHONPATH=. python3 tests/test_spot_dense_views.py
"""
import contextlib
import importlib.util
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))

from modules import spot_brain_view as BV
from modules import spot_library_view as LV
from modules import spot_signals_view as SV

spec = importlib.util.spec_from_file_location("spot_brain_fixture", os.path.join(HERE, "test_spot_brain.py"))
fixture = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(fixture)

brain = dict(fixture.br)
brain["horizons"] = {k: dict(v) for k, v in fixture.br["horizons"].items()}
brain["horizons"]["day"]["entry"] = 100.5
brain["horizons"]["week"]["entry"] = (100.0, 101.0)
brain["setups"] = [
    {"tf": "1d", "name": "scalar entry", "entry": 100.5, "stop": 99.0, "target": 103.0, "side": "buy", "ev_label": "مش دليل"},
    {"tf": "1w", "name": "zone entry", "entry": (100.0, 101.0), "stop": 98.0, "target": 105.0, "side": "buy", "ev_label": "مش دليل"},
]
html = BV.render_key(brain)
assert "scalar entry" in html and "zone entry" in html
assert "100.5" in html and "100.00–101.00" in html, "scalar and zone horizon/setup entries should both format"
assert '.horizon-stack' in html and '.chart-area' in html and '.kpis' in html, "responsive key-view layout classes should be present"

signals = SV.render([
    {"asset": "BTCUSDT", "school": "Gann", "name": "zone", "side": "buy", "tf": "1d",
     "entry": (100.0, 101.0), "stop": 99.0, "target": 104.0, "ev_label": "مش دليل", "why": "zone entry"},
    {"asset": "ETHUSDT", "school": "Elliott", "name": "scalar", "side": "buy", "tf": "1w",
     "entry": 200.5, "stop": 195.0, "target": 210.0, "ev_label": "مش دليل", "why": "scalar entry"},
], "latest scan")
assert "100 – 101" in signals and "200.5" in signals, "signal view must accept zones and scalar prices"

library = LV.render([{
    "school": "Gann", "name": "Square of Nine", "id": "gann_sq9", "side": "buy", "source": "catalog",
    "evidence": {"1d": "اشتغل (n=30, t=3)", "1w": "مش دليل"}, "why": "test setup"
}], "fixture-run")
assert "Square of Nine" in library and "fixture-run" in library and "gann_sq9" in library

print("test_spot_dense_views OK: scalar prices, zones, library and key view")
