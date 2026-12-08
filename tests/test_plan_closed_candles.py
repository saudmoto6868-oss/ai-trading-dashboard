"""Setups never flip inside one candle (owner 2026-12-07: "the setup box flips SHORT <-> LONG from moment to moment").
The background scanner (modules/page_bg) decides on CLOSED candles only: many ticks inside the forming candle (its close / high / low
swinging far both ways) give the same direction, entry, stop and targets every time. Stubbed candles, no network.
Run: PYTHONPATH=. python3 tests/test_plan_closed_candles.py"""
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from modules import page_bg as PB  # noqa: E402
from modules.market_cache import closed_only  # noqa: E402

H = 3_600_000
now = time.time() * 1000
t_form = int(now // H * H)   # open time of the candle that is still forming

# closed_only: the forming candle goes, closed ones stay
d2 = pd.DataFrame({"time": pd.to_datetime([t_form - H, t_form], unit="ms"), "close": [1.0, 2.0]})
assert len(closed_only(d2, "1h")) == 1 and float(closed_only(d2, "1h")["close"].iloc[-1]) == 1.0
assert len(closed_only(d2, "1h", now_ms=t_form + H)) == 2   # an hour later the same candle is closed
assert len(closed_only(d2, "4h")) == 1 and closed_only(None, "1h") is None


def frame(tf_ms, tick, n=300, seed=11):
    """n candles of tf_ms; the last one is forming and its close / high / low depend on the tick."""
    r = np.random.default_rng(seed)
    c = 100 * np.exp(np.cumsum(r.normal(0, 0.008, n)))
    o = np.r_[c[0], c[:-1]]
    hi, lo = np.maximum(o, c) * 1.002, np.minimum(o, c) * 0.998
    sw = 0.06 * np.sin(tick * 0.7) + 0.03 * np.cos(tick * 1.9)   # up to about +-9 % inside the forming candle
    c[-1] = o[-1] * (1 + sw)
    hi[-1] = max(o[-1], c[-1]) * (1 + 0.01 * (tick % 3))
    lo[-1] = min(o[-1], c[-1]) * (1 - 0.01 * (tick % 4))
    last = int(now // tf_ms * tf_ms)
    t = last - (n - 1 - np.arange(n)) * tf_ms
    return pd.DataFrame({"time": pd.to_datetime(t, unit="ms"), "open": o, "high": hi, "low": lo, "close": c, "volume": 100 + r.random(n) * 50})


TF_MS = {"1m": 60_000, "5m": 300_000, "15m": 900_000, "30m": 1_800_000, "1h": H, "4h": 4 * H, "1d": 24 * H, "1w": 168 * H}
SYMS = ["BTC-USDT", "ETH-USDT", "SOL-USDT", "XRP-USDT"]
state = {"tick": 0}
PB.fetch_frames = lambda syms, tfs, limit=300, **k: ({s: {tf: frame(TF_MS.get(tf, H), state["tick"], seed=11 + i) for tf in tfs} for i, s in enumerate(syms)}, {})
PB._peer_frames = lambda syms, tf: {}


def snap():
    res, _err = PB.scan_crypto_group(SYMS, "1h")
    out = {}
    for r in res:
        e = PB.scan_entry(r, PB.closed_only(frame(H, state["tick"], seed=11 + SYMS.index(r["symbol"])), "1h"))
        pl = (e or {}).get("plan") or {}
        out[r["symbol"]] = (r["direction"], r["score"], round(pl.get("entry", 0), 8), round(pl.get("stop", 0), 8), tuple(round(x, 8) for x in pl.get("tps", [])))
    return out


first = snap()
assert first, "the scan returned nothing"
for state["tick"] in range(1, 40):
    assert snap() == first, ("plan changed inside one candle", state["tick"], snap(), first)
print("ok plans frozen inside one candle:", len(first), "symbols, 40 ticks", {k: v[0] for k, v in first.items()})
