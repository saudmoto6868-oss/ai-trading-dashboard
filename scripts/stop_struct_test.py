"""Structural stop test (pre-registered, fixed parameters, no tuning).

Question: does a stop placed beyond the nearest confirmed swing level (support for longs, resistance for shorts)
do better than the lab's fixed 1.5 ATR stop, on the SAME signals, for the four owner markets?

Rule (frozen before any result was seen):
  - entries = the lab's own walk signals (same keys, same bars), target = RR x stop distance (lab RR)
  - pivot low (long) / pivot high (short): an extreme of PIV_K bars on each side, confirmed before the signal bar
  - look back LOOKBACK bars; stop = nearest such pivot beyond the entry, minus/plus BUF ATR
  - stop distance clipped to [FLOOR, CAP] ATR; no pivot found = signal skipped in the structural arm
  - base arm = the lab's stored r (fixed STOP_ATR stop)
Split: first half of each market's bars = train (reported only, not used to pick anything), second half = test.
Gate (same spirit as the owner bar): test-half net > 0, n >= 100, and the structural arm beats the base arm on test.
Costs: COST_R of the lab, subtracted from each arm's R (planning estimate, same as the lab).
Writes data/stop_struct.json and STOP_STRUCT.md. Not evidence on its own; not wired to any live signal.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # so `modules` imports when run as a script
from modules import strategy_lab as sl
from modules.signals import atr_series

MARKETS = ("HL:xyz:GOLD", "BTC-USDT", "HL:xyz:SP500", "HL:xyz:XYZ100")
TFS = ("1h", "4h", "1d")
PIV_K, LOOKBACK, BUF, FLOOR, CAP = 3, 60, 0.2, 0.5, 3.0
ROOT = Path(__file__).resolve().parents[1]
OUT_JSON = ROOT / "data" / "stop_struct.json"
OUT_MD = ROOT / "STOP_STRUCT.md"


def pivots(lo, hi, i):
    """Confirmed pivot lows / highs (index, price) strictly before bar i: each has PIV_K bars on both sides."""
    lows, highs = [], []
    for j in range(max(PIV_K, i - LOOKBACK), i - PIV_K):
        if j + PIV_K >= i:
            break
        if lo[j] <= lo[j - PIV_K:j].min() and lo[j] <= lo[j + 1:j + PIV_K + 1].min():
            lows.append((j, lo[j]))
        if hi[j] >= hi[j - PIV_K:j].max() and hi[j] >= hi[j + 1:j + PIV_K + 1].max():
            highs.append((j, hi[j]))
    return lows, highs


def struct_stop_atr(hi, lo, cl, i, d, a):
    """Stop distance in ATR from the nearest confirmed level beyond the entry, or None if there is none."""
    if a <= 0 or np.isnan(a):
        return None
    e = cl[i]
    lows, highs = pivots(lo, hi, i)
    if d > 0:
        cand = [p for _, p in lows if p < e]
        if not cand:
            return None
        level = max(cand) - BUF * a           # nearest support below entry
        dist = (e - level) / a
    else:
        cand = [p for _, p in highs if p > e]
        if not cand:
            return None
        level = min(cand) + BUF * a           # nearest resistance above entry
        dist = (level - e) / a
    return float(min(max(dist, FLOOR), CAP))


def _stats(rs):
    x = np.asarray(rs, dtype=float)
    if not len(x):
        return {"n": 0, "avgR": None, "net": None, "win": None}
    return {"n": int(len(x)), "avgR": round(float(x.mean()), 3), "net": round(float(x.mean()) - sl.COST_R, 3),
            "win": round(100 * float((x > 0).mean()), 1)}


def run_market(sym, tf):
    df = sl._fetch(sym, tf, sl.BARS[tf]).reset_index(drop=True)
    if df is None or len(df) < 300:
        return None
    hi, lo, cl = (df[c].values for c in ("high", "low", "close"))
    atr = atr_series(df, 14).values
    events, _ = sl.walk(df, tf, stride=4)
    H = sl.HORIZON[tf]
    half = len(df) // 2
    rows = []
    for e in events:
        i, d = e["i"], e["d"]
        s = struct_stop_atr(hi, lo, cl, i, d, atr[i])
        if s is None:
            continue
        stop_d = s * atr[i]
        r_struct = sl._outcome(hi, lo, cl, i, d, stop_d, H, rr=sl.RR)
        rows.append({"i": int(i), "base": float(e["r"]), "struct": float(r_struct), "key": e["key"]})
    base_all = [e["r"] for e in events]
    return {"symbol": sym, "tf": tf, "bars": len(df), "signals": len(events), "with_struct": len(rows),
            "base_all": _stats(base_all),
            "train": {"base": _stats([r["base"] for r in rows if r["i"] < half]), "struct": _stats([r["struct"] for r in rows if r["i"] < half])},
            "test": {"base": _stats([r["base"] for r in rows if r["i"] >= half]), "struct": _stats([r["struct"] for r in rows if r["i"] >= half])}}


def main():
    out = []
    for sym in MARKETS:
        for tf in TFS:
            try:
                res = run_market(sym, tf)
            except Exception as exc:                         # keep going: one market failing must not stop the others
                print(f"skip {sym} {tf}: {type(exc).__name__} {exc}", flush=True)
                continue
            if res:
                out.append(res)
                t = res["test"]
                print(f"{sym} {tf}: signals {res['signals']}, with structure {res['with_struct']}, "
                      f"test base net {t['base']['net']} n={t['base']['n']} | struct net {t['struct']['net']} n={t['struct']['n']}", flush=True)
    OUT_JSON.parent.mkdir(exist_ok=True)
    OUT_JSON.write_text(json.dumps({"rule": {"piv_k": PIV_K, "lookback": LOOKBACK, "buf_atr": BUF, "floor_atr": FLOOR, "cap_atr": CAP,
                                             "rr": sl.RR, "cost_r": sl.COST_R}, "rows": out}, indent=1))
    L = ["# Structural stop test (pre-registered, not evidence on its own)", "",
         f"Rule frozen before results: stop beyond the nearest confirmed swing level, buffer {BUF} ATR, clipped to [{FLOOR}, {CAP}] ATR, "
         f"pivots of {PIV_K} bars each side inside the last {LOOKBACK} bars, target {sl.RR}R x stop, cost {sl.COST_R}R. "
         "Train = first half of the candles (shown, not used to pick anything). Test = second half.", "",
         "| market | tf | signals | with structure | test base net | test base n | test struct net | test struct n | struct beats base on test |",
         "|---|---|---|---|---|---|---|---|---|"]
    for r in out:
        tb, ts = r["test"]["base"], r["test"]["struct"]
        beats = "yes" if (ts["net"] is not None and tb["net"] is not None and ts["net"] > tb["net"]) else "no"
        L.append(f"| {r['symbol']} | {r['tf']} | {r['signals']} | {r['with_struct']} | {tb['net']} | {tb['n']} | {ts['net']} | {ts['n']} | {beats} |")
    passed = [r for r in out if r["test"]["struct"]["n"] >= 100 and (r["test"]["struct"]["net"] or -9) > 0
              and (r["test"]["struct"]["net"] or -9) > (r["test"]["base"]["net"] or -9)]
    L += ["", f"Rows passing the gate (test n >= 100, test net > 0, beats base on test): {len(passed)} of {len(out)}.", "",
          "Not wired to any live signal. Owner decides whether to test this forward (ledger) before any change."]
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote {OUT_JSON.name} and {OUT_MD.name}: {len(out)} market-timeframes", flush=True)


if __name__ == "__main__":
    sys.exit(main())
