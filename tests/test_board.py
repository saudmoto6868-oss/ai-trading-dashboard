import os
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, ROOT)

from adapters.source_catalog import load_source_catalog  # noqa: E402
from core.evidence import Evidence  # noqa: E402
from display.board import label, render_text, rows  # noqa: E402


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


if __name__ == "__main__":
    unittest.main()
