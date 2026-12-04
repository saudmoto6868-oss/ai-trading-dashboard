"""XPIX Phase 1 (modules/xpix_trend.py): Pine parity rules on small hand-checked cases. Plain script, no network."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules import xpix_trend as X


def close_to(a, b, eps=1e-9):
    return abs(a - b) <= eps


def main():
    n = 0
    # 1) Pine ta.ema seeding: SMA of the first 3 (1,2,3) = 2, then alpha = 0.5
    e = X.ema([1, 2, 3, 4, 5], 3)
    assert math.isnan(e[0]) and math.isnan(e[1]) and close_to(e[2], 2) and close_to(e[3], 3) and close_to(e[4], 4), e
    n += 1

    # 2) ta.atr = RMA of true range: TR = [h-l], seed = SMA of first 3, then alpha = 1/3
    h = [10, 11, 12, 13, 14]
    l = [9, 10, 11, 12, 13]
    c = [9.5, 10.5, 11.5, 12.5, 13.5]
    a = X.atr(h, l, c, 3)
    # TR = [1, 1.5, 1.5, 1.5, 1.5] (h-l = 1, gap to previous close = 1.5): seed = (1+1.5+1.5)/3 = 4/3
    seed = 4.0 / 3.0
    assert close_to(a[2], seed), a
    assert close_to(a[3], (seed * 2 + 1.5) / 3), a
    assert close_to(a[4], ((seed * 2 + 1.5) / 3 * 2 + 1.5) / 3), a
    n += 1

    # 3) the signal uses EMA of the PREVIOUS closes (close[1]): shifted series never sees the current bar
    closes = [float(x) for x in range(1, 60)]
    s = X.shifted_ema(closes, 5)
    base = X.ema(closes[:-1], 5)
    assert math.isnan(s[0]), s[0]          # no previous close on the first bar
    assert close_to(s[10], base[9]), (s[10], base[9])
    n += 1

    # 4) crossover is strict: a > b now and a <= b before; equal values are not a cross
    assert X.crossover([1, 3], [2, 2]) == [False, True]
    assert X.crossover([2, 3], [2, 2]) == [False, True]          # a[0]=b[0] (<=), a[1]>b[1]
    assert X.crossover([3, 3], [2, 3]) == [False, False]
    n += 1

    # 5) full analysis on a long series: every signal has SL below and TP1 above (long), reversed for short;
    #    TP1 distance = 1.5 x SL distance; ribbon direction defined once warm
    import math as m
    base_series = [100 + 10 * m.sin(i / 6.0) + i * 0.05 for i in range(300)]
    highs = [x + 1.0 for x in base_series]
    lows = [x - 1.0 for x in base_series]
    out = X.analyse(highs, lows, base_series)
    sigs = [i for i in range(len(base_series)) if out["long"][i] or out["short"][i]]
    assert sigs, "expected at least one signal on an oscillating series"
    for i in sigs:
        d = 1 if out["long"][i] else -1
        assert (out["sl"][i] < base_series[i]) if d == 1 else (out["sl"][i] > base_series[i])
        sl_dist = abs(base_series[i] - out["sl"][i])
        tp_dist = abs(out["tp1"][i] - base_series[i])
        assert close_to(tp_dist, 1.5 * sl_dist, 1e-9), (tp_dist, sl_dist)
    assert any(x is not None for x in out["ribbon_dir"])
    n += 1
    print(f"test_xpix_trend: {n} groups passed (fixture/mock only; not checked against TradingView)")


if __name__ == "__main__":
    main()
