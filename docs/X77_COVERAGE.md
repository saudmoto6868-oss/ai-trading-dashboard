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
| Picture setups, price action (`picFind`, `21i`) | Quasimodo, break and retest, Wyckoff spring / upthrust, base and break (EMA 10 / 20) | `docs/X77_PREREG_2026-12-06.md` |
| Picture setups, moving averages / Kell (`picMaFind`, `21j`) | 5-8-13 trend shift, EMA 9 / 21 + RSI + MACD, wedge pop, EMA crossback, exhaustion fade | `docs/X77_PREREG_2026-12-06_MA.md` |
| Picture setups, entry models (`picSmcFind`, `21k`) | Model 1 (sweep + shift + FVG), Model 2 (+ inducement), Model 3 (+ OTE), fakeout, flag limit, compression | `docs/X77_PREREG_2026-12-06_SMC.md` |

**Matching / related:** plans on the same side with entry within 0.2 % and target within 0.4 % are one idea seen by several methods:
drawn once, label "+N". The corner tag "X77 ▲n ▼m" counts how many methods point each way. A plan far off the chart's scale
(stop > 8 ATR, target > 20 ATR) is not drawn.

**Nominated scenario (2026-12-07):** one plan gets the box and names its side and methods (`x77Pick`). It is chosen on a closed candle only
and stays until it is done / failed or the other side leads by 3 (score: methods x 2 if triggered). No clear lead (2, or nothing against) =
no box, tag "no clear side". This is agreement between methods, not a probability or a win rate.
Each newly nominated plan is recorded forward in the ledger under src `x77pick` (`docs/X77_PREREG_2026-12-08_PICK.md`): compared with src `x77` at n >= 30.

## The 65 library pictures (batch 2026-11-20)
| group | pictures | status |
|---|---|---|
| Classic chart patterns (flags, pennants, triangles, wedges, H&S, double / triple, cup, rounding, diamond, rectangle) | ~22 sheets | drawn (cpFind) |
| Candlestick sheets (40 kinds) | ~8 sheets | detected and marked by "Candlestick patterns"; no target rule, so no X77 path (they count as confirmation only) |
| Harmonic sheet | 1 | drawn |
| Smart money (order block, FVG, CHoCH, BOS, liquidity pool, stop hunt, false breakout, kill zones) | 1 | via the scanner setups + own indicators |
| Wyckoff accumulation / distribution, accumulation-manipulation-distribution | 2 | spring / upthrust new (picFind); AMD via the scanner |
| Institutional price action (Quasimodo, fakeouts, flag limit, compression, 3 drives, can-can) | 3 | Quasimodo, fakeout, flag limit, compression drawn (picFind / picSmcFind); Three Drives drawn (harmonic); left out: can-can, fakeout V2-V4 (no separate measurable rule on the sheet) |
| Entry models (HTF POI + shift + FVG, + inducement, + OTE, box setup) | 1 | Models 1-3 drawn (picSmcFind), single timeframe: the point of interest is the swept swing; Model 4 (box) = the spring |
| Entry types (limit at zone / candle confirmation / pullback structure), reversal types, break and retest | 4 | break and retest drawn (picFind); "new high fail" = the fakeout |
| Volume profile shapes (P / b / D) and anatomy | 2 | profile drawn by the VP indicators; **gap:** shape classifier with a target rule |
| Moving average sheets (5-8-13, 8-15, 50-200 cross), EMA 9 / 21 + RSI + MACD scalping | 3 | drawn (picMaFind): 5-8-13 shift and EMA 9 / 21 + RSI + MACD; 50-200 cross via the scanner's MA keys |
| Oliver Kell (base and break, wedge pop, EMA crossback, exhaustion extension) | 1 | all 4 drawn (picFind / picMaFind); volume is not used (no number on the sheet) |
| 2.6 method (8 screenshots) | 8 | drawn by the 2.6 indicator, reaches X77 through the ledger hook |
| App / dashboard screenshots, trader posters, compound table | ~11 | not strategies |

## Not covered yet
- Academy lessons and the brain's notes are text: X77 draws what has a measurable rule. The rules they describe are the scanner keys above.
- Strategies whose indicator is off do not reach X77 through the ledger hook (X77 does not force-run them).
- Still a gap: volume-profile shape classifier (P / b / D): the sheet gives no measurable target rule. Can-can and fakeout V2-V4 likewise.
- Frequent on random data, so judge them only from the ledger: 5-8-13 shift (1 in 3 random walks per side), Quasimodo (1 in 3). Model 2 is rare (15 hits in 5,000 walks).
- Pivot-based setups can change until the pivot is confirmed (same as Quasimodo).
- Evidence: the lab run on the new patterns (REMAINING_SCHOOLS item 7) costs money and needs the owner's approval.
