"""Spot Radar core (owner 2026-12-04): config, strategies, follow-up state machine, store, evidence rule.
Synthetic data only, no network. Plain script."""
import os
import sys
import tempfile
from pathlib import Path

import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules import spot_backtest as B
from modules import spot_config as C
from modules import spot_follow as F
from modules import spot_ind as I
from modules import spot_strategies as S


def bars_from_closes(closes, start_hour=0, step_hours=24):
    import datetime as dt
    t0 = dt.datetime(2026, 1, 1, tzinfo=dt.timezone.utc)
    rows = []
    for i, c in enumerate(closes):
        rows.append({"time": t0 + dt.timedelta(hours=start_hour + i * step_hours), "open": float(c), "high": float(c) * 1.01, "low": float(c) * 0.99, "close": float(c)})
    return pd.DataFrame(rows)


def main():
    n = 0
    # --- config
    assert abs(C.round_trip_cost("binance_base") - 0.003) < 1e-12
    assert abs(C.round_trip_cost("binance_bnb") - 0.0025) < 1e-12
    assert C.clamp_universe(50) == C.UNIVERSE_MAX and C.clamp_universe(0) == 1
    assert C.RISK_DEFAULT == 1.0 and C.MAX_OPEN_RISK_DEFAULT == 5.0
    n += 1

    # --- strategies: day_4h fires on a pullback close above EMA20 in an uptrend; not on a flat series
    up = [100 + i for i in range(80)]
    d1 = bars_from_closes(up, step_hours=24)
    h4 = bars_from_closes(up, step_hours=4)
    # make the last CLOSED bar (second to last; the last bar is forming and dropped) touch EMA20 and close above it.
    # EMA uses closes, so iterate the close to its fixed point first, then set the low from that EMA.
    last_closed = len(h4) - 2
    x = float(h4["close"].iloc[last_closed])
    for _ in range(50):
        h4.loc[last_closed, "close"] = x
        ema_last = float(I.ema(h4["close"].iloc[:last_closed + 1], 20).iloc[-1])
        x = ema_last * 1.002
    h4.loc[last_closed, "close"] = x
    h4.loc[last_closed, "low"] = ema_last * 0.999
    sig = S.day_4h(h4, d1)
    assert sig is not None and sig["id"] == "day_4h" and sig["stop"] < sig["entry"] < sig["t1"] < sig["t2"], sig
    assert sig["evidence"] == "not evidence"
    flat = bars_from_closes([100.0] * 80, step_hours=4)
    assert S.day_4h(flat, d1) is None
    # closed-candle rule: changing only the forming (last) bar must not change the signal
    h4b = h4.copy()
    h4b.loc[len(h4b) - 1, "close"] = 1.0
    assert S.day_4h(h4b, d1)["entry"] == sig["entry"]
    n += 1

    # --- follow-up: full path to T2
    setup = {"id": "t", "side": "buy", "entry": 100.0, "stop": 95.0, "t1": 105.0, "t2": 110.0, "expiry_bars": 5}
    st = F.new(setup, "t0")
    path = [
        {"time": "1", "high": 101, "low": 99.5, "close": 100},   # fills (low <= entry)
        {"time": "2", "high": 106, "low": 100, "close": 105},    # T1
        {"time": "3", "high": 111, "low": 104, "close": 110},    # T2
    ]
    st = F.run(st, path)
    assert st["state"] == "t2_hit", st["state"]
    assert abs(F.outcome_R(st) - 2.0) < 1e-9
    assert F.step(st, path[0])["state"] == "t2_hit"          # terminal never changes
    n += 1

    # --- stop first on the fill bar (conservative), then a stop after T1 goes to breakeven exit
    st = F.run(F.new(setup, "t0"), [{"time": "1", "high": 101, "low": 94, "close": 96}])
    assert st["state"] == "stopped" and abs(F.outcome_R(st) + 1.0) < 1e-9
    st = F.run(F.new(setup, "t0"), [{"time": "1", "high": 101, "low": 99, "close": 100},
                                   {"time": "2", "high": 106, "low": 100, "close": 105},
                                   {"time": "3", "high": 104, "low": 99, "close": 100}])
    assert st["state"] == "be_exit" and abs(F.outcome_R(st)) < 1e-9
    n += 1

    # --- expiry and invalidation (neither is a trade)
    st = F.run(F.new(setup, "t0"), [{"time": str(i), "high": 102, "low": 101, "close": 101.5} for i in range(6)])
    assert st["state"] == "expired" and F.outcome_R(st) is None
    st = F.run(F.new(setup, "t0"), [{"time": "1", "high": 99, "low": 96, "close": 94}])
    assert st["state"] == "invalidated" and F.outcome_R(st) is None
    n += 1

    # --- store: atomic save, corrupt file gives an empty list (never a crash)
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "open_setups.json"
        F.save([st], p)
        assert F.load(p)[0]["state"] == "invalidated"
        p.write_text("{not json", encoding="utf8")
        assert F.load(p) == []
        assert F.load(Path(d) / "missing.json") == []
    n += 1

    # --- evidence rule: n and t both required
    assert B.evidence(10, 5.0) == "not evidence"
    assert B.evidence(40, 2.9) == "not evidence"
    assert B.evidence(40, -3.4) == "evidence"
    assert B._stats([])["label"] == "not evidence"
    n += 1
    test_scalp_5m()
    print(f"test_spot_radar_core: {n} groups passed")


def test_scalp_5m():
    from modules import spot_strategies as SS
    assert "scalp_5m" in SS.REGISTRY
    assert SS.evaluate("scalp_5m", {}) is None                      # missing frames: never guessed
    assert SS.evaluate("scalp_5m", {"5m": bars_from_closes([100.0] * 80, step_hours=1), "15m": None}) is None
    flat = bars_from_closes([100.0] * 80, step_hours=1)
    assert SS.evaluate("scalp_5m", {"5m": flat, "15m": bars_from_closes([100.0 + i for i in range(80)], step_hours=1)}) is None
    print("scalp_5m: ok")


if __name__ == "__main__":
    main()
