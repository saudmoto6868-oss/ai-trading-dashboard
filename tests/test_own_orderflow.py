"""Plain-script tests for modules/own_orderflow.py (synthetic data only).

Run: PYTHONPATH=. python3 tests/test_own_orderflow.py
"""
import sys

import pandas as pd

from modules import own_orderflow as of


def _trades(rows):
    return pd.DataFrame(rows, columns=["ts", "price", "size", "side"])


def test_volume_profile_poc_and_big_bin():
    rows = [(i, 100.0, 1.0, "buy") for i in range(3)]
    rows += [(10 + i, 101.0, 10.0, "sell") for i in range(2)]
    rows += [(20, 102.0, 1.0, "buy"), (21, 103.0, 1.0, "sell")]
    p = of.volume_profile(_trades(rows), tick=1.0, big_mult=3.0)
    assert p["poc"] == 101.0, p["poc"]
    assert p["total"] == 3 + 20 + 2, p["total"]
    big = [b["price"] for b in p["big"]]
    assert big == [101.0], big
    row101 = [b for b in p["bins"] if b["price"] == 101.0][0]
    assert row101["delta"] == -20.0, row101


def test_absorption_bullish_when_sells_hit_level_and_price_held():
    rows = [(0.0, 50.0, 1.0, "sell") for _ in range(6)]  # heavy sells at 50.0
    # a few small prints at neighbouring prices so the median level is realistic
    rows += [(1.0, 49.99, 0.1, "buy"), (1.5, 50.01, 0.1, "sell"),
             (2.0, 50.02, 0.1, "buy"), (2.5, 50.03, 0.1, "buy")]
    rows += [(3.0, 50.0, 0.1, "sell")]
    ev = of.absorption_events(_trades(rows), window_s=60, range_pct=0.1, tick=0.01)
    assert len(ev) == 1, ev
    e = ev[0]
    assert e["side"] == "bullish", e
    assert e["level"] == 50.0, e
    assert e["strength_pct"] > 80, e  # most of the window traded at one price


def test_absorption_skipped_when_range_too_wide():
    rows = [(0.0, 50.0, 1.0, "sell"), (1.0, 51.0, 1.0, "sell"),
            (2.0, 50.0, 1.0, "sell"), (3.0, 51.0, 1.0, "sell")]
    assert of.absorption_events(_trades(rows), window_s=60, range_pct=0.05, tick=0.01) == []


def test_order_block_bullish_found_and_strength_in_range():
    # 30 flat bars, one bearish bar, then a strong bullish impulse that breaks the high.
    n = 30
    o = [100.0] * n + [100.0, 100.5]
    cl = [100.1] * n + [99.5, 104.0]
    hi = [100.6] * n + [100.6, 104.2]
    lo = [99.4] * n + [99.3, 100.4]
    vol = [10.0] * n + [10.0, 80.0]
    c = pd.DataFrame({"open": o, "high": hi, "low": lo, "close": cl, "volume": vol})
    obs = [x for x in of.order_blocks(c, atr_n=5, impulse_atr=1.5, break_n=10) if x["side"] == "bullish"]
    assert obs, "expected a bullish order block"
    ob = obs[-1]
    assert ob["ts_index"] == n, ob  # the bearish candle before the impulse
    assert 0 <= ob["strength_pct"] <= 100, ob
    assert ob["mitigated"] is False, ob


def test_nearest_target_respects_direction_and_min_distance():
    t = of.nearest_target(100.0, "up", [99.0, 100.2, 103.0], atr=1.0, min_atr=0.5)
    assert t == {"level": 103.0, "distance_atr": 3.0}, t
    t2 = of.nearest_target(100.0, "down", [99.0, 100.2, 103.0], atr=1.0, min_atr=0.5)
    assert t2 == {"level": 99.0, "distance_atr": 1.0}, t2
    assert of.nearest_target(100.0, "up", [100.1], atr=1.0, min_atr=0.5) is None


if __name__ == "__main__":
    fails = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok", name)
            except AssertionError as e:
                fails += 1
                print("FAIL", name, e)
    sys.exit(1 if fails else 0)
