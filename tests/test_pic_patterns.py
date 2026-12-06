"""modules/pic_patterns.find on hand-built candles: one positive and one negative case per detector, long side and its mirror
(short side), plus the output contract. Rules: docs/X77_PREREG_2026-12-06.md.
Run: PYTHONPATH=. python3 tests/test_pic_patterns.py"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import pic_patterns as P  # noqa: E402

W = 0.3   # wick of every built bar


def bars(path, per, extra=()):
    """Closes walk the path (per[k] bars for leg k); open = previous close; wick W each side. extra = explicit [o, h, l, c] bars."""
    cs = []
    for k in range(len(path) - 1):
        cs += [path[k] + (path[k + 1] - path[k]) * j / per[k] for j in range(per[k])]
    cs.append(path[-1])
    out = [{"t": i, "o": cs[i - 1] if i else c, "h": max(cs[i - 1] if i else c, c) + W, "l": min(cs[i - 1] if i else c, c) - W, "c": c, "v": 1.0}
           for i, c in enumerate(cs)]
    for o, h, l, c in extra:
        out.append({"t": len(out), "o": o, "h": h, "l": l, "c": c, "v": 1.0})
    return out


def mirror(d, K=200.0):   # reflect prices around K / 2: a long case becomes the short case, prices stay positive
    return [{"t": b["t"], "o": K - b["o"], "h": K - b["l"], "l": K - b["h"], "c": K - b["c"], "v": b["v"]} for b in d]


RANGE = ([100, 104, 100.5, 103.5, 100.6, 104, 101], [5, 5, 5, 5, 5, 5])   # 31 bars between 100.2 and 104.3
TREND = ([80, 100], [25])
BASE = [[100, 100.7, 99.7, 100.4], [100.4, 100.7, 99.7, 100], [100, 100.7, 99.7, 100.4], [100.4, 100.7, 99.7, 100],
        [100, 100.7, 99.7, 100.4], [100.4, 100.7, 99.7, 100], [100, 100.7, 99.7, 100.4]]
# name -> (candles, long id, expected on the long side: None = no hit, else the state)
CASES = {
    "qm forming": (bars([112, 100, 106, 96, 108, 101.5], [10, 8, 8, 8, 5]), "pic_qm_bottom", "forming"),
    "qm retested": (bars([112, 100, 106, 96, 108, 99.9], [10, 8, 8, 8, 5]), "pic_qm_bottom", "triggered"),
    "qm no lower low": (bars([112, 100, 106, 101, 108, 103], [10, 8, 8, 8, 5]), "pic_qm_bottom", None),
    "retest": (bars([90, 95, 100, 95, 100, 97, 103, 100.6, 102], [6, 6, 6, 6, 4, 5, 3, 2]), "pic_retest_long", "triggered"),
    "retest failed break": (bars([90, 95, 100, 95, 100, 97, 103, 99, 100.8], [6, 6, 6, 6, 4, 5, 3, 2]), "pic_retest_long", None),
    "spring": (bars(*RANGE, extra=[[101, 101.2, 99.2, 100.9], [100.9, 101.6, 100.8, 101.5]]), "pic_spring", "triggered"),
    "spring no reclaim": (bars(*RANGE, extra=[[101, 101.2, 99.2, 99.6], [99.6, 99.9, 99.3, 99.7], [99.7, 99.9, 99.2, 99.5],
                                              [99.5, 99.8, 99.1, 99.4]]), "pic_spring", None),
    "base break": (bars(*TREND, extra=BASE + [[100.4, 102.3, 100.3, 102]]), "pic_base_break_long", "triggered"),
    "base no break": (bars(*TREND, extra=BASE + [[100.4, 100.7, 100.1, 100.5]]), "pic_base_break_long", None),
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

    h = {x["id"]: x for x in P.find(CASES["qm forming"][0])}["pic_qm_bottom"]      # entry = first low (QM line), target = the higher high
    assert near(h["entry"], 99.7) and h["stop"] < 95.7 and near(h["target"], 108.3) and h["pts"][0] == [10, 99.7], h
    h = {x["id"]: x for x in P.find(mirror(CASES["qm forming"][0]))}["pic_qm_top"]
    assert near(h["entry"], 100.3) and h["stop"] > 104.3 and near(h["target"], 91.7), h
    h = {x["id"]: x for x in P.find(CASES["retest"][0])}["pic_retest_long"]        # level 100.3, range low 94.7 -> height 5.6
    assert h["stop"] < 100.3 < h["entry"] and near(h["target"] - h["entry"], 5.6), h
    h = {x["id"]: x for x in P.find(CASES["spring"][0])}["pic_spring"]             # stop = pierce low, target = range high
    assert near(h["entry"], 100.9) and near(h["stop"], 99.2) and near(h["target"], 104.3), h
    h = {x["id"]: x for x in P.find(CASES["base break"][0])}["pic_base_break_long"]
    assert near(h["entry"], 100.7) and near(h["target"], h["entry"] + 2 * (h["entry"] - h["stop"])), h
    passed += 5
    assert P.find(CASES["spring"][0][:20]) == [] and P.find([]) == []   # too short
    stale = CASES["spring"][0] + bars([101.5, 102], [12])[1:]           # the same spring, 12 bars later: no longer fresh
    assert "pic_spring" not in {x["id"] for x in P.find(stale)}
    passed += 2
    print("test_pic_patterns: OK", passed, "checks")
