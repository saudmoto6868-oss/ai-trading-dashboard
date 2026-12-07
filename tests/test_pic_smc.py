"""modules/pic_smc.find on hand-built candles: one positive and one negative case per detector, long side and its mirror
(short side), plus the output contract. Rules: docs/X77_PREREG_2026-12-06_SMC.md.
Run: PYTHONPATH=. python3 tests/test_pic_smc.py"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests"))
from modules import pic_smc as P  # noqa: E402
from test_pic_patterns import bars, mirror  # noqa: E402

# swing low 99.7 (bar 20), swing high 105.3 (bar 25), then bar 30 sweeps the low and closes back above it
SWEEP = ([120, 100, 105, 101], [20, 5, 4])
S30 = [101, 101.2, 99.0, 100.5]
M1 = [S30, [100.5, 102.3, 100.4, 102.2], [102.2, 104.5, 102.1, 104.4], [104.4, 106.2, 104.2, 106]]        # FVG 102.3 - 104.2, shift at bar 33
M1_NO_SHIFT = M1[:3] + [[104.4, 105.2, 104.2, 105.0]]                                                    # no close above 105.3
OTE = [S30, [100.5, 102.6, 100.4, 102.5], [102.5, 103.4, 101.6, 103.2], [103.2, 104.4, 102.5, 104.2],
       [104.2, 106.2, 103.3, 106]]                                                                       # FVG 101.2 - 101.6, deep in the leg
IND = [[106, 107, 105.8, 106.8], [106.8, 107.2, 106.3, 106.5], [106.5, 106.6, 105.0, 105.3], [105.3, 106.2, 105.2, 106],
       [106, 106.8, 105.8, 106.6]]                                                                       # minor low 105.0 above the FVG
LOWS = ([112, 100, 105, 100.1, 104, 100.5], [12, 5, 5, 4, 4])                                             # swing lows 99.7 and 99.8
HIGHS = ([93, 105, 101, 104.9, 102, 104.2], [12, 5, 5, 4, 3])                                             # swing highs 105.3 and 105.2
BASE = [[104.2, 104.9, 104.0, 104.6], [104.6, 105.0, 104.1, 104.3], [104.3, 104.9, 104.0, 104.7], [104.7, 105.0, 104.2, 104.5]]
# name -> (candles, long id, expected on the long side: None = no hit, else the state)
CASES = {
    "m1 forming": (bars(*SWEEP, extra=M1), "pic_m1_long", "forming"),
    "m1 retested": (bars(*SWEEP, extra=M1 + [[106, 106.5, 105.5, 106.2], [106.2, 106.3, 104.0, 105]]), "pic_m1_long", "triggered"),
    "m1 no shift": (bars(*SWEEP, extra=M1_NO_SHIFT), "pic_m1_long", None),
    "m2 inducement taken": (bars(*SWEEP, extra=M1 + IND + [[106.6, 106.7, 104.6, 104.9]]), "pic_m2_long", "forming"),
    "m2 inducement not taken": (bars(*SWEEP, extra=M1 + IND + [[106.6, 107, 106.2, 106.9]]), "pic_m2_long", None),
    "m3 ote": (bars(*SWEEP, extra=OTE), "pic_m3_long", "forming"),
    "m3 fvg above ote": (bars(*SWEEP, extra=M1), "pic_m3_long", None),
    "fakeout": (bars(*LOWS, extra=[[100.5, 100.6, 98.6, 98.9], [98.9, 100.6, 98.7, 100.4], [100.4, 101.2, 100.2, 101]]),
                "pic_fakeout_long", "triggered"),
    "fakeout real break": (bars(*LOWS, extra=[[100.5, 100.6, 98.6, 98.9], [98.9, 99.2, 98.3, 98.5], [98.5, 98.9, 98.0, 98.2],
                                              [98.2, 98.6, 97.8, 98.0]]), "pic_fakeout_long", None),
    "flag limit": (bars(*HIGHS, extra=BASE + [[104.5, 106.6, 104.4, 106.4]]), "pic_flag_limit_long", "forming"),
    "flag limit retested": (bars(*HIGHS, extra=BASE + [[104.5, 106.6, 104.4, 106.4], [106.4, 106.5, 104.9, 105.6]]),
                            "pic_flag_limit_long", "triggered"),
    "flag limit weak break": (bars(*HIGHS, extra=BASE + [[104.5, 105.8, 104.4, 105.6]]), "pic_flag_limit_long", None),
    "compression": (bars([110, 103, 120, 108, 114, 105, 109, 103, 110.5, 111], [5, 8, 6, 4, 5, 4, 4, 3, 1]),
                    "pic_compression_long", "triggered"),
    "compression legs not shrinking": (bars([110, 103, 120, 108, 114, 105, 112.5, 103, 113.5, 114], [5, 8, 6, 4, 5, 4, 4, 3, 1]),
                                       "pic_compression_long", None),
}
SHORT = dict(P.PIC_IDS)
KEYS = {"id", "name", "dir", "state", "entry", "stop", "target", "i", "pts"}


def check_contract(d, res):
    assert [h["i"] for h in res] == sorted((h["i"] for h in res), reverse=True), "newest first"
    assert len({h["id"] for h in res}) == len(res), "one hit per id"
    for h in res:
        assert set(h) == KEYS and h["id"] in P.PIC_NAMES and h["name"] == P.PIC_NAMES[h["id"]] and len(h["name"]) == 2, h
        assert len(d) - 10 <= h["i"] < len(d) and h["state"] in ("forming", "triggered"), h
        up = h["dir"] == "long"
        assert (h["stop"] < h["entry"] < h["target"]) if up else (h["stop"] > h["entry"] > h["target"]), h
        if h["state"] == "triggered":
            assert (d[-1]["c"] > h["entry"]) if up else (d[-1]["c"] < h["entry"]), h
        assert len(h["pts"]) >= 3 and all(0 <= i < len(d) for i, _ in h["pts"]), h


def hit(name, side="long"):
    d, pid, _ = CASES[name]
    return {x["id"]: x for x in P.find(d if side == "long" else mirror(d))}[pid if side == "long" else SHORT[pid]]


if __name__ == "__main__":
    passed = 0
    for name, (d, pid, want) in CASES.items():
        for side, data, tid in (("long", d, pid), ("short", mirror(d), SHORT[pid])):
            res = P.find(data)
            check_contract(data, res)
            got = {h["id"]: h for h in res}
            if want is None:
                assert tid not in got, (name, side, got[tid] if tid in got else None)
            else:
                assert tid in got, (name, side, sorted(got))
                assert got[tid]["dir"] == side and got[tid]["state"] == want, (name, side, got[tid])
            passed += 1

    def near(x, y):
        return abs(x - y) < 1e-9

    h = hit("m1 forming")                       # entry = FVG top, stop under the sweep low 99.0, target = high of the 40 bars before
    assert near(h["entry"], 104.2) and 98 < h["stop"] < 99.0 and near(h["target"], 120.3) and h["i"] == 33 and h["pts"][0] == [20, 99.7], h
    h = hit("m1 forming", "short")
    assert near(h["entry"], 95.8) and 101.0 < h["stop"] < 102 and near(h["target"], 79.7), h
    ids = {x["id"] for x in P.find(CASES["m1 forming"][0])}
    assert "pic_m2_long" not in ids and "pic_m3_long" not in ids, ids      # the plain model 1 is neither model 2 nor model 3
    h, h1 = hit("m2 inducement taken"), {x["id"]: x for x in P.find(CASES["m2 inducement taken"][0])}["pic_m1_long"]
    assert (h["entry"], h["stop"], h["target"], h["i"]) == (h1["entry"], h1["stop"], h1["target"], h1["i"]), (h, h1)
    h = hit("m3 ote")                           # FVG 101.2 - 101.6 inside the 0.62 - 0.79 zone of the leg 99.0 - 106.2
    assert near(h["entry"], 101.6) and h["i"] == 34 and near(h["target"], 120.3), h
    assert "pic_m1_long" in {x["id"] for x in P.find(CASES["m3 ote"][0])}
    h = hit("fakeout")                          # stop under the fake low 98.6, target = high between the two lows
    assert near(h["entry"], 100.4) and 97.6 < h["stop"] < 98.6 and near(h["target"], 105.3), h
    h = hit("flag limit")                       # entry = base high, stop under the base low 104.0, target = 2 R
    assert near(h["entry"], 105.0) and 103 < h["stop"] < 104.0 and near(h["target"], h["entry"] + 2 * (h["entry"] - h["stop"])), h
    h = hit("compression")                      # target = first pivot high, stop under the last low 102.7
    assert near(h["entry"], 110.5) and 101.7 < h["stop"] < 102.7 and near(h["target"], 120.3) and len(h["pts"]) == 8, h
    passed += 9
    assert P.find(CASES["fakeout"][0][:20]) == [] and P.find([]) == []     # too short
    stale = CASES["fakeout"][0] + bars([101, 102], [12])[1:]                # the same fakeout, 12 bars later: no longer fresh
    assert "pic_fakeout_long" not in {x["id"] for x in P.find(stale)}
    dead = CASES["m1 forming"][0] + [{"t": 34, "o": 106, "h": 106.1, "l": 98.0, "c": 98.5, "v": 1.0}]   # a later bar reached the stop
    assert "pic_m1_long" not in {x["id"] for x in P.find(dead)}
    passed += 3
    print("test_pic_smc: OK", passed, "checks")
