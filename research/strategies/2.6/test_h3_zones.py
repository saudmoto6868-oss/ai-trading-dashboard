import unittest
from h3_zones import Bar, classify_zones, RATIO


def path_bars(keys, step_bars=5, wick=0.2):
    """Close path through key prices; turning points made strict extremes."""
    closes, key_idx = [keys[0]], [0]
    for a, b in zip(keys, keys[1:]):
        for k in range(1, step_bars + 1):
            closes.append(a + (b - a) * k / step_bars)
        key_idx.append(len(closes) - 1)
    rows = []
    for i, c in enumerate(closes):
        o = closes[i - 1] if i else c
        rows.append([o, max(o, c) + wick, min(o, c) - wick, c])
    for j in range(1, len(keys) - 1):
        idx = key_idx[j]
        if keys[j] > keys[j - 1] and keys[j] > keys[j + 1]:
            rows[idx][1] += 1.0
        elif keys[j] < keys[j - 1] and keys[j] < keys[j + 1]:
            rows[idx][2] -= 1.0
    return [Bar(f"2026-01-01T{i // 60:02d}:{i % 60:02d}:00+00:00", *r) for i, r in enumerate(rows)]


def tail(price, n=60, start=0):
    return [Bar(f"2026-01-02T{(start + i) // 60:02d}:{(start + i) % 60:02d}:00+00:00",
                price, price + 0.2, price - 0.2, price) for i in range(n)]


def leg_90_130(extra=None):
    keys = extra or [110, 90, 130, 120, 128]
    return path_bars(keys) + tail(128)


def find_leg(zs, start=90, rng=40):
    hits = [z for z in zs if z.leg_side == "BUY" and abs(z.leg_start - start) < 2
            and abs(z.leg_range - rng) < 3]
    return hits[0] if hits else None


def rising(n):
    return [100.0 + i * 0.5 for i in range(n)]


def falling(n):
    return [1000.0 - i * 0.5 for i in range(n)]


class ZoneMath(unittest.TestCase):
    def test_inside_outside_are_end_pm_range_over_ratio(self):
        bars = leg_90_130()
        z = find_leg(classify_zones(bars, htf_bars=[1.0] * len(bars)))
        self.assertIsNotNone(z, "expected the 90->130 up leg")
        self.assertAlmostEqual(z.inside, z.leg_end - z.leg_range / RATIO, places=6)
        self.assertAlmostEqual(z.outside, z.leg_end + z.leg_range / RATIO, places=6)
        self.assertAlmostEqual(z.band, round(0.1 * z.atr, 10), places=9)

    def test_invalidation_drops_leg_when_close_breaks_start(self):
        bars = path_bars([110, 90, 130, 80]) + tail(80)
        zs = classify_zones(bars, htf_bars=[1.0] * len(bars), htf_fast=3, htf_slow=10)
        self.assertIsNone(find_leg(zs))

    def test_noise_filter_removes_legs_below_atr_threshold(self):
        bars = leg_90_130()
        htf = [1.0] * len(bars)
        self.assertIsNotNone(find_leg(classify_zones(bars, htf_bars=htf, atr_k=0.0, htf_fast=3, htf_slow=10)))
        self.assertIsNone(find_leg(classify_zones(bars, htf_bars=htf, atr_k=50.0, htf_fast=3, htf_slow=10)))


class Roles(unittest.TestCase):
    def _leg(self, htf_series):
        bars = leg_90_130()
        htf = htf_series + [htf_series[-1]] * (len(bars) - len(htf_series))
        z = find_leg(classify_zones(bars, htf_bars=htf, htf_fast=3, htf_slow=10))
        self.assertIsNotNone(z)
        return z

    def test_uptrend_pullback_is_entry_inside_long(self):
        z = self._leg(rising(260))
        self.assertEqual((z.htf_trend, z.state, z.role, z.action_side),
                         ("UP", "pullback", "entry_inside", "BUY"))

    def test_downtrend_pullback_is_reversal_watch_short(self):
        z = self._leg(falling(260))
        self.assertEqual((z.htf_trend, z.role, z.action_side),
                         ("DOWN", "reversal_watch", "SELL"))


class Causality(unittest.TestCase):
    def test_leg_geometry_unchanged_when_future_bars_appended(self):
        base = leg_90_130([110, 90, 130, 120, 128, 110, 125])
        extra = tail(125, n=50, start=len(base))
        htf_long = [1.0] * (len(base) + len(extra))
        short = {(z.leg_side, round(z.leg_start, 6), round(z.leg_end, 6)): (z.inside, z.outside)
                 for z in classify_zones(base, htf_bars=htf_long[:len(base)], htf_fast=3, htf_slow=10)}
        self.assertTrue(short)
        for z in classify_zones(base + extra, htf_bars=htf_long, htf_fast=3, htf_slow=10):
            k = (z.leg_side, round(z.leg_start, 6), round(z.leg_end, 6))
            if k in short:
                self.assertAlmostEqual(z.inside, short[k][0], places=9)
                self.assertAlmostEqual(z.outside, short[k][1], places=9)


if __name__ == "__main__":
    unittest.main()
