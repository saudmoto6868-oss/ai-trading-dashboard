"""Live audit 2026-12-07 row 6: a guide question that arrived during a FULL app run made modules/guide_ai.render_bridge call
st.rerun(scope="fragment"), which Streamlit refuses outside a fragment-only rerun (StreamlitInvalidLayoutContextError).
The bridge is stubbed to hand over one question; the run must end with the answer stored and no exception. No network (answer stubbed).
Run: PYTHONPATH=. python3 tests/test_guide_rerun_scope_app.py"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from streamlit.testing.v1 import AppTest  # noqa: E402

APP = """
import sys; sys.path.insert(0, %r)
import streamlit as st
from modules import guide_ai as G
G._bridge = lambda **kw: {"id": "q1", "kind": "ask", "text": "hi"}   # a question waiting in the hidden component
G.answer = lambda req, hist: {"id": req["id"], "text": "stub answer"}
st.session_state["runs"] = st.session_state.get("runs", 0) + 1
G.render_bridge()
""" % ROOT
at = AppTest.from_string(APP, default_timeout=60)
at.run()
assert not at.exception, [e.value for e in at.exception]
assert at.session_state["guide_ans"] == {"id": "q1", "text": "stub answer"}, "the answer was not stored"
assert at.session_state["guide_last"] == "q1"
assert at.session_state["runs"] == 2, "expected one app rerun to hand the answer back, got %d runs" % at.session_state["runs"]
at.run()   # same question again: answered once, no new rerun
assert not at.exception and at.session_state["runs"] == 3
print("OK guide bridge: a question during a full run reruns the app (not the fragment scope) with no error, and is answered once")
