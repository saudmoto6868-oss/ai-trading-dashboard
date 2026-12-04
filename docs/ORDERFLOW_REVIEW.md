# Own order-flow review (2026-12-04)

Scope: `modules/own_orderflow.py` on main (merged via MR 91). Docs only in this branch.

## Review findings

- `order_blocks.mitigated` looks at bars after the impulse. It is valid for historical labelling only. Do not use it as a live signal.
- `nearest_target` does not build levels. Its output is only as good as the levels the caller passes (POC, HVN, order-block edges).
- `volume_profile` and `absorption_events` need executed prints. Daily candles cannot test them.
- Test suite on main (12 cases) has not been run. CI quota is exhausted on GitLab.

## BTC daily check (Equibles, 5 Oct to 3 Dec 2026, 60 candles)

- Bearish block 2026-10-28: zone 80281.8 to 81709.1, strength 70.8, mitigated.
- Bearish block 2026-12-01: zone 59200.1 to 61457.4, strength 88.1, not mitigated.
- Last close 2026-12-03: 52760.7.

Two signals is far below 30. This is a smoke test, not evidence of edge.

## Not done

- Gold (GC or HL:xyz:GOLD) lab run.
- Absorption and volume profile on live trades.
- Dashboard wiring.
