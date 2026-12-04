"""Real per-candle buy / sell (taker) volume HISTORY from OKX, for the chart's CVD pane (owner 2026-12-03: "the footprint is still not the strongest").

Why: the browser footprint only has the candles this browser saw (OKX gives 100 prints per call), so CVD history was an estimate from candle shape.
OKX publishes the taker buy and sell volume per period for each coin (/api/v5/rubik/stat/taker-volume). The browser cannot read /rubik/ (no CORS
header), so the server fetches it in the background worker (modules/page_bg.py) and the page gets it inside CFG ("taker").

What it is (said on the chart): taker buy vs sell volume of the COIN on OKX (instType SPOT for spot symbols = all its spot pairs; CONTRACTS for
-SWAP / -FUTURES symbols = all its contracts), per 5m / 1H / 1D. Real trades, but per candle, not per price - the per-price footprint still needs
the recorder. Rows are [ts, sellVol, buyVol] newest first (same parser shape as modules/spot_flow.py). Public data, no key.
Not tested against live OKX here (sandbox has no access): mock-tested only."""
from __future__ import annotations

import threading
import time

OKX = "https://www.okx.com/api/v5"
PERIODS = ("5m", "1H", "1D")
MAX_COINS = 8           # rubik allows ~5 requests / 2 s per IP: 8 coins x 3 periods = 24 calls, paced
PACE_S = 0.45
TTL_S = 300
KEEP = 150              # newest rows kept per coin and period (5m = 12.5 h, 1H = 6 days, 1D = 5 months)
_lock = threading.Lock()
_CACHE: dict = {"t": 0.0, "data": {}, "ok_t": 0.0, "err": "", "tried": 0, "got": 0}   # ok_t / err / tried / got: for the system check


def coin_of(symbol: str):
    """('BTC', 'SPOT') for BTC-USDT, ('BTC', 'CONTRACTS') for BTC-USDT-SWAP; None for Hyperliquid / Yahoo / Finnhub / odd symbols."""
    s = str(symbol or "")
    if not s or ":" in s or "-" not in s:
        return None
    parts = s.split("-")
    return parts[0].upper(), ("CONTRACTS" if parts[-1].upper() in ("SWAP", "FUTURES") or parts[-1].isdigit() else "SPOT")


def parse(rows) -> list:
    """OKX rows [ts, sellVol, buyVol] (any order, strings) -> [[ts, buy, sell]] oldest first, bad rows dropped."""
    out = []
    for r in rows or []:
        try:
            t, s, b = int(r[0]), float(r[1]), float(r[2])
        except (TypeError, ValueError, IndexError):
            continue
        if t > 0 and s >= 0 and b >= 0:
            out.append([t, b, s])
    out.sort(key=lambda x: x[0])
    return out[-KEEP:]


def _get(ccy: str, inst: str, period: str):
    from modules.spot_flow import _get as get
    return get(f"{OKX}/rubik/stat/taker-volume", {"ccy": ccy, "instType": inst, "period": period}).get("data") or []


def refresh(symbols, fetch=None, now: float | None = None, sleep=time.sleep) -> int:
    """Fetch every (coin, market, period) of the first MAX_COINS coins, at most once per TTL_S. fetch(ccy, inst, period) -> raw rows.
    A failed call keeps the old rows. Returns how many series were updated."""
    now = time.time() if now is None else now
    with _lock:
        if now - _CACHE["t"] < TTL_S:
            return 0
        _CACHE["t"] = now
    fetch = fetch or _get
    coins = []
    for s in symbols or []:
        c = coin_of(s)
        if c and c not in coins:
            coins.append(c)
    coins = coins[:MAX_COINS]
    n = 0
    for ccy, inst in coins:
        for p in PERIODS:
            try:
                rows = parse(fetch(ccy, inst, p))
            except Exception as e:
                rows = None
                with _lock:
                    _CACHE["err"] = f"{ccy} {inst} {p}: {type(e).__name__}: {e}"[:200]
            if rows:
                with _lock:
                    _CACHE["data"].setdefault(f"{ccy}|{inst}", {})[p] = rows
                n += 1
            sleep(PACE_S)
    with _lock:
        _CACHE["tried"], _CACHE["got"] = len(coins) * len(PERIODS), n
        if n:
            _CACHE["ok_t"] = now
            if n == len(coins) * len(PERIODS):
                _CACHE["err"] = ""
    return n


def status() -> dict:
    with _lock:
        return {"last_ok": _CACHE["ok_t"], "err": _CACHE["err"], "tried": _CACHE["tried"], "got": _CACHE["got"], "series": sum(len(v) for v in _CACHE["data"].values())}


def _sig(x: float) -> float:
    return float(f"{x:.4g}")


def pack(rows: list, period: str) -> dict:
    """Compact form for the page: {t0, dt, i: [candle index from t0], b: [buy], s: [sell]} (4 significant digits; gaps keep their index)."""
    from modules.signal_ledger import tf_ms
    dt = tf_ms(period.lower() if period != "1D" else "1d")
    if not rows:
        return {"t0": 0, "dt": dt, "i": [], "b": [], "s": []}
    t0 = rows[0][0]
    return {"t0": t0, "dt": dt, "i": [int(round((r[0] - t0) / dt)) for r in rows], "b": [_sig(r[1]) for r in rows], "s": [_sig(r[2]) for r in rows]}


def cfg() -> dict:
    """For the page: {"BTC|SPOT": {"5m": packed, "1H": packed, "1D": packed}}. {} until the worker has fetched once."""
    with _lock:
        return {k: {p: pack(v, p) for p, v in d.items()} for k, d in _CACHE["data"].items()}
