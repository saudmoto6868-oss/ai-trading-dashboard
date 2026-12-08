# X77 nominated scenario - pre-registration (2026-12-08)

rule to test, not evidence; no win rate claimed until the signal ledger has n >= 30 (works = n >= 100)

Written before the code that records it. Owner 2026-12-07: "no nominated scenario"; X77 now nominates one plan (`x77Pick`,
`modules/ws/24g_x77_forecast.js`, PR 364). Question: is the nominated plan better than the plans it is chosen from?

## What is recorded
- Ledger src `x77pick`, sub = the nominated plan's id (`cp_*`, `pic_*`, `harm`, `ew`, `gann`, `scan:<tf>`, `st:<src>`).
- When: on a closed candle, the moment a plan becomes the nominated one (first pick, or the pick changed side or entry by more
  than 0.2 %). A pick that is only held is not recorded again; a page reload gives the same entry + stop, which the ledger
  already treats as the same signal.
- Entry, stop, first target = the plan's own values, unchanged. Forward only, replayed by the ledger on later candles like every
  other source. Nothing is back-filled.

## The rule being tested (fixed here, as coded in `x77Pick`)
- Score of a plan = number of merged methods, x 2 if triggered; two-sided (alt) patterns score 0.
- A side is nominated only if its total score leads by >= 2, or nothing points the other way. The plan = highest score on that side
  (ties: side name, lower entry, id).
- The held pick stays while it is still a live plan; it changes when it is gone (done / failed) or the other side leads by >= 3.

## How it will be judged (decided now)
- Compare `x77pick` with src `x77` (every triggered chart / picture pattern, nominated or not) on the same symbols and timeframes:
  win rate and average R from the ledger, each with its n.
- Under n = 30 for `x77pick`: no statement. From n = 30: a first read, called "not evidence yet". From n = 100: a verdict.
- "Better" = average R higher than src `x77` AND above 0 after the ledger's cost model. Anything else = "no edge shown";
  then the thresholds (2 / 3) may be changed only with a new dated pre-registration, and the count starts again.
- Known limits: `x77pick` includes forming (limit) plans, src `x77` only triggered ones, so fill rate is reported next to both;
  picks are made only on charts that are open in a browser (no server mirror of `x77Pick`); pivot-based plans can repaint.
