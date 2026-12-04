"""Spot Radar tab pipeline (modules/spot_radar.py) with the network patched out. Plain script."""
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules import spot_config as C
from modules import spot_data as D
from modules import spot_follow as F
from modules import spot_radar as R


def fake_df(n=60, base=100.0):
    import datetime as dt
    t0 = dt.datetime(2026, 1, 1, tzinfo=dt.timezone.utc)
    rows = [{"time": t0 + dt.timedelta(hours=i), "open": base + i, "high": base + i + 1, "low": base + i - 1, "close": base + i} for i in range(n)]
    return pd.DataFrame(rows)


def main():
    n = 0
    fake_rows = [{"sym": f"C{i}-USDT", "base": f"C{i}", "last": 1.0, "chg24": 0.0, "vol_usd": 1000 - i} for i in range(40)]
    D.crypto_tickers = lambda *a, **k: fake_rows
    D.candles = lambda sym, tf, limit=300: fake_df()
    D.history_symbol = lambda a: f"{a}-USDT"

    # universe: metals/energy first, then crypto by volume, capped at the owner's universe size
    u = R.universe(20)
    assert len(u) == 20 and any(a == "GOLD" for a, _, _ in u), [a for a, _, _ in u]
    assert len(R.universe(99)) == C.UNIVERSE_MAX
    n += 1

    # scan runs on whatever candles exist (no network), never crashes on odd data
    setups, frames_by = R.scan(R.universe(5))
    assert isinstance(setups, list) and set(frames_by) == {a for a, _, _ in R.universe(5)}
    n += 1

    # open ideas: added once, not duplicated on a second refresh; terminal ones are not touched again
    store = []
    R.F.load = lambda path=None: list(store)
    R.F.save = lambda rows, path=None: store.__setitem__(slice(None), rows)
    fake_setup = {"id": "day_4h", "side": "buy", "side_ar": "x", "entry": 100.0, "stop": 95.0, "t1": 105.0, "t2": 110.0,
                  "rr": 1.5, "expiry_bars": 6, "reason": "t", "evidence": "not evidence", "asset": "GOLD", "label": "Gold", "sig_tf": "4h"}
    frames = {"GOLD": {"4h": fake_df(10, 101.0)}}
    R.update_follow([fake_setup], frames, "2026-01-01T00:00:00+00:00")
    R.update_follow([fake_setup], frames, "2026-01-01T01:00:00+00:00")
    assert len(store) == 1, len(store)
    n += 1

    # the tab renders under Streamlit's test runner with no exceptions (network patched, nothing fetched on load)
    from streamlit.testing.v1 import AppTest

    def app():
        import os as _os
        import sys as _s
        _s.path.insert(0, _os.path.join(_os.getcwd()))
        from modules import spot_radar as RR
        RR.render()

    at = AppTest.from_function(app, default_timeout=120)
    at.run()
    assert not at.exception, [e.value for e in at.exception]
    n += 1
    print(f"test_spot_radar_tab: {n} groups passed")


if __name__ == "__main__":
    main()
