"""Chart JS cpFind() (modules/ws/10_feeds_charts_math.js) finds the same chart patterns and lines as modules/patterns.find. Needs node."""
import json, os, subprocess, sys
import numpy as np
import pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import patterns  # noqa: E402

src = open(os.path.join(ROOT, "modules", "ws", "10_feeds_charts_math.js"), encoding="utf8").read()
block = src[src.index("const CP_W"):src.index("/* Volume profile")]
js = (block + "\nconst cases = JSON.parse(require('fs').readFileSync(0, 'utf8'));\n"
      "console.log(JSON.stringify(cases.map(r => cpFind(r.map(b => ({h:b[0], l:b[1], c:b[2]}))))));")

rng = np.random.default_rng(11)
cases = []
for k in range(300):
    n = 160
    drift = rng.choice([-1, 0, 1]) * 0.002
    t = np.arange(n)
    wave = 0.03 * np.sin(t / rng.uniform(5, 14)) * (1 - (t / n) * rng.uniform(0, 0.9))   # some converge (wedges / triangles)
    c = 100 * np.exp(np.cumsum(rng.normal(drift, 0.006, n)) + wave)
    o = np.r_[c[0], c[:-1]]
    h = np.maximum(o, c) * (1 + np.abs(rng.normal(0, 0.003, n)))
    lo = np.minimum(o, c) * (1 - np.abs(rng.normal(0, 0.003, n)))
    cases.append(np.c_[h, lo, c, o].round(6).tolist())


def shape(path, per):   # clean synthetic shapes for the 2026-12-04 patterns (double top, flag, cup and handle, rounding bottom)
    xs = []
    for k in range(len(path) - 1):
        xs += [path[k] + (path[k + 1] - path[k]) * j / per[k] for j in range(per[k])]
    xs.append(path[-1]); c = np.array(xs); o = np.r_[c[0], c[:-1]]
    return np.c_[np.maximum(o, c) + 0.3, np.minimum(o, c) - 0.3, c, o].round(6).tolist()


shapes = [shape([80, 100, 90, 100, 88], [30, 12, 12, 10]),
          shape([100, 98, 101, 99, 100, 99, 100, 99, 100, 125, 123, 121, 120], [15] * 8 + [8, 4, 4, 4]),
          shape([100, 98, 101, 99, 100, 99, 100, 99, 100, 75, 77, 79, 80], [15] * 8 + [8, 4, 4, 4]),
          shape([110, 100, 92, 90, 92, 100, 109.5, 105, 107], [5, 15, 10, 10, 15, 15, 6, 5]),
          shape([110, 100, 92, 90, 92, 100, 109.5], [5, 15, 10, 10, 15, 15]),
          shape([100, 98, 101, 99, 100, 99, 100, 99, 100, 125, 124, 121, 123, 122, 122.5], [15] * 8 + [8, 3, 3, 3, 3, 3])]


def island(up):   # gap into a 4-bar island, then a gap out of it
    s = shape([90, 100] if up else [110, 100], [60]); p = s[-1][2]; g = 3 if up else -3
    return s + [[p + g + 0.5, p + g - 0.5, p + g, p + g]] * 4 + [[p + 0.5, p - 0.5, p, p]]


shapes += [shape([100, 100], [40])[:-1] + shape([100, 103, 98, 105, 95, 107, 93, 100], [8, 10, 10, 10, 10, 10, 8]),   # megaphone
           shape([80, 100, 95, 104, 91, 101, 96, 99.5, 94], [30, 8, 8, 10, 10, 8, 8, 6]),                            # diamond top
           shape([120, 100, 105, 96, 109, 99, 104, 100.5, 106], [30, 8, 8, 10, 10, 8, 8, 6]),                        # diamond bottom
           island(True), island(False),
           shape([100, 103, 115, 104], [30, 15, 25]),                                                                  # bump-and-run top
           shape([115, 112, 100, 111], [30, 15, 25])]                                                                  # bump-and-run bottom
cases += shapes
out = subprocess.run(["node", "-e", js], input=json.dumps([[r[:3] for r in cs] for cs in cases]), capture_output=True, text=True, timeout=120)
assert out.returncode == 0, out.stderr
jsr = json.loads(out.stdout)
bad, found = [], {}
for i, (cs, jr) in enumerate(zip(cases, jsr)):
    df = pd.DataFrame(cs, columns=["high", "low", "close", "open"])
    pr = patterns.find(df)
    if set(pr) != set(jr):
        bad.append((i, sorted(pr), sorted(jr)))
        continue
    for k, lines in pr.items():
        found[k] = found.get(k, 0) + 1
        for a, b in zip(lines, jr[k]):
            assert np.allclose([float(x) for x in a], b, rtol=1e-6, atol=1e-6), (i, k, a, b)
assert not bad, bad[:3]
assert len(found) >= 5, found
assert {"cp_dbl_top", "cp_flag_bull", "cp_flag_bear", "cp_cup_handle", "cp_round_bottom", "cp_broadening",
        "cp_diamond_top", "cp_diamond_bottom", "cp_island_top", "cp_island_bottom", "cp_bump_top", "cp_bump_bottom"} <= set(found), found
print("test_chart_patterns_js_parity: OK", len(cases), "cases", found)
