"""XPIX-SHIX-FIX M7 - Phase 1 port: trend core (docs/indicators/XPIX_SHIX_M7_PORT_PLAN.md).
Pure functions, no chart, no orders. Source: 'XPIX-SHIX-FIX_M7  107.txt' lines 200-226, 331-363, 483, 636-652.

Parity rules copied from Pine:
- ta.ema: seed = simple average of the first n bars, then alpha = 2/(n+1). (pandas ewm seeds differently, so it is NOT used.)
- ta.atr = ta.rma(true range, n): seed = simple average of the first n true ranges, then alpha = 1/n.
- The signal uses ta.ema(close[1], n): the EMA of the PREVIOUS closes, so it never sees the current bar.
- barstate.isconfirmed: this module only evaluates CLOSED bars (the caller passes closed bars only).
Not verified against TradingView in this sandbox (Pine cannot run here): mock/fixture-tested only."""
from __future__ import annotations

import math

RIBBON_LENGTHS = (5, 11, 15, 18, 21, 24, 28, 34)   # ema1Len..ema8Len (inputs 200-214)
SIG_FAST, SIG_SLOW = 11, 34                        # ema2Len, ema8Len (signal pair)
ATR_LEN = 14                                       # atrLen (line 228)
SL_MULT = 2.0                                      # atrrMultiplier (line 222)
TP_FACTOR = 1.5                                    # atrrTPFactor (line 226): TP1 = this x SL distance
NAN = float("nan")


def ema(values: list[float], n: int) -> list[float]:
    """Pine ta.ema: SMA seed over the first n values, then the recursive EMA."""
    out = [NAN] * len(values)
    if n <= 0 or len(values) < n:
        return out
    prev = sum(values[:n]) / n
    out[n - 1] = prev
    a = 2.0 / (n + 1)
    for i in range(n, len(values)):
        prev = a * values[i] + (1 - a) * prev
        out[i] = prev
    return out


def true_range(highs, lows, closes) -> list[float]:
    tr = [highs[0] - lows[0]]
    for i in range(1, len(closes)):
        tr.append(max(highs[i] - lows[i], abs(highs[i] - closes[i - 1]), abs(lows[i] - closes[i - 1])))
    return tr


def atr(highs, lows, closes, n: int = ATR_LEN) -> list[float]:
    """Pine ta.atr = RMA of the true range: SMA seed, then alpha = 1/n."""
    tr = true_range(highs, lows, closes)
    out = [NAN] * len(tr)
    if len(tr) < n:
        return out
    prev = sum(tr[:n]) / n
    out[n - 1] = prev
    for i in range(n, len(tr)):
        prev = (prev * (n - 1) + tr[i]) / n
        out[i] = prev
    return out


def shifted_ema(closes: list[float], n: int) -> list[float]:
    """Pine ta.ema(close[1], n): bar i uses the EMA of the closes up to i-1."""
    return [NAN] + ema(closes[:-1], n) if closes else []


def crossover(a: list[float], b: list[float]) -> list[bool]:
    """Pine ta.crossover(a, b): a > b now and a <= b on the previous bar."""
    out = [False] * len(a)
    for i in range(1, len(a)):
        if all(not math.isnan(x) for x in (a[i], b[i], a[i - 1], b[i - 1])):
            out[i] = a[i] > b[i] and a[i - 1] <= b[i - 1]
    return out


def analyse(highs: list[float], lows: list[float], closes: list[float]) -> dict:
    """Trend core on closed bars. Returns per-bar lists: ribbon direction, long/short signal, ATR, SL and TP1 on signal bars."""
    n = len(closes)
    ribbon = {L: ema(closes, L) for L in RIBBON_LENGTHS}
    ribbon_dir = [None if math.isnan(ribbon[SIG_SLOW][i]) or math.isnan(ribbon[SIG_FAST][i])
                  else ribbon[SIG_SLOW][i] < ribbon[SIG_FAST][i] for i in range(n)]   # Pine: ribbonDir = ema8 < ema2
    fast_c = shifted_ema(closes, SIG_FAST)
    slow_c = shifted_ema(closes, SIG_SLOW)
    long_sig = crossover(fast_c, slow_c)
    short_sig = crossover(slow_c, fast_c)
    a = atr(highs, lows, closes, ATR_LEN)
    sl = [NAN] * n
    tp1 = [NAN] * n
    for i in range(n):
        if long_sig[i] or short_sig[i]:
            d = 1 if long_sig[i] else -1
            dist = a[i] * SL_MULT
            if not math.isnan(dist):
                sl[i] = closes[i] - d * dist
                tp1[i] = closes[i] + d * dist * TP_FACTOR
    return {"ribbon_dir": ribbon_dir, "long": long_sig, "short": short_sig, "atr": a, "sl": sl, "tp1": tp1,
            "ribbon": {L: ribbon[L] for L in RIBBON_LENGTHS}}
