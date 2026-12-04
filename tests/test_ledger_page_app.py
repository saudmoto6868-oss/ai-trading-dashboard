"""Strategy Ledger page (modules/ledger_page.py) in Streamlit AppTest with a seeded ledger (synthetic trades, no network). Mock data only.
Run: python3 tests/test_ledger_page_app.py"""
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
tmp = tempfile.mkdtemp()
os.environ["SIGNAL_LEDGER_PATH"] = os.path.join(tmp, "signals.json")

import pandas as pd  # noqa: E402
from streamlit.testing.v1 import AppTest  # noqa: E402

from modules import signal_ledger as L  # noqa: E402

H = 3_600_000
T0 = 1_700_000_000_000 // H * H
RUN = [(100.5, 100.6, 99.9, 100.2), (100.2, 102.1, 100.1, 102), (102, 104.2, 101.8, 104), (104, 106.5, 103.9, 106)]
HUNT = [(100.5, 100.6, 99.9, 100), (100, 100.2, 97.5, 98.5), (98.5, 102.5, 98.4, 102.2)]


def df(rows):
    b = [(T0 + i * H, *r) for i, r in enumerate(rows)] + [(T0 + (len(rows) + i) * H, rows[-1][3], rows[-1][3], rows[-1][3], rows[-1][3]) for i in range(200)]
    return pd.DataFrame({"time": pd.to_datetime([x[0] for x in b], unit="ms"), "open": [x[1] for x in b], "high": [x[2] for x in b], "low": [x[3] for x in b], "close": [x[4] for x in b]})


for i in range(14):
    L.record(dict(src="scanner" if i % 2 else "kzs", sub="day", symbol="S%d" % i, tf="1h", dir="long", entry=100, sl=98, tps=[102, 104, 106], t0=T0,
                  why=["bos", "fvg"], ctx={"of": "with", "delta_pct": 61, "of_real": True, "htf": "against", "regime": "Trend"}))
assert L.grade_pending(lambda sym, tf, n: df(HUNT if int(sym[1:]) % 2 else RUN), now_ms=T0 + 1000 * H) == 14

L.READY_BPR.update(t=1, rows=[{"symbol": "BTC-USDT", "tf": "15m", "htf": "4h", "kind": "fvg", "side": 1, "lo": 97.0, "hi": 98.5, "grade": "A+", "points": 7,
                                "plan": {"entry": 98.5, "stop": 96.4, "tps": [102.7, 104.0], "mode": "edge"}, "dist_atr": 0.6, "why_ar": ["سحب سيولة تحت قاع سابق قبلها"], "why_en": ["swept sell-side liquidity first"], "i2": 1}])
APP = """
import sys; sys.path.insert(0, %r)
from modules.ledger_page import render
render()
""" % ROOT
for lg in ("en", "ar"):
    at = AppTest.from_string(APP, default_timeout=60)
    at.session_state["ws_lang"] = lg
    at.run()
    assert not at.exception, at.exception
    md = " ".join(m.value for m in at.markdown)
    tabs = at.dataframe
    assert len(tabs) >= 3, len(tabs)   # ranking + trades + one-trade grid
    rank = tabs[0].value
    assert len(rank) == 2 and set(rank.iloc[:, 2]) == {7}, rank   # 7 filled each
    if lg == "en":
        assert "Stops too tight" in md and "Server scanner" in rank.to_string() and "Kill Zone Sniper" in rank.to_string(), md[:400]
        assert "Best chance that existed" in md, md[:600]
        assert any("System check" in e.label for e in at.expander), [e.label for e in at.expander]   # the self-check (modules/system_check.py)
        assert "DATA_STORE_TOKEN" in md and "FOOTPRINT_SERVER_URL" in md, "the check says what is missing"
        assert any("A+" in d.value.to_string() and "BTC-USDT" in d.value.to_string() for d in at.dataframe), "ready BPR table"
        at.radio(key="sl_by").set_value("why").run()
        assert not at.exception and "bos" in at.dataframe[0].value.to_string()
    else:
        assert "الستوب ضيق" in md, md[:300]
# the chart card's per-strategy record (modules/workspace._ledger_cfg -> CFG.ledger)
from modules.workspace import _ledger_cfg  # noqa: E402
lc = _ledger_cfg()
assert lc["scanner"]["n"] == 7 and lc["kzs"]["n"] == 7 and lc["scanner"]["lvl"] == "collecting" and lc["scanner"]["avg"] is not None, lc

# the REAL app opens it as page 23 (Trading hub; main.py page table), network blocked
import requests  # noqa: E402


def _blocked(*a, **k):
    raise requests.exceptions.ConnectionError("blocked in test")


requests.get = requests.post = requests.Session.request = _blocked
at = AppTest.from_file(os.path.join(ROOT, "main.py"), default_timeout=250)
at.session_state["page"] = 23
at.run()
assert not at.exception, at.exception
assert any("Strategy Ledger" in h.value for h in at.subheader), [h.value for h in at.subheader]
print("ok ledger page app")
