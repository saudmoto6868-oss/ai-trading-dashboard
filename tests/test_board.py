import os
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, ROOT)

from adapters.source_catalog import load_source_catalog  # noqa: E402
from core.evidence import Evidence  # noqa: E402
from display.board import label, render_text, rows, run  # noqa: E402
from display.render_html import render_html  # noqa: E402


def ev(**kw):
    base = dict(engine="cvd", engine_version="0.1.0", value=1.0, as_of=1000,
                source="test", delay_class="live", quality="ok")
    base.update(kw)
    return Evidence(**base)


class BoardLabelTests(unittest.TestCase):
    def test_live_ok_without_assumptions_is_real(self):
        self.assertEqual(label(ev()), "REAL")

    def test_assumptions_fail_closed_to_unknown(self):
        self.assertEqual(label(ev(assumptions=("dealer sign assumed",))), "UNKNOWN")

    def test_replay_is_never_real(self):
        self.assertEqual(label(ev(), replay=True), "UNKNOWN")

    def test_cached_label(self):
        self.assertEqual(label(ev(delay_class="cached")), "CACHED")

    def test_delayed_and_mock_are_labelled_as_such(self):
        self.assertEqual(label(ev(delay_class="delayed")), "DELAYED")
        self.assertEqual(label(ev(delay_class="mock")), "MOCK")

    def test_partial_live_is_unknown_not_real(self):
        self.assertEqual(label(ev(quality="partial")), "UNKNOWN")

    def test_rows_are_sorted_and_render_contains_label(self):
        out = rows([ev(engine="b", as_of=2), ev(engine="a", as_of=1)])
        self.assertEqual([r["engine"] for r in out], ["a", "b"])
        text = render_text(out)
        self.assertIn("[REAL", text)
        self.assertIn("a v0.1.0", text)


class SourceCatalogAdapterTests(unittest.TestCase):
    def setUp(self):
        self._old = os.environ.get("II_DASHBOARD_PATH")

    def tearDown(self):
        if self._old is None:
            os.environ.pop("II_DASHBOARD_PATH", None)
        else:
            os.environ["II_DASHBOARD_PATH"] = self._old

    def test_reads_descriptors_from_fake_dashboard_file(self):
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "modules"))
            with open(os.path.join(root, "modules", "tia_market_evidence.py"), "w") as f:
                f.write(
                    "class S:\n"
                    "    def __init__(s, a, b, c, d):\n"
                    "        s.source_id, s.provider, s.access, s.known_limitations = a, b, c, d\n"
                    "SOURCE_CATALOG = (S('x', 'P', 'public', ('lim',)),)\n"
                )
            os.environ["II_DASHBOARD_PATH"] = root
            self.assertEqual(load_source_catalog(), [("x", "P", "public", ("lim",))])


class RunTests(unittest.TestCase):
    def test_run_cvd_is_replay_so_not_real(self):
        trades = [{"ts": 1, "side": "buy", "qty": 2.0}]
        out = run({"cvd": trades}, as_of=5)
        self.assertEqual(out[0]["engine"], "cvd")
        self.assertEqual(out[0]["label"], "UNKNOWN")
        self.assertTrue(out[0]["replay"])

    def test_unknown_engine_becomes_error_row_not_crash(self):
        out = run({"nope": None}, as_of=5)
        self.assertEqual(out[0]["label"], "UNKNOWN")
        self.assertIn("KeyError", out[0]["error"])

    def test_gex_levels_through_fake_dashboard(self):
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "modules"))
            with open(os.path.join(root, "modules", "gex.py"), "w") as f:
                f.write("def levels(chain, spot, today):\n    return {'flip': spot}\n")
            old = os.environ.get("II_DASHBOARD_PATH")
            os.environ["II_DASHBOARD_PATH"] = root
            try:
                out = run({"gex_levels": {"chain": [1], "spot": 100.0, "today": None,
                                          "delay_class": "delayed"}}, as_of=5)
            finally:
                if old is None:
                    os.environ.pop("II_DASHBOARD_PATH", None)
                else:
                    os.environ["II_DASHBOARD_PATH"] = old
            self.assertEqual(out[0]["value"], {"flip": 100.0})
            self.assertEqual(out[0]["label"], "UNKNOWN")  # assumption present -> fail closed
            self.assertEqual(out[0]["delay_class"], "delayed")


class GexEmptyChainTests(unittest.TestCase):
    def test_empty_chain_is_partial_and_unknown(self):
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "modules"))
            with open(os.path.join(root, "modules", "gex.py"), "w") as f:
                f.write("def levels(chain, spot, today):\n    return {}\n")
            old = os.environ.get("II_DASHBOARD_PATH")
            os.environ["II_DASHBOARD_PATH"] = root
            try:
                out = run({"gex_levels": {"chain": [], "spot": 1.0, "today": None,
                                          "delay_class": "live"}}, as_of=5)
            finally:
                if old is None:
                    os.environ.pop("II_DASHBOARD_PATH", None)
                else:
                    os.environ["II_DASHBOARD_PATH"] = old
            self.assertEqual(out[0]["quality"], "partial")
            self.assertEqual(out[0]["label"], "UNKNOWN")


class OrderflowAndHtmlTests(unittest.TestCase):
    def test_orderflow_profile_through_fake_dashboard(self):
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "modules"))
            with open(os.path.join(root, "modules", "own_orderflow.py"), "w") as f:
                f.write("def volume_profile(trades, tick):\n    return {'n': len(trades), 'tick': tick}\n")
            old = os.environ.get("II_DASHBOARD_PATH")
            os.environ["II_DASHBOARD_PATH"] = root
            try:
                out = run({"orderflow_profile": {"trades": [1, 2], "tick": 0.5,
                                                 "delay_class": "live"}}, as_of=5)
            finally:
                if old is None:
                    os.environ.pop("II_DASHBOARD_PATH", None)
                else:
                    os.environ["II_DASHBOARD_PATH"] = old
            self.assertEqual(out[0]["value"], {"n": 2, "tick": 0.5})
            self.assertEqual(out[0]["label"], "UNKNOWN")  # assumption -> fail closed

    def test_html_escapes_values_and_has_label(self):
        html = render_html([{"label": "REAL", "engine": "<x>", "value": "<script>", "as_of": 1,
                             "delay_class": "live", "quality": "ok", "source": "s", "assumptions": []}])
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;", html)
        self.assertIn("REAL", html)


if __name__ == "__main__":
    unittest.main()
