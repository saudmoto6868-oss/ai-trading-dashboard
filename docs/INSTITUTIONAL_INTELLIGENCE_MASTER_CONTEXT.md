# Institutional Intelligence — Master Context, Research Library & Sustainable Development Plan

> **Purpose:** This is the canonical handoff for the Institutional Intelligence project. It consolidates the project decisions, available conversation context, current repository facts, analytical schools, strategies, candidate tools, providers, research leads, integration contracts, risks, and sustainable-development plan so that Claude, Gemini, ChatGPT, and future agents can work from one shared reference.
>
> **Accuracy note:** This is a structured consolidation of the context available to the authoring agent, not a verbatim export of every historical chat, attachment, screenshot, or external source. Items marked **implemented** are supported by the current branch snapshot. Items marked **existing dashboard asset** or **candidate/research lead** are not represented as integrated or validated in this standalone project. Re-verify fast-changing URLs, licenses, pricing, API limits, and provider availability before implementation.

## 0. Executive summary

Institutional Intelligence (II) is a standalone, modular market-intelligence and quantitative-research lab. It is intended to become an independent codebase and a specialist intelligence tab inside XPiX/XBX, while remaining loosely coupled to the broader AI Desk / TIA agent environment.

Its job is to ingest and interpret market evidence, run reproducible analytical engines, compare independent signals, explain assumptions and uncertainty, and publish reusable widgets and APIs. It is **not** an execution terminal and must not place orders.

Core principles:

- Independent project directory and release lifecycle.
- Reuse existing XPiX/XBX capabilities through adapters and stable contracts; never copy modules just to make II work.
- Lazy loading: importing the application must not start data collection or expensive work.
- Time-correct research: explicit `as_of`, no lookahead, replayable inputs, and deterministic results.
- Every output carries evidence: source, timestamps/cutoff, delay, quality, license, assumptions, and engine version.
- Provider-neutral ingestion with clear live/delayed/cached/mock/unknown status.
- Sustainable engineering: small modules, tests, documentation, dependency/license review, observability, and incremental releases.
- Human approval for merges, deployments, paid services, credentials, and any expansion of permissions.

## 1. Project identity and verified repository state

| Item | Current value |
|---|---|
| Project | Institutional Intelligence |
| Local directory (reported by owner) | `/Users/M7/Documents/institutional-intelligence` |
| GitLab project | `6868-group/ai-trading-dashboard` |
| Project ID previously recorded | `88622818` |
| Branch | `feat/institutional-intelligence-clean` |
| Verified branch HEAD | `03697c295fab38fb2c9af76c559ed424ff408722` |
| Short SHA | `03697c29` |
| Commit title | `feat: standalone Institutional Intelligence skeleton (rules, evidence contract, lazy registry, jobs, cvd engine, dashboard adapter)` |
| Commit date | 2026-12-05 |
| Tests reported by owner | `python3 -m unittest discover -s tests` — 9 passed locally |
| MR | Not opened at the time of this document |
| CI | Not verified after this branch push |
| Older branch | `feat/institutional-intelligence-standalone` — separate, older branch; do not confuse it with this clean branch |

Links:
- Branch: https://gitlab.com/6868-group/ai-trading-dashboard/-/tree/feat/institutional-intelligence-clean
- Commit: https://gitlab.com/6868-group/ai-trading-dashboard/-/commit/03697c295fab38fb2c9af76c559ed424ff408722
- Create MR: https://gitlab.com/6868-group/ai-trading-dashboard/-/merge_requests/new?merge_request%5Bsource_branch%5D=feat%2Finstitutional-intelligence-clean

**Important repository distinction:** the working project is in its own local folder and the clean branch was pushed to GitLab, but it currently lives as a branch inside the existing `ai-trading-dashboard` GitLab repository. A separate GitLab project/repository has not been confirmed. Do not call it a separate remote repository until one is actually created and verified.

## 2. Current implementation — verified from branch files

Current tree:

```text
.
├── adapters/
│   ├── __init__.py
│   └── dashboard.py
├── core/
│   ├── __init__.py
│   ├── evidence.py
│   ├── guard.py
│   ├── jobs.py
│   └── registry.py
├── engines/
│   ├── __init__.py
│   └── cvd.py
├── tests/
│   └── test_core.py
├── .gitignore
├── CLAUDE.md
├── README.md
└── RULES.md
```

### 2.1 Rules currently present in RULES.md

1. One project = one directory; all project files stay here; do not copy files from other projects.
2. Reuse through adapters, not copied modules. Existing dashboard code is read via `II_DASHBOARD_PATH` and is not modified.
3. Lazy loading; nothing starts at import time; load engines only when requested.
4. Background jobs have interval ≥ 60 seconds, single-flight behavior, and a `stop()` method.
5. No lookahead; engines only receive rows with `ts <= as_of`.
6. Every result has an Evidence record containing source, delay class, quality, license, and engine version.
7. No trading, order placement, or hard-coded keys; secrets only through environment variables.
8. Each source file ≤ 300 lines; one responsibility per module.
9. Tests before merge: `python3 -m unittest discover -s tests`.
10. Standard library only; a new dependency requires owner approval and written license review.

### 2.2 Core contracts

- `core/evidence.py`: immutable `Evidence` dataclass. Delay classes: `live`, `delayed`, `cached`, `mock`, `unknown`. Quality values: `ok`, `stale`, `gap`, `partial`, `unknown`. Includes engine, engine version, value, `as_of` in milliseconds, source, delay class, quality, license, assumptions.
- `core/guard.py`: `no_lookahead(rows, as_of)`; requires an `as_of` cutoff and filters future rows.
- `core/registry.py`: lazy engine registry using `module:attribute`; CVD is currently registered.
- `core/jobs.py`: stoppable background job with minimum 60-second interval. Current implementation notes that Python threads cannot be forcibly killed; if jobs may hang, consider a subprocess runner. Add explicit tests for concurrency, stop behavior, exception handling, and restart semantics before relying on it in production.
- `engines/cvd.py`: simple cumulative volume delta over caller-supplied trades. Buy quantity adds, sell quantity subtracts; future trades are filtered by `as_of`. Output includes Evidence. The current engine assumes the supplied side is aggressor-side signed; it does not infer aggressor side from raw exchange data.
- `adapters/dashboard.py`: read-only path-based module loader requiring `II_DASHBOARD_PATH`. It does not copy code. This is a basic adapter foundation, not yet a stable, sandboxed integration API; imports of dashboard modules may have side effects and need careful isolation.

### 2.3 Current tests

The current test file covers nine cases: invalid Evidence delay class, future-row filtering, required cutoff, future CVD trades ignored, empty CVD partial quality, lazy registry load, unknown engine, minimum job interval, and missing dashboard path. Owner reports all nine pass locally. This does **not** establish CI success, production readiness, browser integration, or correctness against live market feeds.

## 3. Product vision and system boundaries

### 3.1 Institutional Intelligence (this project)

Owns:
- Provider registry and normalized market-data contracts.
- Ingestion orchestration, reconnect policy, rate limiting, backfill, recording, and replay.
- Data-quality and freshness assessment.
- Analytical engines and reproducible research.
- Confluence and evidence aggregation.
- Widget registry/factory and APIs.
- Research notebooks or experiment artifacts, once an approved runtime is selected.
- Audit trail for assumptions, licenses, model versions, and data provenance.

### 3.2 XPiX/XBX trading dashboard

Existing product surface and potential data/engine source. It should expose stable adapters/contracts to II rather than be copied into II. Previously discussed modules and areas include:
- OKX and Hyperliquid market feeds / workspace.
- Spot desk and symbol lists.
- Own Order Flow and Order Flow panel/manual flow.
- Options desk and volatility data.
- GEX estimation.
- Options flow integration.
- CVD, footprint, volume profile, TPO, DOM, liquidity and market-structure views.
- FRED, CoinMarketCap, intermarket context and macro data.
- Strategy Lab, journal, risk, and trade review.

These are **reported existing dashboard assets**, not all independently inspected in this clean project branch. Verify paths, interfaces, tests, data rights, and current health before connecting them.

### 3.3 AI Desk / TIA / agent environment

The broader AI Desk and TIA Director remain orchestration and general intelligence layers. II should expose documented tools/APIs to them and may consume approved agents, skills, or MCP services. Avoid embedding an agent framework into the core analytics engine. Keep the data and analytics core runnable without an LLM.

### 3.4 Independence and integration

- Independent directory, package namespace, tests, release tags, changelog, and roadmap.
- Integration through adapters, API contracts, events, or read-only data interfaces.
- No shared mutable global state.
- No hidden dependency on Streamlit or the dashboard runtime inside core engines.
- Dashboard UI may embed II as a tab, but core functionality must remain testable without the dashboard.
- Do not create duplicate copies of an engine; use one canonical implementation and adapter wrappers.

## 4. Analytical schools, methodologies, and strategy families

These are research domains to support as separate, testable engines. They are not claims that every methodology is statistically valid or profitable. Each engine must define inputs, hypotheses, parameters, limitations, and validation protocol.

### 4.1 Market microstructure and order flow
- Order Flow / bid-ask aggressor analysis.
- Cumulative Volume Delta (CVD), delta divergence, delta candles.
- Footprint / volume-at-price and bid-ask imbalance.
- Volume Profile: session, composite, fixed range, value area, POC, HVN/LVN.
- Time Price Opportunity (TPO) / Market Profile.
- DOM / order-book depth, imbalance, queue changes.
- Time & Sales, trade clustering, large-trade detection.
- Absorption, exhaustion, initiative vs responsive activity.
- Liquidity maps, resting liquidity, sweeps, stop runs, liquidation clusters.
- VWAP, anchored VWAP, session VWAP and deviation bands.
- Auction Market Theory and market acceptance/rejection.
- Important caveat: historical footprint requires reliable trade-level data with aggressor-side classification; a snapshot order book is not a substitute for historical executed trades.

### 4.2 Options, volatility, and dealer positioning
- Options chain, open interest, volume, implied volatility, Greeks.
- Delta/Gamma/Vega/Theta exposure.
- Gamma Exposure (GEX), positive/negative gamma regimes.
- Dealer positioning estimates and flip levels.
- Vanna, Charm, Volga and volatility surface/skew/term structure.
- Put/Call ratios, IV rank/percentile, realized vs implied volatility.
- Expected move and expiry/zero-day options context.
- Volatility indices such as VIX and DVOL.
- Caveat: GEX/dealer positioning is model-dependent. Sign conventions, customer/dealer assumptions, open-interest timing, and data coverage must be explicit; never present estimates as observed dealer inventory.

### 4.3 Price action, liquidity, and ICT/SMC concepts
- Market structure: HH/HL/LH/LL, BOS, CHoCH/MSS.
- Support/resistance and supply/demand zones.
- Fair Value Gaps (FVG) and Inverse FVG (IFVG).
- Order blocks, breaker blocks, mitigation blocks.
- Equal highs/lows, liquidity pools, internal/external liquidity.
- Sweep/reclaim, displacement, imbalance, premium/discount.
- Session windows and kill zones.
- These terms need operational definitions and deterministic detection rules. Avoid subjective labels without reproducible criteria.

### 4.4 Classical technical analysis and trend systems
- Trend structure, moving averages, EMA/SMA, VWAP.
- RSI, Stochastic, MACD, ATR, ADX, Bollinger Bands, Keltner Channels.
- Donchian channels, breakouts, pullbacks, volatility compression/expansion.
- Support/resistance, pivots, Fibonacci retracements/extensions.
- Multi-timeframe (MTF) direction and confirmation.
- Signal quality, regime classification, confluence and conflict resolution.

### 4.5 Gann, geometry, and time-price methods
- Square of Nine and price-angle relationships.
- Gann fan/angles and geometric calibration.
- Time cycles, anniversaries, time-price symmetry.
- Pivot-based/manual/HTF anchor selection.
- Price channels and target zones.
- Strict controls: anchor provenance, no future pivot leakage, stable scaling, no drawing-induced chart compression, and historical replay validation. Geometry must not silently change with chart zoom or scale.

### 4.6 Elliott Wave and cycle analysis
- Elliott wave structures and corrective patterns.
- Fibonacci relationships and invalidation levels.
- Cycle analysis and phase hypotheses.
- Treat wave counts and cycle labels as scenario hypotheses, not objective facts. Store alternatives and invalidation conditions.

### 4.7 Macro, intermarket, and positioning
- FRED macro time series, rates, yields, inflation, labor, liquidity and credit.
- USD, rates, gold, equities, commodities, crypto and cross-asset relationships.
- CFTC Commitment of Traders (COT), central-bank and government releases.
- Economic calendar and event risk.
- Correlation, beta, lead-lag hypotheses, regime shifts.
- Respect publication timestamps and revision/vintage data; never use a revised macro value before it was actually available.

### 4.8 Quantitative research and risk
- Statistical hypothesis testing and confidence intervals.
- Walk-forward and out-of-sample validation.
- Purged/embargoed time-series cross-validation where appropriate.
- Backtesting with fees, spread, slippage, funding, borrow and market impact.
- Monte Carlo, bootstrap and sensitivity analysis.
- Drawdown, exposure, tail risk, volatility targeting, risk of ruin.
- Regime detection and change-point analysis.
- Portfolio construction, factor exposure, correlation and concentration.
- Prevent data snooping, survivorship bias, lookahead, leakage, selection bias, and overfitting.

## 5. Candidate engines and widget catalog

The following is a recommended modular catalog, not a claim that all widgets are implemented. Prioritize the first group after the core contracts and ingestion are stable.

| Priority | Engine / widget | Purpose | Minimum evidence |
|---|---|---|---|
| P0 | Data Health & Provenance | Show feed status, delay, gaps, timestamps, license | Provider, received/event time, delay, quality |
| P0 | CVD | Signed trade delta | Trade source, side convention, cutoff |
| P0 | Time & Sales | Recent executed trades | Venue, sequence, timestamp, trade ID |
| P0 | Order Book / Imbalance | Depth and imbalance snapshots | Venue, snapshot time, depth, sequence |
| P0 | VWAP / Anchored VWAP | Benchmark and mean-reversion context | Session/anchor rule, price/volume source |
| P1 | Footprint | Bid/ask volume at price | Trade-level data and aggressor classification |
| P1 | Volume Profile | POC, VAH/VAL, HVN/LVN | Window, bin size, volume source |
| P1 | Market Profile / TPO | Auction distribution | Session calendar and TPO interval |
| P1 | Liquidity / Sweep Detector | Liquidity pools and sweep events | Detection rule, book/trade evidence |
| P1 | Options Chain & Greeks | Options surface and exposures | Contract metadata, IV source, calculation version |
| P1 | GEX / Gamma Flip | Estimated dealer gamma regime | OI, spot, IV, rates, assumptions |
| P1 | IV Surface / Skew | Volatility regime | Expiry/strike coverage and quality |
| P1 | FVG / IFVG | Price imbalance zones | Bar source, timeframe, confirmation rule |
| P1 | Structure / BOS / CHoCH | Market structure events | Pivot confirmation and no-lookahead proof |
| P2 | Gann Geometry | Price/time geometry | Anchor and calibration evidence |
| P2 | Elliott / Cycle Scenarios | Alternative scenario mapping | Rules, confidence, invalidation |
| P2 | Macro / Intermarket | Cross-asset and economic context | Release time, vintage, source |
| P2 | COT Positioning | Positioning context | Report date, publication date, categories |
| P2 | Regime Classifier | Trend/range/volatility regimes | Features, training window, OOS metrics |
| P2 | Confluence Matrix | Explain agreement/disagreement | Component evidence and weights |
| P2 | Strategy Validation | Replay and walk-forward research | Dataset snapshot, costs, split protocol |
| P2 | Risk Monitor | Exposure, drawdown, stress | Portfolio snapshot and risk assumptions |

Every widget should show: what it measures, why it matters, timeframe, input source, freshness, delay class, quality, assumptions, engine version, and a link to inspect the underlying evidence. Do not show a green “live” state without an explicit live provider confirmation.

## 6. Data providers and sources — candidate registry

Provider support must be represented by capability, instrument coverage, venue, data type, latency, history, authentication, terms, price, and license. This list is a research backlog, not a verified live-integration matrix.

### 6.1 Crypto exchange and market data
- OKX — spot, derivatives, trades, order book, candles, funding/open interest where available.
- Hyperliquid — exchange market data and derivatives context.
- Binance, Coinbase, Bybit, Kraken, Gate.io, Bitget — candidate venue adapters; verify jurisdiction, access, API terms, and instrument coverage.
- CCXT — multi-exchange adapter library; inspect supported endpoints and licensing before adoption.
- Exchange-native WebSocket feeds should be preferred where practical for sequence-aware market data.

### 6.2 Options and volatility
- Deribit — crypto options chain, trades, IV and DVOL.
- Cboe — official options/volatility products and delayed/public datasets where available; distinguish delayed JSON endpoints from licensed real-time feeds.
- Unusual Whales — options flow and related analytics; paid key/live entitlement and terms need confirmation.
- Tradier — options and brokerage-related APIs; check account/data entitlements.
- Massive/Polygon, ORATS, ThetaData, Cboe LiveVol — candidate options data vendors; compare coverage, delay, redistribution rights, and price.
- Never assume a public endpoint permits commercial redistribution or persistent storage.

### 6.3 Macro, fundamentals and cross-asset
- FRED — macro and financial time series.
- CFTC — COT and trader-positioning reports.
- ECB, World Bank, IMF, OECD, EIA — official macro/energy/statistical data.
- CME, CQG, Rithmic, dxFeed — professional market-data candidates; commercial licensing and fees likely require direct review.
- Yahoo Finance/yfinance — research convenience only; verify terms and reliability before production use.
- CoinMarketCap, CoinGecko, DefiLlama — crypto market/fundamental/DeFi context; check quotas and redistribution rules.

### 6.4 Provider research checklist
For each provider record:
1. Official docs URL and terms URL.
2. Legal entity and jurisdiction.
3. Instrument/venue coverage.
4. Historical depth and granularity.
5. REST/WebSocket support and sequence semantics.
6. Latency/delay classification and service-level commitments.
7. Rate limits, quotas, reconnect and backfill behavior.
8. Authentication and key scopes.
9. Storage and redistribution rights.
10. Free tier, paid tier, renewal, and hidden costs.
11. Data quality checks and known outages.
12. Adapter owner, tests, last verification date.

## 7. Open-source platforms, libraries and research leads

**Do not adopt a library based on its name alone.** Confirm canonical repository, current maintenance, license at the exact version, transitive dependencies, security posture, and whether its architecture fits the project.

### 7.1 Charting and market visualization
- TradingView Lightweight Charts — candidate for interactive financial charts; verify current license and attribution requirements.
- OpenAlgo Charts — previously identified as a possible chart/terminal prototype for Footprint, Volume Profile, TPO, CVD and DOM. Verify exact repository, license, current maintenance, and whether its data model fits. Trade-level footprint still requires appropriate trade data.
- KLineChart — candidate charting engine; verify current project and license.
- OpenChart — research lead; exact project identity and license must be verified before use.
- TradeCanvas — research lead; verify canonical source and license.
- GammaGrid / GEX tracker projects — research leads, not approved dependencies.

### 7.2 Quantitative, execution-simulation and research frameworks
- NautilusTrader — event-driven trading/backtesting architecture reference; inspect licensing and runtime complexity.
- vectorbt — vectorized quantitative research/backtesting candidate; check version/license and limitations.
- Backtrader — Python backtesting framework candidate; review maintenance and integration fit.
- Freqtrade — crypto strategy research/backtesting framework; avoid importing its execution assumptions into II.
- QuantLib — quantitative finance library; evaluate only for specific pricing/risk requirements.
- OpenBB — financial data and research platform; inspect extension/API model, license, and provider terms.
- CCXT — exchange adapter library; keep behind provider-neutral interfaces.

### 7.3 Terminal and flow-analysis architecture references
- tradoor terminal — previously noted as AGPL-3.0; architecture reference only until legal/copy-left implications are reviewed.
- Flowdepth — previously noted as GPL-3.0-or-later; architecture reference only pending license review.
- Kairos and other market-structure/flow projects — research leads requiring canonical-repository and license verification.

### 7.4 Adoption policy
- Prefer small, replaceable adapters over framework lock-in.
- Keep the core standard-library-only until a written dependency decision is approved.
- Record exact package version, commit/tag, license, SBOM entry, vulnerability status, and owner.
- AGPL/GPL components require explicit legal review before copying, linking, or deploying them in a closed-source product.
- Do not copy code from projects simply because they are open source; comply with license notices and attribution.

## 8. AI models, agents, skills, plugins and MCP

The core engines must remain deterministic and independently testable. LLMs may explain evidence, formulate research plans, summarize anomalies, or coordinate tools, but must not silently alter source data or fabricate market observations.

### 8.1 Candidate model families previously discussed
- Qwen — Arabic/multilingual and general model candidates; compare model sizes and local inference feasibility.
- Llama — general-purpose open-weight model family; inspect each model's own license.
- Jais — Arabic-focused model family; verify current availability, model license, and benchmark performance.
- Gemini via AI Studio — external hosted model option; verify quotas, privacy, and current terms.
- Ollama — local model runtime candidate for the Mac/workstation environment.
- DeepSeek — model family and tooling research candidate; verify current model license and data handling.
- Hugging Face Hub — model and dataset discovery; vet each artifact separately.

No model is pre-approved. Compare Arabic Egyptian dialect quality, financial reasoning, structured output reliability, tool-use safety, context length, latency, VRAM/RAM footprint, licensing, and operating cost.

### 8.2 Agent roles
- Research Director: assigns research tasks and checks evidence.
- Market Data Steward: provider health, timestamps, gaps, units and lineage.
- Order Flow Analyst: CVD, footprint, liquidity and auction context.
- Options Analyst: chains, Greeks, IV, GEX and volatility.
- Macro/Intermarket Analyst: rates, FX, commodities, macro releases and cross-asset context.
- Quant Validation Agent: backtests, leakage checks, statistical validation and reproducibility.
- Strategy Researcher: documents hypotheses and scenario logic; cannot execute orders.
- Risk Reviewer: costs, drawdowns, stress, exposure and failure modes.
- License/Security Auditor: dependency, credential, provider terms and supply-chain review.
- Widget Publisher: packages approved outputs with provenance and UX metadata.
- Documentation Curator: maintains this file, changelog, decision records and research backlog.

### 8.3 Skills/MCP and integration candidates
- GitLab and GitHub connectors for repository, issues, merge requests, CI and review workflows.
- Hugging Face Hub tools for model discovery and metadata.
- FRED data skill/adapter.
- OpenBB financial research/MCP integration candidate.
- CCXT adapter.
- Unusual Whales integration candidate (subject to paid access and terms).
- Financial Data MCP / OpenMarkets and other MCP server leads — verify canonical source, tool schemas, license, security and data provenance.
- Browser research tools for official docs and provider verification.

An MCP tool is an untrusted data/action boundary. Define allowlists, read-only defaults, schema validation, timeouts, rate limits, audit logs, and human confirmation for external writes or paid actions.

## 9. Canonical evidence and data contracts — target design

Current Evidence is a minimal foundation. Extend carefully and version the contract. Recommended fields:

- `schema_version`
- `engine`, `engine_version`, optional model/version
- `value` and explicit unit/currency/scale
- `instrument`, `venue`, `market`, `timeframe`
- `as_of` cutoff and event-time range
- `event_time`, `received_at`, `processed_at`
- `source`, provider ID, endpoint/feed
- `delay_class`: live/delayed/cached/mock/unknown
- `quality`: ok/stale/gap/partial/unknown
- coverage, missing intervals, sequence continuity
- `license` and data-rights classification
- assumptions, parameters and configuration hash
- input snapshot ID/hash and replay reference
- warnings, confidence/uncertainty, and invalidation conditions

Never conflate event time with receive time. Use UTC internally; localize only in presentation. Store integer epoch units consistently and name the unit explicitly (the current Evidence contract uses milliseconds for `as_of`).

## 10. Data architecture and processing pipeline

Recommended logical flow:

1. Provider adapters — REST/WebSocket, authentication, subscription and capability discovery.
2. Raw capture — append-only, timestamped, source-tagged records where storage rights permit.
3. Validation — schema, units, monotonic timestamps, duplicate detection, sequence gaps, clock skew.
4. Normalization — canonical instrument IDs, side conventions, contract multipliers, timezone and units.
5. Recorder/replay — reproducible event streams and snapshots.
6. Feature/analytics engines — pure functions receiving bounded input and explicit `as_of`.
7. Evidence builder — attach provenance, assumptions, quality and version.
8. Confluence layer — compare evidence without erasing disagreements.
9. API/widget registry — publish typed outputs with freshness and limitations.
10. Agent interface — allowlisted, read-only research tools by default.

Keep raw, normalized, and derived data distinguishable. Do not overwrite source records with corrected values; version corrections and preserve lineage.

## 11. Validation and anti-leakage policy

Every quantitative engine must:
- Require an explicit cutoff and reject future rows.
- Define whether decisions occur at event time, bar close, or next bar.
- Use only information actually available at the decision timestamp.
- Handle revisions, delayed reports, and late-arriving records.
- Record input snapshots and deterministic parameters.
- Test boundary timestamps and timezone transitions.
- Include unit tests, property tests where useful, and replay fixtures.
- Validate with walk-forward and truly unseen periods.
- Include fees, spread, slippage, funding, borrow, market impact and realistic fill assumptions.
- Report sample size, uncertainty, drawdown and failure cases.
- Compare against simple baselines.
- Avoid selecting parameters on the final test set.
- Keep exploratory results separate from validated research.

No signal should be called “institutional,” “smart money,” or “high probability” merely because a chart pattern or model labels it so. Labels must be supported by operational definitions and evidence.

## 12. Security, privacy, licensing and operational safeguards

- No API keys, tokens, passwords or personal credentials in source files, documentation, issues or commits.
- Secrets through environment variables or an approved secret manager; redact logs.
- Start with read-only, least-privilege API keys.
- No order placement, account withdrawals, or execution endpoints in II.
- Network allowlists and request timeouts for adapters.
- Validate external payloads; treat provider text and MCP output as untrusted.
- Pin dependencies and review transitive packages.
- Track license and data rights for every dataset and dependency.
- Respect provider rate limits and terms; no scraping or redistribution where prohibited.
- Keep a threat model and incident/revocation procedure.
- Backups must be encrypted, tested, and separated from primary infrastructure.
- Record operator actions and data-source changes.
- Human approval before paid service activation, new permissions, deployment, merge, or production data retention.

## 13. Sustainable development model

### 13.1 Engineering sustainability
- One canonical implementation per engine.
- Modules under 300 lines unless owner-approved exception is documented.
- Pure calculation functions separated from I/O.
- Typed schemas and stable versioned contracts.
- Lazy imports and explicit lifecycle management.
- No background polling faster than the approved interval without documented need.
- Idempotent jobs, single-flight execution, bounded retries and backoff.
- Graceful shutdown and observable job state.
- Structured logs and health endpoints; never log secrets.
- Reproducible test fixtures and pinned toolchain.

### 13.2 Data sustainability
- Prefer official/free sources when legally and technically suitable.
- Keep provider-specific quirks inside adapters.
- Cache only within provider terms.
- Store only what is needed and permitted.
- Define retention, compaction, and deletion policies.
- Monitor gaps, drift, latency and cost.
- Have a fallback provider where practical, but never silently blend incompatible feeds.

### 13.3 Project sustainability
- Maintain `CHANGELOG.md`, architecture decision records (ADRs), provider registry, dependency/license inventory, and research backlog.
- Every feature has an owner, objective, acceptance tests, and rollback path.
- Quarterly review of dependencies, data terms, security, costs and roadmap.
- Separate experimental, validated, and production-ready labels.
- Use small merge requests with evidence; no giant unreviewed changes.
- Keep local tests mandatory; CI must pass before merge.
- Tag stable releases and maintain migration notes.

## 14. Recommended phased roadmap

### Phase 0 — Establish trustworthy foundation
- [x] Standalone project directory and clean branch.
- [x] RULES.md with ten initial constraints.
- [x] Evidence contract, no-lookahead guard, lazy registry, background Job, CVD example, dashboard path adapter.
- [x] Nine local unit tests reported passing.
- [ ] Open MR and inspect full diff.
- [ ] Run CI; resolve quota or runner limitations without bypassing required tests.
- [ ] Add CI job for stdlib unit tests and lint/compile checks.
- [ ] Add changelog, contribution guide, architecture decisions and security policy.
- [ ] Verify adapter import safety and prevent arbitrary path loading.

### Phase 1 — Reliable data foundation
- [ ] Provider capability registry and canonical instrument schema.
- [ ] One read-only crypto provider adapter first (choose based on owner-approved venue and data need).
- [ ] WebSocket lifecycle, sequence handling, reconnect/backoff and rate limits.
- [ ] Data Health widget and structured logs.
- [ ] Raw capture/replay fixture where license permits.
- [ ] Test event-time vs received-time and late messages.

### Phase 2 — Core market microstructure
- [ ] CVD backed by verified trade stream and documented side classification.
- [ ] Time & Sales and order-book snapshot adapter.
- [ ] VWAP/Anchored VWAP.
- [ ] Volume Profile.
- [ ] Footprint only after trade-level bid/ask data quality is proven.
- [ ] Historical replay and visual comparison with source feed.

### Phase 3 — Options and volatility
- [ ] Deribit adapter and options contract normalization.
- [ ] IV/Greeks calculation validation.
- [ ] Options chain and volatility surface.
- [ ] GEX with explicit assumptions and sensitivity analysis.
- [ ] Delayed vs live source separation and provider entitlement checks.

### Phase 4 — Market structure and confluence
- [ ] Deterministic FVG/IFVG, BOS/CHoCH and liquidity definitions.
- [ ] Multi-timeframe aggregation without future leakage.
- [ ] Evidence-based confluence matrix that preserves conflicting signals.
- [ ] Replay tests around pivots and confirmation delays.

### Phase 5 — Macro and quantitative validation
- [ ] FRED/CFTC/official macro adapters.
- [ ] Vintage-aware macro series and publication-time handling.
- [ ] Backtest engine or carefully selected research framework.
- [ ] Walk-forward, OOS, cost modeling, stress and sensitivity tests.
- [ ] Strategy research cards with explicit invalidation and uncertainty.

### Phase 6 — AI Desk integration and distribution
- [ ] Read-only APIs and MCP tools with schemas and audit logs.
- [ ] Specialist agents grounded in Evidence objects.
- [ ] Widget registry and embedding into XPiX/XBX.
- [ ] Independent II deployment and release process.
- [ ] Operational runbooks, backups, monitoring and cost controls.

## 15. Research priorities and questions to answer

### Highest priority
1. Which exchange and instruments are the first supported scope (e.g. crypto spot/perpetuals, BTC/ETH options, gold/FX)?
2. What exact feed is legally available for historical trades and aggressor-side classification?
3. Which source provides reliable order-book snapshots and sequence continuity?
4. What is the minimal canonical instrument/trade/book schema?
5. How will replay fixtures be stored, versioned and licensed?
6. What is the CI runner/quota path for this project?
7. What are the import side effects and security boundaries of dashboard modules loaded by the adapter?

### Next priority
8. Which options data is genuinely accessible at the intended budget and delay?
9. Is GEX data independently reproducible from licensed OI/IV inputs?
10. Which charting library best fits the widget requirements and license constraints?
11. Is a persistent database needed now, or can the first release use files/SQLite?
12. What storage retention is needed for ticks, trades, candles and derived features?
13. What is the lowest-cost secure deployment model and backup location?
14. Which Arabic-capable model can run locally within available Mac/workstation resources?
15. What minimum monitoring and alerting is necessary without creating unnecessary cloud spend?

### Research method
- Start from official documentation and canonical repositories.
- Verify repository identity, latest release, commit activity, license file, open issues, security advisories and installation footprint.
- Compare at least two alternatives for critical components.
- Separate verified facts, vendor claims, community reports, and our own test results.
- Capture URL, date checked, exact version/commit and decision rationale.
- Do not turn a research lead into a dependency until it passes the adoption checklist.

## 16. Initial acceptance criteria for any new engine

A new engine is not complete until it has:
- A concise problem statement and deterministic definition.
- A documented input schema, units, venue and timeframe.
- Explicit `as_of` and no-lookahead behavior.
- Evidence output with source, quality, delay, license, assumptions and version.
- Unit tests including empty, malformed, stale, duplicate and future inputs.
- A replay fixture or reproducible sample.
- Complexity and performance notes.
- Known limitations and failure modes.
- Dependency/license review (stdlib-only unless approved).
- A widget/API contract if it is intended for user display.
- Documentation and changelog entry.

## 17. Collaboration instructions for Claude, Gemini and other agents

1. Read this file and `RULES.md` before changing anything.
2. Inspect the actual branch and code; this document is context, not proof that a feature exists.
3. Distinguish **implemented**, **existing elsewhere**, **planned**, **candidate**, and **unverified**.
4. Never copy dashboard code into II. Propose or implement an adapter with tests.
5. Never modify XPiX/XBX or other repositories from an II task unless explicitly assigned.
6. Do not add a dependency without written owner approval and license review.
7. Do not add trading or order-execution functionality.
8. Do not commit secrets, personal data, or private API responses.
9. Run `python3 -m unittest discover -s tests` and report the exact result.
10. Do not claim CI passed unless the GitLab pipeline result is visible and successful.
11. Do not merge, deploy, invite collaborators, enable paid services, or change permissions without owner approval.
12. Work in small commits and report changed files, tests, risks, and next steps.
13. If information is missing, ask one focused question rather than inventing an answer.
14. Preserve existing work and avoid destructive resets, force pushes, or history rewrites.

### Agent task template

```text
Project: Institutional Intelligence
Repository: 6868-group/ai-trading-dashboard
Branch: feat/institutional-intelligence-clean
Read first: MASTER_CONTEXT.md and RULES.md

Task:
[Write one bounded task]

Constraints:
- Keep the project standalone.
- Adapter, not code duplication.
- Stdlib only unless approved.
- Lazy, no-lookahead, Evidence for every output.
- No trading or order execution.
- Tests required; no merge/deploy without owner approval.

Deliver:
- Findings and evidence.
- Files changed and rationale.
- Tests run with exact output.
- Risks, limitations and license/data-rights notes.
- Recommended next step.
```

## 18. Glossary

- **CVD:** Cumulative Volume Delta, signed buy volume minus sell volume under a defined aggressor-side convention.
- **GEX:** Gamma Exposure; often an estimate based on open interest, Greeks and assumptions about dealer/customer positioning.
- **IV:** Implied volatility.
- **RV:** Realized volatility.
- **OI:** Open interest.
- **DOM:** Depth of Market/order book.
- **T&S:** Time & Sales.
- **POC:** Point of Control.
- **VAH/VAL:** Value Area High/Low.
- **HVN/LVN:** High/Low Volume Node.
- **FVG/IFVG:** Fair Value Gap / Inverse Fair Value Gap.
- **BOS/CHoCH/MSS:** Break of Structure / Change of Character / Market Structure Shift.
- **MTF:** Multi-timeframe.
- **OOS:** Out of sample.
- **MCP:** Model Context Protocol.
- **Evidence:** A provenance-bearing record attached to every analytical result.

## 19. Final operating principle

Institutional Intelligence should become a dependable evidence engine, not a collection of flashy indicators. Its long-term advantage must come from reliable data lineage, reproducible analysis, clear assumptions, rigorous validation, modular integrations, and sustainable operating cost. When evidence is weak or unavailable, the system must say so plainly rather than manufacture certainty.
