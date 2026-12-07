"""modules/pic_ma.find on hand-built candles: one positive and one negative case per detector, long side and its mirror
(short side), plus the output contract. Rules: docs/X77_PREREG_2026-12-06_MA.md.
Run: PYTHONPATH=. python3 tests/test_pic_ma.py"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests"))
from modules import pic_ma as P  # noqa: E402
from test_pic_patterns import bars, mirror  # noqa: E402

DOWN = ([110, 100], [32])
WEDGE = [[100, 100.6, 99.4, 100.3], [100.3, 100.7, 99.5, 99.9], [99.9, 100.6, 99.4, 100.2], [100.2, 100.6, 99.5, 100],
         [100, 100.4, 99.7, 100.1], [100.1, 100.4, 99.7, 100], [100, 100.4, 99.7, 100.2], [100.2, 100.4, 99.8, 100.1]]
FLAT = [[100, 100.5, 99.6, 100.2], [100.2, 100.6, 99.5, 100]] * 17
DROP = [[100, 100.2, 97.3, 97.5], [97.5, 97.7, 94.8, 95], [95, 95.2, 92.3, 92.5], [92.5, 92.7, 89.8, 90], [90, 90.2, 87.3, 87.5]]
# name -> (candles, long id, expected on the long side: None = no hit, else the state)
CASES = {
    "ribbon": (bars([110, 100, 104], [34, 6]), "pic_ma_ribbon_long", "forming"),
    "ribbon always stacked": (bars([80, 110], [45]), "pic_ma_ribbon_long", None),
    "scalp": (bars([110, 100, 105], [34, 8]), "pic_ema_scalp_long", "forming"),
    "scalp no cross": (bars([110, 98], [44]), "pic_ema_scalp_long", None),
    "wedge pop": (bars(*DOWN, extra=WEDGE + [[100.1, 102.8, 100, 102.6]]), "pic_wedge_pop_long", "triggered"),
    "wedge no pop": (bars(*DOWN, extra=WEDGE + [[100.1, 100.5, 100, 100.3]]), "pic_wedge_pop_long", None),
    "crossback": (bars([85, 100, 97, 98.25], [40, 5, 1]), "pic_ema_crossback_long", "forming"),
    "crossback lost ema20": (bars([85, 100, 95.5, 98.3], [40, 5, 1]), "pic_ema_crossback_long", None),
    "exhaustion": (bars([100, 100], [1], extra=FLAT + DROP + [[87.5, 91, 87.4, 90.8]]), "pic_exhaustion_long", "forming"),
    "exhaustion no turn": (bars([100, 100], [1], extra=FLAT + DROP + [[87.5, 89, 87.4, 88.5]]), "pic_exhaustion_long", None),
}
SHORT = dict(P.PIC_MA_IDS)
KEYS = {"id", "name", "dir", "state", "entry", "stop", "target", "i", "pts"}


def check_contract(d, res):
    assert [h["i"] for h in res] == sorted((h["i"] for h in res), reverse=True), "newest first"
    assert len({h["id"] for h in res}) == len(res), "one hit per id"
    for h in res:
        assert set(h) == KEYS and h["id"] in P.PIC_MA_NAMES and h["name"] == P.PIC_MA_NAMES[h["id"]] and len(h["name"]) == 2, h
        assert len(d) - 10 <= h["i"] < len(d) and h["state"] in ("forming", "triggered"), h
        up = h["dir"] == "long"
        assert h["id"].endswith("_long" if up else "_short"), h
        assert (h["stop"] < h["entry"] < h["target"]) if up else (h["stop"] > h["entry"] > h["target"]), h
        if h["state"] == "triggered":
            assert (d[-1]["c"] > h["entry"]) if up else (d[-1]["c"] < h["entry"]), h
        assert len(h["pts"]) >= 3 and all(0 <= i < len(d) for i, _ in h["pts"]), h
        assert [i for i, _ in h["pts"]] == sorted(i for i, _ in h["pts"]), h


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

    def one(case, pid, flip=False):
        d = CASES[case][0]
        return {x["id"]: x for x in P.find(mirror(d) if flip else d)}[pid]

    h = one("ribbon", "pic_ma_ribbon_long")                 # entry = close, target = 2R
    assert near(h["entry"], 104) and near(h["target"] - h["entry"], 2 * (h["entry"] - h["stop"])) and h["i"] == 40, h
    h = one("ribbon", "pic_ma_ribbon_short", True)
    assert near(h["entry"], 96) and near(h["entry"] - h["target"], 2 * (h["stop"] - h["entry"])), h
    h = one("scalp", "pic_ema_scalp_long")                  # fixed 1.5 ATR stop, 3 ATR target
    assert near(h["entry"], 105) and near(h["target"] - h["entry"], 2 * (h["entry"] - h["stop"])), h
    h = one("wedge pop", "pic_wedge_pop_long")              # entry = wedge high, stop = wedge low
    assert near(h["entry"], 100.7) and near(h["stop"], 99.4) and near(h["target"], 103.3), h
    h = one("crossback", "pic_ema_crossback_long")          # target = the 30-bar high, stop under the pullback low
    assert near(h["entry"], 98.25) and near(h["target"], 100.3) and h["stop"] < 96.7, h
    h = one("exhaustion", "pic_exhaustion_long")            # the bottom fades long; stop under the run low, target = EMA 10
    assert near(h["entry"], 90.8) and h["stop"] < 87.3 and 90.8 < h["target"] < 100, h
    h = one("exhaustion", "pic_exhaustion_short", True)     # the top fades short
    assert near(h["entry"], 109.2) and h["stop"] > 112.7 and h["dir"] == "short", h
    passed += 7
    assert P.find(CASES["scalp"][0][:39]) == [] and P.find([]) == []   # too short
    stale = CASES["wedge pop"][0] + bars([102.6, 103.6], [12])[1:]     # the same pop, 12 bars later: no longer fresh
    assert "pic_wedge_pop_long" not in {x["id"] for x in P.find(stale)}
    dead = CASES["wedge pop"][0] + [{"t": 99, "o": 102.6, "h": 102.7, "l": 99.3, "c": 101, "v": 1.0}]   # a later bar reached the stop
    assert "pic_wedge_pop_long" not in {x["id"] for x in P.find(dead)}
    passed += 3
    print("test_pic_ma: OK", passed, "checks")
