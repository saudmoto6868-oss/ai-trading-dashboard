"""Spot full view (modules/spot_full.py): SVG chart, mock fixture, evidence labels, AppTest in mock mode. Plain script."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ["SPOT_FULL_MOCK"] = "1"
from modules import spot_full as F  # noqa: E402


def main():
    ok = 0
    # 1. SVG: one rect per candle (+ the body of each), a last-price label, empty input does not crash
    fr = F.fixture_frames()
    svg = F.candle_svg(fr["4h"], bars=80)
    assert svg.startswith("<svg") and svg.count("<rect") >= 80 + 1, svg.count("<rect")
    assert F.candle_svg(fr["4h"].iloc[0:0]).startswith("<svg")
    ok += 1

    # 2. Fixture is deterministic and covers every timeframe
    a, b = F.fixture_frames(), F.fixture_frames()
    assert set(a) == set(F.TFS)
    assert all(len(a[t]) == 120 for t in F.TFS)
    assert a["1d"]["close"].iloc[-1] == b["1d"]["close"].iloc[-1]
    assert (a["1d"]["high"] >= a["1d"]["low"]).all()
    ok += 1

    # 3. Every strategy and indicator row is labelled 'not evidence' (no backtest stored for them)
    assert all(r["evidence"] == "not evidence" for r in F.strategy_rows())
    assert len(F.strategy_rows()) == 5
    assert len(F.INDICATORS) >= 5
    ok += 1

    # 4. Plan rows start at the chosen timeframe and go up; levels are consistent
    rows = F.plan_rows(fr, "4h")
    assert [r["tf"] for r in rows] == ["4h", "1d", "1w"], rows
    for r in rows:
        assert r["high"] >= r["low"] and r["low"] <= r["last"] <= r["high"]
    ok += 1

    # 5. Setups on fixture data run without error (an empty list is a valid answer)
    assert isinstance(F.setups_for(fr), list)
    ok += 1

    # 6. The page renders in mock mode without exceptions and draws the chart and the plan table
    from streamlit.testing.v1 import AppTest
    script = ("import sys; sys.path.insert(0, %r)\nfrom modules import spot_full\nspot_full.render()\n"
              % os.path.join(os.path.dirname(__file__), ".."))
    at = AppTest.from_string(script).run(timeout=60)
    assert not at.exception, at.exception
    assert len(at.markdown) >= 1 and any("<svg" in m.value for m in at.markdown)
    assert len(at.dataframe) >= 1
    ok += 1
    print(f"test_spot_full: {ok} groups passed")


if __name__ == "__main__":
    main()
