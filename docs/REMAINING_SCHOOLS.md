# What is left: Elliott, Gann, Harmonic, chart patterns (checkpoint 2026-12-03)

Read this file instead of the old chat. Update a row when it is done. Main is at PR #308.

## Done (on main)
- Elliott: impulse, zigzag / flats, diagonals (leading / ending), triangles, W-X-Y, W-X-Y-X-Z, alternation, golden zone, wave inside wave, frame box (F), expected zone (X), Python = JS parity test.
- Harmonic: Gartley, Bat, Butterfly, Crab, Cypher (C 1.272-1.414), Deep Crab, Alt Bat, Shark, Three Drives; PRZ + trade box on the chart.
- Gann: angles 1x1 / 1x2 / 2x1, Square of 9, Square of 144, offset angle (our definition), cycle boxes.
- Daily calls: baseline + one call per school (Elliott golden zone, Harmonic at D, Gann 1x1 cross), 10 bars, 1.5 R, each scored alone.

## Left (in this order)
| # | item | where | needs owner? |
|---|---|---|---|
| 1 | DONE 2026-12-04: Elliott and Gann school trades drawn on the chart (`paintSchoolTrade`, parity test `test_school_calls_js_parity`) | | |
| 2 | DONE 2026-12-04: chart patterns drawn on the chart (`cpFind` + `paintChartPat`, menu "Chart patterns", parity test `test_chart_patterns_js_parity`) | | |
| 3 | DONE 2026-12-04: double top / bottom, bull / bear flag, pennant, cup and handle, rounding bottom (`patterns._double / _flag / _cup` + JS, parity on 306 cases) | | |
| 4 | DONE 2026-12-04: daily "patterns" school call (`school_calls.pattern_call`) | | |
| 5 | DONE 2026-12-04: spot desk uses `elliott_shapes.impulse_shape` (same rules as the chart). `signals.elliott_bull` (wave-3 start signal) and the lab's `impulse_rules` score stay as they are on purpose (lab keys stay comparable) | | |
| 6 | DONE 2026-12-04: degree by timeframe on the wave caption (`ewDegree`: 1D Intermediate, 4H Minor, 1H Minute...), waves inside = one degree lower | | |
| 7 | Lab run on Shark, Three Drives, new Elliott shapes, school calls, chart patterns. DONE 2026-12-05 (run 47559188673, `STRATEGY_LAB.md`): **no new key passed the edge test** (n >= 100, t > 3 vs random, in + out of sample positive). Best positives, not edge: cp_bump_top n=161 +0.17R net, cp_diamond_bottom n=42 +0.15, ews_leading_diagonal n=63 +0.11. School calls negative (candles -0.14, elliott -0.15, gann -0.26 net). Shark / Three Drives n < 30 = not evidence | `strategy_lab` | done |
| 8 | Gann Square of 12 and circles | — | left out: no measurable rule |

Not done on purpose: claiming any school "works" before the review shows n >= 100 and a lower bound above break-even.

## Round 3 (owner 2026-12-04: "all schools, nothing left")
| # | item | status |
|---|---|---|
| 9 | Candlestick patterns: 24 kinds (`modules/candles.py` + chart `cdlScan`, menu "Candlestick patterns"), daily "candles" school call | DONE 2026-12-04 |
| 10 | Harmonic AB=CD and 5-0 (Python + chart); Elliott extended wave and truncated 5th notes (`impulse_notes` = `EWShape.notes`) | DONE 2026-12-04 |
| 11 | Fibonacci drawing tools: extension (3 points), time zones, fan, channel; regression channel; Gann fan; Gann Square of 12 as reference levels (toolbar, `paintFibTool`) | DONE 2026-12-04 |

## Round 4 (owner 2026-12-04: "finish everything")
| # | item | status |
|---|---|---|
| 12 | 16 more candlesticks (three inside / outside, abandoned baby, kicker, belt hold, tasuki, rising / falling three, on / in neck) = 40 kinds; Python = JS parity + hand-built cases | DONE 2026-12-04 |
| 13 | Chart patterns: broadening (megaphone), diamond top / bottom, island reversal top / bottom (patterns.py + cpFind, parity); diamond / island join the daily "patterns" call. Rectangle = `cp_channel_h`, triple top / bottom = `cp_multi_*` (already there) | DONE 2026-12-04 |
| 14 | Fibonacci options: own levels per drawing (fib, ext, channel, fan, time, arcs, speed), label price / percent, extend left; new tools Fib arcs, Fib spiral, Fib speed resistance fan, Gann box; pitchfork types Andrews / Schiff / modified Schiff; Auto Fib + confluence zones (menu) | DONE 2026-12-04 |
| 15 | Elliott: invalidation line + alternate reading (A-B-C) on the expected zone, wave targets (w3 1.618 / 2.618, w5 = w1 / 0.618), Elliott Wave Oscillator pane (EWO 5/35) | DONE 2026-12-04 |
| 16 | Left out on purpose: bump-and-run, Gann hexagon / circles (no measurable rule). Lab run on all new patterns = item 7 (needs owner, costs money) | — |
| 17 | Elliott scenarios table (key E, menu, × closes it): now / primary / alternate / complex with prices and the invalidation; when price is already past the invalidation the alternate becomes primary. Every shape in the history drawn (key H, menu): impulse, diagonals, zigzag, flats, triangles, W-X-Y, W-X-Y-X-Z. × on the frames table too (key F reopens) | DONE 2026-12-04 |
| 18 | Menu: the new items were at the bottom in "Other" and off, so the owner saw nothing. Moved to "Structure & patterns" next to Elliott / Harmonic; chart patterns + candles ON by default | DONE 2026-12-04 |
| 19 | Gap check: Elliott channelling (wave 4 line parallel to 1-3 through 2, wave 5 line parallel to 2-4 through 3), Keltner channel, Supertrend (menu "Trend & levels") | DONE 2026-12-04 |

## Round 5 (owner 2026-12-04: "finish what is missing, review, merge")
| # | item | status |
|---|---|---|
| 20 | Ichimoku cloud (Tenkan 9 / Kijun 26 / Senkou B 52, cloud 26 ahead incl. the future bars, Chikou 26 back), menu "Trend & levels" (ICH), editable periods; mock test checks Tenkan / Kijun / cloud values. Review: full test suite + Elliott / tools mock pass; the mock now fails if a drawing tool fails | DONE 2026-12-04 |
| 21 | Nothing left to build. Lab run (row 7) DONE 2026-12-05: no new key passed the edge test. Pre-registered for a re-test on candles after 2026-12-05 (same fixed rule, no tuning): H1 `cp_bump_top` net > 0, H2 `cp_diamond_bottom` net > 0, H3 `ews_leading_diagonal` net > 0; each needs n >= 30 and t > 2 to count. Gann hexagon / circles left out (no measurable rule) | — | done |
| 22 | The brain knows every school (owner: "the thinking brain must know every detail and bring out any strategy / trade"): daily school calls (Elliott, Harmonic, Gann, chart patterns, candles) add +1 per agreeing school and -1 per opposing one in the Top 7 (`daily_top.score_plan(calls=)`); every school trade of the day goes to Telegram as its own list (`format_schools`) and is logged + graded per school in the brain. The chart guide (Mr X) gets a `schools` context (Elliott scenarios, school trades, harmonic, chart patterns, last-bar candles, Ichimoku / Supertrend / Keltner) with its own size budget, and its prompt tells it to say the trades with numbers and that they are untested. Tests: `test_brain_schools.py`, mock browser check of the guide context | DONE 2026-12-04 |
| 23 | Owner review on #329 (forming daily candle): fixed on main by `_closed_daily_frame` + test; the chart guide's `schools` context now also uses closed candles only (forming bar left out), mock check changes the forming bar and expects the same answer | DONE 2026-12-04 |
| 24 | Pattern alert (owner: "show any pattern at once, a blinking light in the corner, click = the indicator list"): `modules/ws/21h_pat_alert.js`. On every symbol / timeframe, on closed candles only, it scans Elliott (newest shape + golden-zone trade), Gann 1x1 trade, Harmonic (newest 2), chart patterns (last 10 bars) and candlestick patterns (last closed bar) even when those indicators are off; a 🔔 light bottom-right blinks on a new set of hits; click = list with Show (turns the indicator on + flashes its row) and Show all. Menu "Structure & patterns" → Pattern alert (ALERT), on by default. Scan runs once per new closed candle. Mock test: forming bar does not change hits, light / blink / list / show all / off | DONE 2026-12-04 |
| 25 | Bump-and-run reversal top / bottom (`cp_bump_top` / `cp_bump_bottom`): our own measurable rule (30-bar lead-in line under the lows, bump >= 2x lead-in height and >= 3 ATR, climbing >= 1.5x the lead-in slope, close back under the line <= 10 bars ago). `patterns._bump` = JS `cpBump` (parity test incl. 2 synthetic shapes); shows on the chart, in the pattern alert, guide and brain school calls. Not backtested | DONE 2026-12-05 |

## Round X77 (owner 2026-12-06: "the indicator must draw and forecast, everything in the project, find the matching ones")
Full map: `docs/X77_COVERAGE.md`.
| # | item | status |
|---|---|---|
| X1 | X77 draws every pattern with entry / stop / target and a dashed forecast path (`24g_x77_forecast.js`), on by default | DONE 2026-12-06 |
| X2 | All plan sources: chart patterns, harmonics, Elliott / Gann calls, every scanner setup on the symbol, every strategy that writes to the ledger; matching plans merged ("+N"), sides counted | DONE 2026-12-06 |
| X3 | Triggered chart / picture patterns recorded forward in the signal ledger (src `x77`) | DONE 2026-12-06 (no trades yet, so no win rate) |
| X4 | Picture setups: Quasimodo, break and retest, Wyckoff spring / upthrust, base and break (`pic_patterns.py` + `21i_pic_patterns.js`, parity 618 cases) | DONE 2026-12-06 (rules untested on market data; Quasimodo fires on 1 of 3 random walks, needs a filter before judging it) |
| X5 | Picture gaps built: entry models 1-3 (+ inducement, + OTE), fakeout, flag limit, compression (`pic_smc.py` + `21k`, parity 828 cases); 5-8-13 shift, EMA 9/21 + RSI + MACD, Kell wedge pop / EMA crossback / exhaustion (`pic_ma.py` + `21j`, parity 620 cases) | DONE 2026-12-06 (synthetic candles only). Left out: volume-profile shape classifier, can-can, fakeout V2-V4 (no measurable rule) |
| X6 | Ledger review of src `x77` per pattern once n >= 30 (works = n >= 100); lab run = item 7 (owner approval, costs money) | waiting on data / owner |
| X7 | Nominated scenario: sticky pick (PR 364) + ledger src `x77pick` (`docs/X77_PREREG_2026-12-08_PICK.md`); review against src `x77` at n >= 30 | DONE (code); review waiting on data |
