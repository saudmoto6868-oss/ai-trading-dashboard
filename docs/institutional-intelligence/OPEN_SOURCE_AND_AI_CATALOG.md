# Open-Source, Platform and AI Model Catalog

No upstream repository is copied into XPiX by this document.

## 1. Highest-priority chart / microstructure candidates

| Project | Strength | License / risk | Proposed use |
|---|---|---|---|
| OpenAlgo Charts — https://github.com/Pendia/OpenAlgo-Charts | Data-agnostic Canvas engine; Footprint, Volume Profile, TPO, CVD, DOM, chart registries | Apache-2.0 per upstream README | First prototype candidate; inspect API, bundle size, mobile and embedding |
| tradoor terminal — https://github.com/tradoor-terminal/tradoor | Rust/WASM/WebGL2; multi-exchange DOM, tape, Footprint, TPO, liquidation, CVD, replay, backtest | AGPL-3.0; network copyleft review before reuse | Architecture / UX reference |
| Flowdepth — https://github.com/Niketion/flowdepth | Rust desktop; historical L2 heatmap, Footprint, tape, DOM, VP, CVD, Deribit GEX and recovery | GPL-3.0-or-later; strong copyleft review before reuse | Architecture / data recovery reference |
| Order Flow Screener — https://github.com/zadescoxp/order-flow-screener | Crypto and selected FX footprint, CVD, L2 heatmap, OI, funding, liquidations and replay | Verify exact repository and dependency licenses | Feature benchmark and adapter review |
| Lightweight Charts — https://github.com/tradingview/lightweight-charts | Lightweight financial chart foundation | Check current license and attribution requirements | General chart layer; not a Footprint engine by itself |

## 2. Professional platform benchmarks

- Bookmap: liquidity heatmap, depth history, replay and order-book behavior.
- Sierra Chart: Numbers Bars, DOM, TPO, profile and historical replay.
- Quantower: modular trading workspace, DOM and cluster charts.
- GoCharting: footprint, volume profile and options analytics presentation.
- TradingView: chart interaction and study UX; proprietary platform is not the same as Lightweight Charts.

These are UX and workflow references, not code dependencies unless a permitted SDK/library is separately identified.

## 3. Quant / research engines

- NautilusTrader: event-driven research and trading architecture candidate; review current license, data adapters and integration footprint.
- OpenBB: financial research and provider integration candidate; not an exchange-grade L2 feed.
- QuantLib: derivatives pricing and quantitative finance primitives.
- vectorbt: vectorized research and backtesting candidate.
- Backtrader: Python backtesting framework.
- Freqtrade: crypto strategy research / paper-trading ecosystem; not the institutional data engine.

Exact license, version, maintenance state and transitive dependencies must be recorded before adoption.

## 4. Hugging Face time-series models

| Model family | Candidate use | Gate |
|---|---|---|
| Google TimesFM (including current 3.x family) | General forecasting baseline | Check exact model card, weight license, context length and hardware |
| Amazon Chronos-2 / Chronos-3 | Probabilistic forecasts and uncertainty intervals | Check exact model card/version and inference cost |
| Kronos | Financial OHLCV-specific research | Validate training-data disclosure, license and out-of-sample value |
| Salesforce Moirai | General time-series benchmark | Check model card and runtime |
| TiRex | Additional forecasting benchmark | Check exact repository/model card and license |

Models are research baselines only. They do not create reliable trade signals by themselves and do not replace trade-level microstructure models.

## 5. Skills, plugins and MCP options

| Capability | Candidate | Use in XPiX | Status |
|---|---|---|---|
| Exchange connectors | Native OKX / Hyperliquid / Deribit adapters | First-party provider layer | Existing |
| Multi-exchange REST | CCXT | Normalize exchange REST methods | Candidate |
| Options data | Unusual Whales connector / API | Flow and options research | Existing client code; paid and unverified |
| Financial research | OpenBB / OpenMarkets-style MCP tools | Read-only research and provider discovery | Evaluate |
| Market data MCP | CCXT MCP / fin-data MCP-style servers | Agent access to approved data adapters | Evaluate exact repo/schema |
| Source control | GitHub / GitLab connectors | Research, code review and catalog refresh | External integration, not runtime market data |
| Model hub | Hugging Face Hub | Model cards, weights, datasets and inference | Candidate |
| Skills | Data quality, order flow, options, replay, license audit, quant validation, widget publishing | Repeatable specialist procedures | To be versioned in repo |
| MCP Gateway | Internal allow-listed gateway | Auth, quotas, read-only scopes and audit logs | Planned |

MCP is the agent tool boundary, not the core ingestion engine. Provider adapters and analytics remain deterministic services called by both UI and agents.

## 6. Specialist agents

Data Steward; Order Flow Specialist; Liquidity Specialist; Options Specialist; Auction/Volume Specialist; Schools Specialist; Quant Validation Specialist; Macro/Intermarket Specialist; Risk Specialist; Confluence Director.

Every agent uses the same evidence contract as the UI. Agents may not bypass provider limits, license rules or read-only permissions.
