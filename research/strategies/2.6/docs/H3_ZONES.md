# H3 - 2.6 zone classifier (research spec)

Status: research only. No edge is claimed. Merged to main via MR !93; band follow-up on this branch.

## Definition
For each confirmed impulse leg with range R:
- inside zone = end -/+ R / 2.6 (about 38.5 % retracement)
- outside zone = end +/- R / 2.6 (about 138.5 % extension, between the common 127.2 % and 161.8 % levels)

The same division gives both zones; which one is relevant depends on state and HTF trend.

## Roles
| State | HTF agrees with leg | Role | Trade side |
|---|---|---|---|
| pullback | yes | entry_inside | with the leg |
| pullback | no | reversal_watch | with HTF |
| broken | yes | target_outside | with the leg (target only) |
| broken | no | reversal_candidate | with HTF |

## Parameters (all are assumptions to test)
- Pivots: fractal left=3, right=3; confirmation at idx + right.
- Noise filter: R >= 1.5 x ATR(14) at confirmation.
- HTF trend: SMA50 vs SMA200 on closed bars; FLAT blocks agreement.
- Invalidation: any later close beyond the leg start.
- Zone band: +/- 0.1 x ATR around each level (field `band`).

## Unknown (creator rules)
The creator's exact rules are UNKNOWN. The video transcript is partly unclear on anchor direction and reversal definition. Do not treat the video as a specification.

## Validation (not done)
- Compare inside vs outside vs random and conventional swing-retracement controls.
- Chronological train/validation/untouched holdout.
- Report touch rate, MFE/MAE, and forward returns per role, separately.
- Pass criterion from the 2.6 plan applies: n >= 100 and net t-stat > 3 after costs. This is a gate, not proof.

## Known limits
- Touch-based limit fills are simulation assumptions, not execution proof.
- No SL/TP model is verified. Targets are candidate levels only.
- HTF data must be closed-bar aligned, or results leak future information.
