"""Tests for modules/strategy_marks.py (plain script). Synthetic candles: proves the logic, not any strategy's edge."""
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd  # noqa: E402
from modules import strategy_marks as sm  # noqa: E402
from modules import strategy_lab as sl  # noqa: E402


def _df(n=700, seed=5):
    rnd = random.Random(seed)
    px, rows = 3850.0, []
    for i in range(n):
        o = px
        c = o + rnd.uniform(-4, 4) + (0.8 if (i // 60) % 2 == 0 else -0.8)
        h, l = max(o, c) + rnd.uniform(0, 2), min(o, c) - rnd.uniform(0, 2)
        rows.append((pd.Timestamp("2026-01-01") + pd.Timedelta(hours=i), o, h, l, c, 1000.0))
        px = c
    return pd.DataFrame(rows, columns=["time", "open", "high", "low", "close", "volume"])


def test_marks_levels_and_exit_rules():
    df = _df()
    t0 = time.time()
    ms = sm.marks(df, "1h", stride=4)
    took = time.time() - t0
    assert ms, "synthetic trend data should give some signals"
    for m in ms:
        assert m["exit_i"] >= m["i"] and m["exit_i"] - m["i"] <= sl.HORIZON["1h"]
        if m["side"] == "LONG":
            assert m["stop"] < m["entry"] < m["target"], m
        else:
            assert m["target"] < m["entry"] < m["stop"], m
        stop_d = abs(m["entry"] - m["stop"])
        assert abs(abs(m["target"] - m["entry"]) - sl.RR * stop_d) < 1e-6
        assert m["why"] in ("stopped", "target", "time")
    print(f"ok marks: {len(ms)} setups, levels and exit order consistent ({took:.1f}s for {len(df)} bars)")


def test_each_key_has_its_own_colour():
    keys = sorted(sm.sl.SCHOOL)
    cols = {k: sm.colour_for(k, keys) for k in keys}
    assert len(set(cols.values())) == len(keys), "two strategies share a colour"
    print(f"ok colours: {len(keys)} strategies, all distinct")


def test_chart_html_has_legend_and_marks():
    df = _df(n=400)
    ms = sm.marks(df, "1h", stride=4)
    html = sm.chart_html(df, ms, height=400)
    assert 'id="c"' in html and 'data-k=' in html or not ms
    print("ok chart html built")


def test_export_payload_for_workspace():
    import json, tempfile
    from pathlib import Path
    df = _df(n=500)
    payload = sm.export(df, "1h", "XTEST")
    assert payload["symbol"] == "XTEST" and payload["tf"] == "1h" and payload["marks"]
    t_first, t_last = int(df["time"].iloc[0].value // 10**6), int(df["time"].iloc[-1].value // 10**6)
    for m in payload["marks"]:
        assert t_first <= m["t"] <= m["te"] <= t_last and m["colour"].startswith("#")
    json.dumps(payload)
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "XTEST_1h.json").write_text(json.dumps(payload), encoding="utf-8")
        loaded = sm.load_all(d)
    assert "XTEST|1h" in loaded and len(loaded["XTEST|1h"]["marks"]) == len(payload["marks"])
    print("ok export: epoch-ms times inside the candles, JSON round-trip, loader key symbol|tf")


if __name__ == "__main__":
    test_export_payload_for_workspace()
    test_marks_levels_and_exit_rules()
    test_each_key_has_its_own_colour()
    test_chart_html_has_legend_and_marks()
    print("strategy_marks: all ok")
