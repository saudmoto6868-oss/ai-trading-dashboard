# Institutional Intelligence — Implementation Roadmap

## Current increment: Page 24 + source-aware catalog

- Add a dedicated top-level XPiX page after TIA.
- Register analytical schools, requested widgets, existing adapters, provider options, OSS projects, model candidates, skills/MCP options and specialist roles.
- Do not fetch providers from the catalog page.
- Do not duplicate the existing TIA Director or Options & macro page.
- Keep existing Workspace bundle and analytics engines unchanged.

## Milestone 0 — Baseline and audit
- [x] Confirm project and base commit.
- [x] Inventory TIA, Options, GEX, Order Flow, Workspace and macro modules.
- [x] Identify current provider status and known limitations.
- [ ] Run full local / CI baseline tests; GitLab CI quota/config may constrain execution.
- [ ] Review open MRs before touching shared modules.

## Milestone 1 — Extension shell and contracts
- [x] Reserve page index 24 and add a separate page module.
- [x] Add read-only catalog and registry integrity tests.
- [ ] Add canonical evidence and provider health contracts, reusing TIA evidence contracts where compatible.
- [ ] Add widget descriptor schema and registry versioning.
- [ ] Add AppTest for page 24 and verify pages 0, 11, 12, 16 and 17 are unchanged.

## Milestone 2 — Data foundation
- [ ] Map existing OKX, Hyperliquid, Deribit, Cboe, FRED and CMC adapters.
- [ ] Define Trade, Quote, L2 Snapshot/Delta, Option Contract and Macro Observation schemas.
- [ ] Add event time vs receive time, stale/delay flags, units and source license metadata.
- [ ] Add recorder / Parquet-DuckDB history and deterministic replay.
- [ ] Add provider health, reconnect, backoff and sequence-gap tests.

## Milestone 3 — Core microstructure widgets
- [ ] Trade-level Footprint and Bid × Ask.
- [ ] Delta / CVD and divergence.
- [ ] Trade Volume Profile / POC / VAH / VAL.
- [ ] TPO / Market Profile.
- [ ] DOM / liquidity heatmap / pull-stack.
- [ ] Time & Sales and absorption evidence.
- [ ] Cross-venue aggregation with explicit venue coverage.

## Milestone 4 — Options Intelligence
- [ ] Keep Deribit BTC/ETH adapter and extend coverage only when public API supports it.
- [ ] Validate Cboe endpoint and terms; replace with a documented provider if unsupported.
- [ ] Compare Alpaca, Tradier, Cboe and commercial OPRA vendors by entitlement, delay, history, cost and display rights.
- [ ] Add GEX/DEX/Vanna/Charm/IV surface with assumptions and snapshot history.
- [ ] Validate Unusual Whales live schema and plan before enabling it.

## Milestone 5 — Other schools and quant
- [ ] ICT/SMC, Elliott, Gann, Harmonic and VWAP as separate engine outputs.
- [ ] Macro / Intermarket and COT/positioning where lawful data is available.
- [ ] Quant research, walk-forward, cost model and calibration.
- [ ] Replay and no-lookahead regression suite.

## Milestone 6 — Agents and Confluence
- [ ] Specialist agents with read-only tools and narrow schemas.
- [ ] Evidence freshness, source quality and conflict analysis.
- [ ] Avoid correlated evidence double counting.
- [ ] Calibrate any probability/score against held-out outcomes; until then call it an evidence score.

## Milestone 7 — Widget Factory
- [ ] Versioned widget registry.
- [ ] User-configurable inputs, layout and refresh.
- [ ] Embed widgets in Workspace / Spot / Futures through a stable read-only API.
- [ ] Save layouts, export and alerts.
- [ ] Isolation, performance and compatibility gates.

## Release gates

No production or cross-page embedding until tests, AppTest, browser/mobile review, provider terms and data provenance checks pass. No automatic orders are in scope.
