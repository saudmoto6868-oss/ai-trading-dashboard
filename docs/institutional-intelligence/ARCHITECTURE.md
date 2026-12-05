# XPiX Institutional Intelligence — Architecture & Integration Contract

Status: first implementation increment / registry shell  
Base commit: 66bf6bb7 (main, 2026-12-04)  
Working branch: feat/institutional-intelligence-workspace  
Page: new top-level page index 24, after TIA  
Operating mode: read-only research and decision support; no order execution

## 1. Purpose and boundary

Institutional Intelligence is a specialized market analytics workspace inside XPiX. It is an additive extension, not a rewrite of the Dashboard, Workspace, TIA, Options & macro, Spot, Radar or Technical Office.

The existing TIA page remains the broader Trade Intelligence Agency / parent-company terminal and Director. The new page is the dedicated market-microstructure and institutional analytics laboratory: Order Flow, Liquidity, Volume/Auction, Options/Dealer Positioning, Macro/Intermarket, Quant, market schools, evidence confluence and reusable widgets.

## 2. Existing implementation to reuse

| Existing asset | Current role | Integration decision |
|---|---|---|
| modules/workspace.py + workspace_app.html + modules/ws/* | Client-side Workspace, chart, DOM, Time & Sales, Footprint / liquidity views, order-flow desk | Keep authoritative; do not grow the monolithic bundle for the first increment |
| OKX / Hyperliquid browser feeds | Existing crypto price, trade and book context | Reuse existing feed contract; add connectors only after coverage tests |
| modules/options_desk.py | Deribit public BTC/ETH option summaries and DVOL history | Reuse; coverage is BTC/ETH, cache and freshness remain visible |
| modules/cboe_options.py | Undocumented delayed Cboe JSON parser, roughly 15-minute delayed | Experimental only; mock-tested, not a guaranteed supported API |
| modules/gex.py | GEX per strike, call/put walls and estimated gamma flip | Reuse as descriptive context; dealer sign is an assumption, not observed inventory |
| modules/options_flow.py | Unusual Whales flow API client | Existing code only; paid key and live response validation are outstanding |
| modules/own_orderflow.py / modules/orderflow_panel.py | Pure calculations for trade-based volume profile, absorption, order blocks and panel summary | Reuse after test gate and executed-trade adapter; not wired to live trade feed yet |
| modules/flow_manual.py | Research manual, source limitations, evidence tiers and forward-test protocol | Keep as research reference |
| modules/fred_feed.py, fred_regime.py, intermarket.py, CMC integration | Macro and cross-asset context | Reuse and normalize event/release timestamps |
| modules/desk_risk.py, Journal, Strategy Ledger and Lab | Risk, replay and validation components | Integrate read-only through explicit contracts |
| modules/tia_page.py / docs/TIA_FOUNDATION.md | Broader TIA Director and institutional parent workspace | Keep separate; no duplicate Director or identity |

## 3. Layered architecture

1. Workspace shell: dedicated page 24, catalog navigation, market/symbol context and saved layout.
2. Provider registry: adapter identity, supported assets, channels, authentication, quota, timestamps, latency, license and status.
3. Ingestion: REST snapshots, WebSocket events, sequence recovery, reconnect, backfill and recorder.
4. Normalization: canonical Trade, Quote, OrderBookSnapshot, OrderBookDelta, Candle, OptionContract, MacroObservation and DerivedMetric schemas.
5. Analytics engines: Order Flow, Liquidity, Volume/Auction, Options, ICT/SMC, VWAP, Quant, Macro, Positioning, Elliott/Gann/Harmonic and Risk.
6. Evidence contract: source, event timestamp, received timestamp, units, coverage, delay, quality, assumptions and calculation version.
7. Confluence: compare evidence and disagreements; do not double-count correlated inputs or call an uncalibrated score a probability.
8. Widget registry/factory: versioned descriptors, declared inputs, required data, outputs, refresh policy, permissions and embedding contract.
9. Agents / MCP: specialist agents invoke approved read-only tools; they do not bypass provider adapters or write orders.

## 4. Canonical evidence requirements

Every provider event or derived metric must carry provider_id, venue, instrument_id, asset_class, event_type, event_ts_utc, received_ts_utc, price/quantity/side/unit where applicable, is_delayed, delay_seconds, coverage, sequence where available, quality_status, assumptions, license_class, engine_id, engine_version and input_snapshot_id.

Executed trades are not resting liquidity. Candle-derived volume allocation is not trade-level footprint. A book snapshot is not a full order-cancel event stream. Estimated liquidation maps and GEX dealer positioning must be labelled as estimates.

## 5. Widget contract

Each widget is a versioned registry entry: widget_id, version, school_id, market_support, inputs, data_requirements, outputs, display_type, refresh_policy, replay_support, permissions and provenance_policy.

A widget may be displayed in Institutional Intelligence or embedded in another XPiX page only through a stable read-only adapter. The first increment registers the catalog; the factory and cross-page embed API are later gates.

## 6. Non-negotiable quality gates

- No lookahead / future leakage.
- Closed-bar stability; no repaint claims without replay tests.
- Event ordering and book sequence validation.
- Explicit stale/delayed/offline states; never convert missing data to zero.
- Historical replay must reproduce the same metric from the same input snapshot and engine version.
- Costs, spread, slippage and funding included in strategy evaluation.
- Out-of-sample / walk-forward validation before any performance claim.
- Provider license and display/redistribution terms checked before external display.
- No automatic order placement in this extension.

## 7. Initial implementation

This branch adds page index 24 and a read-only catalog. It intentionally does not call providers or claim live health. Existing pages and data adapters remain unchanged. Subsequent increments connect one engine and one widget family at a time.
