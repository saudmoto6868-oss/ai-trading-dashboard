"""Shark and Three Drives (added 2026-12-03) + the trade plan helper. Synthetic pivots, no network."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules import harmonic as hm

# Shark, bullish: X 100, A 120, B 110 (0.5), C 124 (BC 1.4 x AB, past A), D 100 (1.0 of XC, 1.71 x BC)
assert hm._check(100, 120, 110, 124, 100) == "Shark"
assert hm._check(200, 180, 190, 176, 200) == "Shark"            # mirror: bearish
assert hm._check(100, 120, 110, 124, 115) != "Shark"            # D only 0.375 of XC: not a shark
assert 0 <= hm._fit(100, 120, 110, 124, 100, "Shark") <= 1
# the older seven keep their matches (Shark is last in the order)
assert hm._check(100, 120, 107.64, 115, 104.28) == "Gartley"

# Three Drives, bullish (three drives down): P0 150, D1 120, A 141 (0.7), D2 111.6 (1.4), B 132.18 (0.7), D3 103.37 (1.4)
td = hm.three_drives(150, 120, 141, 111.6, 132.18, 103.37)
assert td and td[0] == "bull", td
assert hm.three_drives(-150, -120, -141, -111.6, -132.18, -103.37)[0] == "bear"
assert hm.three_drives(150, 120, 141, 111.6, 132.18, 125) is None    # third drive too short

# plan: long from D, stop below D for the extension patterns, below X for the retracement ones
p = hm.plan({"name": "Shark", "dir": "bull", "pts": [(0, 100), (1, 120), (2, 110), (3, 124), (4, 100)]})
assert p["side"] == "long" and p["stop"] < p["entry"] < p["tps"][0] < p["tps"][2] == 124, p
g = hm.plan({"name": "Gartley", "dir": "bull", "pts": [(0, 100), (1, 120), (2, 107.6), (3, 115), (4, 104.3)]})
assert g["stop"] < 100 < g["entry"], g
t = hm.plan({"name": "ThreeDrives", "dir": "bull", "pts": [(0, 150), (1, 120), (2, 141), (3, 111.6), (4, 132.18), (5, 103.37)]})
assert t["stop"] < 103.37 and t["tps"][2] == 132.18, t
print("test_harmonic_shark_3drives: OK")

# finder on synthetic bars: Three Drives found after price already bounced (6 pivots ending one pivot back), in Python and in the chart JS
import json, subprocess  # noqa: E402
import pandas as pd  # noqa: E402
path = [140, 150, 120, 141, 111.6, 132.18, 103.37, 106, 108, 107]
rows = []
for k in range(len(path) - 1):
    for j in range(12):
        v = path[k] + (path[k + 1] - path[k]) * j / 12
        rows.append(dict(high=v * 1.001, low=v * 0.999, close=v))
found = hm.find_harmonics(pd.DataFrame(rows), max_age=40, vol=True)
assert found[0]["name"] == "ThreeDrives" and found[0]["dir"] == "bull", found   # its last four pivots are also an AB=CD
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "modules", "ws", "10_feeds_charts_math.js"), encoding="utf8").read()
block = src[src.index("const HARM_TOL"):src.index("/* Volume profile")].replace("const ", "var ")
js = ("var TFSEC={}, nowS=()=>0;\n" + block + "\nconst d=JSON.parse(require('fs').readFileSync(0,'utf8')).map((r,i)=>({t:i,o:r.close,h:r.high,l:r.low,c:r.close}));\n"
      "console.log(JSON.stringify([harmCheck(100,120,110,124,100), harmCheck(200,180,190,176,200), harmFind(d,5).map(x=>x.name+':'+x.dir)]));")
out = subprocess.run(["node", "-e", js], input=json.dumps(rows), capture_output=True, text=True, timeout=60)
assert out.returncode == 0, out.stderr
jo = json.loads(out.stdout)
assert jo[:2] == ["Shark", "Shark"] and "ThreeDrives:bull" in jo[2], out.stdout
print("test_harmonic_shark_3drives finder + JS: OK")

# AB=CD and 5-0 (added 2026-12-04): ratio functions, Python finder and the chart JS finder on the same bars
assert hm.abcd(120, 100, 112, 92)[0] == "bull" and hm.abcd(-120, -100, -112, -92)[0] == "bear"
assert hm.abcd(120, 100, 112, 100) is None                      # CD too short (does not pass B)
assert hm.five_o(130, 100, 120, 92, 148, 120)[0] == "bull"
assert hm.five_o(130, 100, 120, 92, 148, 100) is None           # D 86 % of BC, not 50 %


def bars_of(path, per=12):
    out = []
    for k in range(len(path) - 1):
        for j in range(per):
            v = path[k] + (path[k + 1] - path[k]) * j / per
            out.append(dict(high=v * 1.001, low=v * 0.999, close=v))
    return out


for name, path in (("ABCD", [110, 120, 100, 112, 92, 95, 97, 96]), ("FiveO", [125, 130, 100, 120, 92, 148, 120, 123, 125, 124])):
    b = bars_of(path)
    got = [f["name"] for f in hm.find_harmonics(pd.DataFrame(b), max_age=40, vol=True)]
    assert name in got, (name, got)
    out = subprocess.run(["node", "-e", ("var TFSEC={}, nowS=()=>0;\n" + block + "\nconst d=JSON.parse(require('fs').readFileSync(0,'utf8')).map((r,i)=>({t:i,o:r.close,h:r.high,l:r.low,c:r.close}));\n"
                                         "console.log(JSON.stringify(harmFind(d,5).map(x=>x.name)));")], input=json.dumps(b), capture_output=True, text=True, timeout=60)
    assert out.returncode == 0, out.stderr
    assert name in json.loads(out.stdout), (name, out.stdout)
    p = [f for f in hm.find_harmonics(pd.DataFrame(b), max_age=40, vol=True) if f["name"] == name][0]
    pl = hm.plan(p)
    assert pl["side"] == "long" and pl["stop"] < pl["entry"] < pl["tps"][0], pl
print("test_harmonic_shark_3drives ABCD + 5-0: OK")
