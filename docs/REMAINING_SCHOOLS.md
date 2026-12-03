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
| 1 | Elliott and Gann school trades drawn on the chart (same rules as `modules/school_calls.py`), like the harmonic box | `modules/ws/21*.js` | no |
| 2 | Chart patterns drawn on the Workspace chart: H&S / inverse, wedges, triangles, channels, multiple tops / bottoms exist in Python (`modules/patterns.py`) but are not drawn | `modules/ws/` | no |
| 3 | Chart patterns missing everywhere: flag / pennant, cup and handle, rounding bottom, double top / bottom as a drawn shape | `patterns.py` + JS | no |
| 4 | A daily "chart patterns" school call (own row in the review) | `school_calls.py` | no |
| 5 | One Elliott impulse rule set: today chart (`ewCount`), `signals.elliott_bull`, `spot_ind._elliott_core` differ a little | 3 files | no |
| 6 | Elliott degree names (Minor / Intermediate / Primary) on the nested count | `21_drawing_tools.js` | no |
| 7 | Lab run on Shark, Three Drives, new Elliott shapes, school calls (n >= 100 each) | `strategy_lab` | **yes (cost)** |
| 8 | Gann Square of 12 and circles | — | left out: no measurable rule |

Not done on purpose: claiming any school "works" before the review shows n >= 100 and a lower bound above break-even.
