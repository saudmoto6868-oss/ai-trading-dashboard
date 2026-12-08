"""X77 forecast (modules/ws/24g_x77_forecast.js x77Plans): every plan it draws is a valid trade (stop / entry / target in order, price still
between stop and target, state matches the last close) and a double top gives the measured move down. Needs node.
Harmonic / Elliott / Gann plans come from their own tested finders and are stubbed out here. Run: PYTHONPATH=. python3 tests/test_x77_forecast.py"""
import json, os, subprocess
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda f: open(os.path.join(ROOT, "modules", "ws", f), encoding="utf8").read()
m, f = rd("10_feeds_charts_math.js"), rd("24g_x77_forecast.js")
js = ("const Lg = (a, b) => a; function harmFind(){ return []; } function schoolCall(){ return null; }\n"
      + m[m.index("const CP_W"):m.index("/* Volume profile")] + "\n"
      + f[f.index("const X77_SKIP"):f.index("CandleChart.prototype.x77Calc")]
      + "\nconst cases = JSON.parse(require('fs').readFileSync(0, 'utf8'));\n"
        "console.log(JSON.stringify(cases.map(r => { const d = r.map(b => ({h:b[0], l:b[1], c:b[2], o:b[3]}));"
        " const c = d[d.length-1].c, e = {id:'scan', name:'s', dir:'long', entry:c*1.001, stop:c*.99, target:c*1.03};"
        " return x77Plans(d, [e, Object.assign({}, e, {id:'st:kzs', name:'kzs', entry:c*1.0015})]); })));")
rng = np.random.default_rng(7); cases = []
for k in range(300):
    n = 160; t = np.arange(n); wave = 0.03 * np.sin(t / rng.uniform(5, 14)) * (1 - (t / n) * rng.uniform(0, 0.9))
    c = 100 * np.exp(np.cumsum(rng.normal(rng.choice([-1, 0, 1]) * 0.002, 0.006, n)) + wave); o = np.r_[c[0], c[:-1]]
    cases.append(np.c_[np.maximum(o, c) * (1 + np.abs(rng.normal(0, 0.003, n))), np.minimum(o, c) * (1 - np.abs(rng.normal(0, 0.003, n))), c, o].round(6).tolist())
xs = []; path, per = [80, 100, 90, 100, 88], [30, 12, 12, 10]   # double top at 100, neckline 90, price just under the neckline
for k in range(len(path) - 1):
    xs += [path[k] + (path[k + 1] - path[k]) * j / per[k] for j in range(per[k])]
c = np.array(xs + [path[-1]]); o = np.r_[c[0], c[:-1]]; cases.append(np.c_[np.maximum(o, c) + 0.3, np.minimum(o, c) - 0.3, c, o].round(6).tolist())
out = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(cases), capture_output=True, text=True, check=True).stdout)
n_plans = 0; ids = set()
for bars, plans in zip(cases, out):
    close = bars[-1][2]
    for p in plans:
        n_plans += 1; ids.add(p["id"]); up = p["dir"] == "long"; e, s, t = p["entry"], p["stop"], p["target"]
        assert (s < e < t) if up else (s > e > t), p
        assert (s < close < t) if up else (t < close < s), (p, close)
        if p["id"].startswith("cp_") and p["n"] == 1: assert p["state"] == ("triggered" if (close > e if up else close < e) else "forming"), p
        assert 8 <= p["bars"] <= 40 and isinstance(p["lines"], list), p
    sc = [p for p in plans if "kzs" in [p["name"]] + p["also"]]   # the two matching plans (scanner + kzs) end up in ONE drawn plan
    assert len(sc) == 1 and sc[0]["n"] >= 2 and "s" in [sc[0]["name"]] + sc[0]["also"], "two matching plans merge into one with the agreement counted"
    for p in plans: assert p["agree"] >= p["n"] or p["alt"], p
    r = [p["alt"] for p in plans]; assert r == sorted(r), "one-sided patterns first"
dt = [p for p in out[-1] if p["id"] == "cp_dbl_top"]
assert dt and dt[0]["dir"] == "short", out[-1]
q = dt[0]; assert abs(q["entry"] - 90) < 1 and abs(q["stop"] - 100) < 1 and abs(q["target"] - 80) < 1.5 and q["state"] == "triggered", q   # neckline 90, stop at the tops, target = height below
assert len(ids - {"scan"}) >= 4 and n_plans > 350, (ids, n_plans)
# the nominated scenario (x77Pick) is sticky: owner 2026-12-07, the box flipped long / short several times a minute
pj = (f[f.index("function x77Pick"):f.index("CandleChart.prototype.x77Calc")] + """
const P = (dir, entry, n, st, id) => ({id:id || dir + entry, name:id || 'p', dir, entry, target:dir === 'long' ? entry*1.03 : entry*.97, n, state:st || 'forming', alt:false, also:[]});
const k = p => p ? p.dir + ':' + p.entry : null, A = [P('long', 100, 2), P('short', 99, 1), P('long', 101, 1)], prev = {dir:'long', entry:100, target:103};
console.log(JSON.stringify({
  first: k(x77Pick(A, null)), shuffled: k(x77Pick([A[2], A[1], A[0]], null)),
  tie: k(x77Pick([P('long', 100, 1), P('short', 99, 1)], null)), close: k(x77Pick([P('long', 100, 2), P('short', 99, 1)], null)),
  alone: k(x77Pick([P('short', 99, 1)], null)), altOnly: k(x77Pick([Object.assign(P('long', 100, 3), {alt:true})], null)),
  keepSlight: k(x77Pick([P('long', 100.1, 1), P('short', 99, 3)], prev)), flipClear: k(x77Pick([P('long', 100.1, 1), P('short', 99, 4)], prev)),
  gone: k(x77Pick([P('long', 104, 1), P('short', 99, 1)], prev)), goneLead: k(x77Pick([P('short', 99, 1)], prev)),
  trig: k(x77Pick([P('long', 100, 2, 'triggered'), P('short', 99, 2)], null)) }));""")
r = json.loads(subprocess.run(["node", "-e", pj], capture_output=True, text=True, check=True).stdout)
assert r["first"] == r["shuffled"] == "long:100", r            # input order does not change the pick
assert r["tie"] is None and r["close"] is None, r              # no clear lead (needs 2, or nothing against): no side is forced
assert r["alone"] == "short:99" and r["altOnly"] is None, r    # a two-sided (alt) pattern never nominates a side
assert r["keepSlight"] == "long:100.1", r                      # the held pick survives a slightly better challenger (and its own small entry move)
assert r["flipClear"] == "short:99", r                         # ... and gives way when the other side leads by 3
assert r["gone"] is None and r["goneLead"] == "short:99", r    # the held plan is gone (done / failed / moved away): released
assert r["trig"] == "long:100", r                              # a triggered plan weighs double (2 x 2 against 2)
assert "finally { this._x7own = false; }" in f and "this._x7 = null" not in f, "ledger flag always reset; no rebuild in the middle of a bar"
assert 'src:"x77pick"' in f and os.path.exists(os.path.join(ROOT, "docs", "X77_PREREG_2026-12-08_PICK.md")), "the nominated plan is recorded forward under its own ledger source, pre-registered"
print("ok x77 forecast:", n_plans, "plans,", len(ids), "kinds", sorted(ids))
