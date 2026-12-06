# X77: what it draws, from where, and what is missing (2026-12-06)

Owner 2026-12-06: "the indicator must draw, not talk; everything in the project (pictures, strategies, Academy, brain, every school,
indicators, moving averages), and find the similar / matching / related ones."

X77 (Indicators menu, on by default) = one layer that collects every **plan** (entry, stop, target) the project can produce on the chart's
closed candles, draws the pattern lines, the entry / stop / target zone and a dashed path into the future bars.
Code: `modules/ws/24g_x77_forecast.js` (`x77Plans`, `x77Calc`, `paintX77`), test `tests/test_x77_forecast.py`.

**The path is a rule target (textbook measured move), not a probability.** No win rate is shown or claimed. A win rate comes only from the
signal ledger: chart / picture patterns that trigger are recorded forward under src `x77` (sub = pattern id). Under n = 30 it is not
evidence; the project's bar for "works" is n >= 100. The sheets that promise "90 % win rate", "983 % in a year", "30 % a day" are marketing:
their rules can be coded and measured, their numbers are never shown.

## Sources X77 draws now
| source | what | how it reaches X77 |
|---|---|---|
| Chart patterns (`cpFind`, 29 ids) | triangles, wedges, flags, pennants, head and shoulders, double / multiple tops and bottoms, cup and handle, rounding bottom, diamond, island, broadening, bump-and-run | measured move: two lines = break one line, stop at the other, target = widest part; one level (neckline) = target = pattern height, stop = half of it. Channels and single trendlines are lines only (no target rule) |
| Harmonics (`harmFind`) | Gartley, Bat, Butterfly, Crab, Cypher, Shark, Three Drives, AB=CD, 5-0 ... | the pattern's own plan at D |
| Elliott / Gann (`schoolCall`) | golden-zone trade, 1x1 cross trade | the daily-call rule, target 1.5 R |
| Server scanner (`CFG.ready`, 43 detector keys) | SMC / ICT (12), candles (5), Elliott (4), structure (4), S/R (3), moving averages (3), AMD (3), volume profile (2), oscillators (2), classic (2), Fibonacci, SMT, Wyckoff | every live setup on this symbol, every scanned timeframe (1h, 1d, 1w), named by its X77 schools |
| Chart strategies that write to the ledger | Kill Zone Sniper, 2.6, Gann zones, BPR, order-flow plans, trade classes ... | any strategy calling `ledgerAdd` is drawn automatically (kept 30 bars) - only while its own indicator is on |
| Picture setups (`picFind`, `21i_pic_patterns.js`) | Quasimodo, break and retest, Wyckoff spring / upthrust, base and break (EMA 10 / 20) | see `docs/X77_PREREG_2026-12-06.md` |

**Matching / related:** plans on the same side with entry within 0.2 % and target within 0.4 % are one idea seen by several methods:
drawn once, label "+N". The corner tag "X77 ▲n ▼m" counts how many methods point each way. A plan far off the chart's scale
(stop > 8 ATR, target > 20 ATR) is not drawn.

## The 65 library pictures (batch 2026-11-20)
| group | pictures | status |
|---|---|---|
| Classic chart patterns (flags, pennants, triangles, wedges, H&S, double / triple, cup, rounding, diamond, rectangle) | ~22 sheets | drawn (cpFind) |
| Candlestick sheets (40 kinds) | ~8 sheets | detected and marked by "Candlestick patterns"; no target rule, so no X77 path (they count as confirmation only) |
| Harmonic sheet | 1 | drawn |
| Smart money (order block, FVG, CHoCH, BOS, liquidity pool, stop hunt, false breakout, kill zones) | 1 | via the scanner setups + own indicators |
| Wyckoff accumulation / distribution, accumulation-manipulation-distribution | 2 | spring / upthrust new (picFind); AMD via the scanner |
| Institutional price action (Quasimodo, fakeouts, flag limit, compression, 3 drives, can-can) | 3 | Quasimodo new (picFind); Three Drives drawn (harmonic); **gap:** flag limit, compression, can-can, fakeout V1-V4 |
| Entry models (HTF POI + shift + FVG, + inducement, + OTE, box setup) | 1 | **gap:** inducement (IDM) and the 4 named models as one detector |
| Entry types (limit at zone / candle confirmation / pullback structure), reversal types, break and retest | 4 | break and retest new (picFind); **gap:** "new high fail + breakout" |
| Volume profile shapes (P / b / D) and anatomy | 2 | profile drawn by the VP indicators; **gap:** shape classifier with a target rule |
| Moving average sheets (5-8-13, 8-15, 50-200 cross), EMA 9 / 21 + RSI + MACD scalping | 3 | MA keys in the scanner; **gap:** the exact 5-8-13 and EMA 9/21 + RSI 50 + MACD rule as its own detector |
| Oliver Kell (base and break, wedge pop, EMA crossback, exhaustion extension) | 1 | base and break new (picFind); **gap:** wedge pop, EMA crossback, exhaustion extension |
| 2.6 method (8 screenshots) | 8 | drawn by the 2.6 indicator, reaches X77 through the ledger hook |
| App / dashboard screenshots, trader posters, compound table | ~11 | not strategies |

## Not covered yet
- Academy lessons and the brain's notes are text: X77 draws what has a measurable rule. The rules they describe are the scanner keys above.
- Strategies whose indicator is off do not reach X77 through the ledger hook (X77 does not force-run them).
- The gaps in the table above: each needs a written rule first (prereg), then Python + JS + parity test.
- Evidence: the lab run on the new patterns (REMAINING_SCHOOLS item 7) costs money and needs the owner's approval.
