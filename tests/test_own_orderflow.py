"""Plain-script regression tests for modules/own_orderflow.py.

All fixtures are synthetic. They validate calculations and input guards only;
they do not establish trading edge or live-exchange correctness.
"""
import sys

import pandas as pd

from modules import own_orderflow as of


def _trades(rows):
    return pd.DataFrame(rows, columns=["ts", "price", "size", "side"])


def _flat_candles(n=30):
    return pd.DataFrame({
        "open": [100.0] * n,
        "high": [100.6] * n,
        "low": [99.4] * n,
        "close": [100.1] * n,
        "volume": [10.0] * n,
    })


def test_volume_profile_poc_delta_and_big_bin():
    rows = [(i, 100.0, 1.0, "buy") for i in range(3)]
    rows += [(10 + i, 101.0, 10.0, "sell") for i in range(2)]
    rows += [(20, 102.0, 1.0, "buy"), (21, 103.0, 1.0, "sell")]
    profile = of.volume_profile(_trades(rows), tick=1.0, big_mult=3.0)
    assert profile["poc"] == 101.0
    assert profile["total"] == 25.0
    assert [row["price"] for row in profile["big"]] == [101.0]
    row = next(row for row in profile["bins"] if row["price"] == 101.0)
    assert row["delta"] == -20.0


def test_volume_profile_filters_bad_prints_and_empty_input():
    rows = [(1, 10.0, 2.0, "BUY"), (2, float("nan"), 3.0, "buy"),
            (3, 11.0, -1.0, "sell"), (4, 12.0, 1.0, "unknown")]
    profile = of.volume_profile(_trades(rows), tick=1.0)
    assert profile["total"] == 2.0
    assert profile["bins"][0]["delta"] == 2.0
    empty = of.volume_profile(_trades([]), tick=0.5)
    assert empty == {"poc": None, "total": 0.0, "bins": [], "big": []}


def test_volume_profile_rejects_invalid_tick():
    try:
        of.volume_profile(_trades([]), tick=0)
    except ValueError:
        return
    raise AssertionError("zero tick must be rejected")


def test_absorption_bullish_when_sells_hit_level_and_price_holds():
    rows = [(0.0, 50.0, 1.0, "sell") for _ in range(6)]
    rows += [(1.0, 49.99, 0.1, "buy"), (1.5, 50.01, 0.1, "sell"),
             (2.0, 50.02, 0.1, "buy"), (2.5, 50.03, 0.1, "buy")]
    rows += [(3.0, 50.0, 0.1, "sell")]
    events = of.absorption_events(_trades(rows), window_s=60, range_pct=0.1, tick=0.01)
    assert len(events) == 1
    assert events[0]["side"] == "bullish"
    assert events[0]["level"] == 50.0
    assert events[0]["strength_pct"] > 80


def test_absorption_skips_wide_range_and_invalid_rows():
    wide = _trades([(0, 50, 1, "sell"), (1, 51, 1, "sell"),
                    (2, 50, 1, "sell"), (3, 51, 1, "sell")])
    assert of.absorption_events(wide, range_pct=0.05) == []
    bad = _trades([(0, 50, 1, "buy"), (1, 50, 1, "hold")])
    assert of.absorption_events(bad) == []


def test_absorption_rejects_invalid_window_and_tick():
    for kwargs in ({"window_s": 0}, {"tick": 0}):
        try:
            of.absorption_events(_trades([]), **kwargs)
        except ValueError:
            continue
        raise AssertionError(f"invalid parameters not rejected: {kwargs}")


def test_order_block_bullish_and_bearish_detection():
    c = _flat_candles()
    c.loc[30, ["open", "high", "low", "close", "volume"]] = [100, 100.6, 99.3, 99.5, 10]
    c.loc[31, ["open", "high", "low", "close", "volume"]] = [100.5, 104.2, 100.4, 104, 80]
    bullish = [x for x in of.order_blocks(c, atr_n=5, impulse_atr=1.5, break_n=10)
               if x["side"] == "bullish"]
    assert bullish and bullish[-1]["ts_index"] == 30
    assert 0 <= bullish[-1]["strength_pct"] <= 100
    assert bullish[-1]["mitigated"] is False

    d = _flat_candles()
    d.loc[30, ["open", "high", "low", "close", "volume"]] = [100, 100.6, 99.3, 100.5, 10]
    d.loc[31, ["open", "high", "low", "close", "volume"]] = [99.5, 99.6, 95.8, 96, 80]
    bearish = [x for x in of.order_blocks(d, atr_n=5, impulse_atr=1.5, break_n=10)
               if x["side"] == "bearish"]
    assert bearish and bearish[-1]["ts_index"] == 30


def test_order_block_does_not_treat_doji_as_opposite_candle():
    c = _flat_candles()
    c.loc[29, ["open", "close"]] = [100, 100]  # doji is neither side
    c.loc[30, ["open", "high", "low", "close", "volume"]] = [100, 100.6, 99.3, 99.5, 10]
    c.loc[31, ["open", "high", "low", "close", "volume"]] = [100.5, 104.2, 100.4, 104, 80]
    result = of.order_blocks(c, atr_n=5, impulse_atr=1.5, break_n=10)
    assert result and result[-1]["ts_index"] == 30


def test_order_block_validates_columns_and_bad_ohlcv():
    try:
        of.order_blocks(pd.DataFrame({"close": [1]}))
    except ValueError:
        pass
    else:
        raise AssertionError("missing candle columns must be rejected")
    c = _flat_candles()
    c.loc[0, "high"] = float("nan")
    try:
        of.order_blocks(c)
    except ValueError:
        return
    raise AssertionError("non-finite candles must be rejected")


def test_nearest_target_respects_direction_and_min_distance():
    assert of.nearest_target(100, "up", [99, 100.2, 103], 1) == {
        "level": 103.0, "distance_atr": 3.0
    }
    assert of.nearest_target(100, "down", [99, 100.2, 103], 1) == {
        "level": 99.0, "distance_atr": 1.0
    }
    assert of.nearest_target(100, "up", [100.1], 1) is None


def test_nearest_target_rejects_unknown_direction_and_bad_atr():
    for args in ((100, "sideways", [101], 1), (100, "up", [101], 0)):
        try:
            of.nearest_target(*args)
        except ValueError:
            continue
        raise AssertionError(f"invalid target input not rejected: {args}")


def test_nearest_target_filters_non_finite_levels():
    result = of.nearest_target(100, "up", [float("nan"), 102], 1)
    assert result == {"level": 102.0, "distance_atr": 2.0}


if __name__ == "__main__":
    failures = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok", name)
            except Exception as exc:
                failures += 1
                print("FAIL", name, repr(exc))
    sys.exit(1 if failures else 0)
