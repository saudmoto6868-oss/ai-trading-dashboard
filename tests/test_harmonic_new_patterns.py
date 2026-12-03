"""Deep Crab and Alternate Bat (added 2026-12-03): textbook shapes are named, the five older patterns keep their names,
and the JS mirror (HARM_RULES / harmCheck in the Workspace) names the same shapes the same way. Needs node for the JS part."""
import os, re, sys, json, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import harmonic as h

X, A = 100.0, 200.0
def shape(b, c, d):                      # bull XABCD with XA = 100: B = b of XA, C = c of AB, D = d of XA
    B = A - b * 100; C = B + c * (A - B); D = A - d * 100
    return [X, A, B, C, D]
cases = {"DeepCrab": shape(0.886, 0.5, 1.618), "AltBat": shape(0.36, 0.5, 1.13),
         "Gartley": shape(0.618, 0.5, 0.786), "Bat": shape(0.45, 0.5, 0.886), "Crab": shape(0.5, 0.5, 1.618)}
for want, pts in cases.items():
    got = h._check(*pts)
    assert got == want, (want, got)
    mirror = [2 * 150 - v for v in pts]   # the bear mirror around 150 gets the same name
    assert h._check(*mirror) == want, ("bear", want, h._check(*mirror))

html = open(os.path.join(ROOT, "modules", "workspace_app.html"), encoding="utf8").read()
m = re.search(r"const HARM_TOL = .*?;", html); r = re.search(r"const HARM_RULES = \{.*?\};", html, re.S)
f = re.search(r"const harmIn = .*?;\nfunction harmCheck\(X, A, B, C, D\)\{.*?\n\}", html, re.S)
assert m and r and f, "harmonic JS block not found"
js = m.group(0) + "\n" + r.group(0) + "\n" + f.group(0) + "\nconst C=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(Object.fromEntries(Object.entries(C).map(([k,p])=>[k,harmCheck(...p)]))));"
out = subprocess.run(["node", "-e", js], input=json.dumps(cases), capture_output=True, text=True, timeout=30)
assert out.returncode == 0, out.stderr[:300]
got = json.loads(out.stdout)
assert got == {k: k for k in cases}, got
print("test_harmonic_new_patterns: OK", sorted(got))
