import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from adapters.dashboard import load_dashboard_module  # noqa: E402
from core.evidence import Evidence  # noqa: E402
from core.guard import no_lookahead  # noqa: E402
from core.jobs import Job  # noqa: E402
from core.registry import load  # noqa: E402
from engines.cvd import cvd  # noqa: E402


class CoreTests(unittest.TestCase):
    def test_evidence_rejects_bad_delay_class(self):
        with self.assertRaises(ValueError):
            Evidence("x", "0", 1, 0, "s", delay_class="fast")

    def test_guard_drops_future_rows(self):
        rows = [{"ts": 1}, {"ts": 5}, {"ts": 9}]
        self.assertEqual(no_lookahead(rows, 5), [{"ts": 1}, {"ts": 5}])

    def test_guard_requires_as_of(self):
        with self.assertRaises(ValueError):
            no_lookahead([], None)

    def test_cvd_ignores_future_trades(self):
        trades = [
            {"ts": 1, "qty": 2, "side": "buy"},
            {"ts": 2, "qty": 1, "side": "sell"},
            {"ts": 10, "qty": 100, "side": "buy"},  # future, must not count
        ]
        ev = cvd(trades, as_of=5)
        self.assertEqual(ev.value, 1.0)
        self.assertEqual(ev.quality, "ok")

    def test_cvd_empty_is_partial(self):
        self.assertEqual(cvd([], as_of=5).quality, "partial")

    def test_registry_lazy_load(self):
        fn = load("cvd")
        self.assertIs(fn, cvd)

    def test_registry_unknown_engine(self):
        with self.assertRaises(KeyError):
            load("nope")

    def test_job_interval_floor(self):
        with self.assertRaises(ValueError):
            Job("j", lambda: None, interval_s=10)

    def test_adapter_requires_env(self):
        old = os.environ.pop("II_DASHBOARD_PATH", None)
        try:
            with self.assertRaises(RuntimeError):
                load_dashboard_module("core/x.py")
        finally:
            if old is not None:
                os.environ["II_DASHBOARD_PATH"] = old


if __name__ == "__main__":
    unittest.main()
