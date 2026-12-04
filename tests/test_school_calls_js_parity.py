"""Chart JS schoolCall() (modules/ws/21c_ew_shapes.js) gives the same Elliott / Gann calls as modules/school_calls.py. Needs node."""
import json, os, subprocess, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import school_calls as sc  # noqa: E402

math_src = open(os.path.join(ROOT, "modules", "ws", "10_feeds_charts_math.js"), encoding="utf8").read()
block = math_src[math_src.index("function harmZigzag"):math_src.index("/* Harmonic patterns")]
block += math_src[math_src.index("function zzDev"):math_src.index("const HTF_CACHE")]
ew = open(os.path.join(ROOT, "modules", "ws", "21c_ew_shapes.js"), encoding="utf8").read()
block += ew[ew.index("function schoolCall"):]
js = ("const Lg = (e, a) => e;\n" + block +
      "\nconst cases = JSON.parse(require('fs').readFileSync(0, 'utf8'));\n"
      "console.log(JSON.stringify(cases.map(r => { const d = r.map((b, i) => ({t:i, h:b.h, l:b.l, c:b.c}));"
      " return ['elliott', 'gann'].map(s => { const v = schoolCall(d, s); return v ? [v.dir, +v.entry.toFixed(6), +v.stop.toFixed(6)] : null; }); })));")


def path_rows(path, per):
    out = []
    for k in range(len(path) - 1):
        for j in range(per):
            v = path[k] + (path[k + 1] - path[k]) * j / per
            out.append({"h": v * 1.001, "l": v * 0.999, "c": v})
    out.append({"h": path[-1] * 1.001, "l": path[-1] * 0.999, "c": path[-1]})
    return out


cases = [path_rows([130, 100, 150, 119], 25), path_rows([120, 150, 100, 131], 25)]
g = path_rows([130, 100], 60) + [{"h": 100.4, "l": 99.9, "c": 100.2}] * 12 + [{"h": 112, "l": 100.2, "c": 111.5}]
cases.append(g)
rng = np.random.default_rng(7)
for _ in range(150):
    c = 100 * np.exp(np.cumsum(rng.normal(0, 0.012, 140)))
    cases.append([{"h": float(x * (1 + abs(rng.normal(0, .004)))), "l": float(x * (1 - abs(rng.normal(0, .004)))), "c": float(x)} for x in c])
out = subprocess.run(["node", "-e", js], input=json.dumps(cases), capture_output=True, text=True, timeout=120)
assert out.returncode == 0, out.stderr
jsr = json.loads(out.stdout)


def py(r, fn):
    v = fn(r)
    return [v["side"], round(v["entry"], 6), round(v["stop"], 6)] if v else None


pyr = [[py(r, sc.elliott_call), py(r, sc.gann_call)] for r in cases]
bad = [(i, a, b) for i, (a, b) in enumerate(zip(pyr, jsr)) if a != b]
assert not bad, bad[:3]
hits = sum(1 for a in pyr for x in a if x)
assert pyr[0][0] and pyr[1][0] and pyr[2][1], pyr[:3]
print("test_school_calls_js_parity: OK", len(cases), "cases,", hits, "calls")
