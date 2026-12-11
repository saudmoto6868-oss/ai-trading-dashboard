"""Live audit 2026-12-07 row 3: Journal and Strategy Ledger broke on their SECOND run with StreamlitValueAssignmentNotAllowedError,
because main.py writes every perf_* / sc_* session key back at the top of each run and Streamlit refuses that for a file_uploader
(perf_csv) and a button (sc_now). The test runs main.py's real write-back block (cut from main.py by its markers) before each page,
three runs each, and expects no exception. A plain filter key is still kept. Mock data only (empty journal / ledger, no network).
Run: PYTHONPATH=. python3 tests/test_keep_filters_readonly_app.py"""
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
tmp = tempfile.mkdtemp()
os.environ["SIGNAL_LEDGER_PATH"] = os.path.join(tmp, "signals.json")

from streamlit.testing.v1 import AppTest  # noqa: E402

src = open(os.path.join(ROOT, "main.py"), encoding="utf8").read()
block = src[src.index("# ---- Filters keep their values"):src.index("# ---- Tabs ---")]
assert "_KEEP_PREFIX" in block and "st.session_state[_k] = st.session_state[_k]" in block

APP = """
import sys; sys.path.insert(0, %r)
import streamlit as st
exec(%r)
from %s import %s as _render
_render()
st.checkbox("keep me", key="perf_keep_probe")
"""
for mod, fn, keys in (("modules.page_journal", "render_page", ("perf_csv",)), ("modules.ledger_page", "render", ("sc_now",))):
    at = AppTest.from_string(APP % (ROOT, block, mod, fn), default_timeout=90)
    at.run()
    assert not at.exception, (mod, "run 1", at.exception)
    for k in keys:
        assert k in at.session_state, (mod, k, "the read-only widget was not drawn: the test would prove nothing")
    at.checkbox(key="perf_keep_probe").check().run()   # 2nd run (the one that broke)
    assert not at.exception, (mod, "run 2", [e.value for e in at.exception])
    at.run()
    assert not at.exception, (mod, "run 3", [e.value for e in at.exception])
    assert at.checkbox(key="perf_keep_probe").value is True, "a normal filter key must still be kept"
print("OK keep-filters write-back skips read-only widgets: Journal (perf_csv) and Strategy Ledger (sc_now) run 3 times with no error")
