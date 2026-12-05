"""Read-only registry for the Institutional Intelligence XPiX extension."""
from __future__ import annotations

SCHOOLS = [
 {"id":"order_flow","name":"Order Flow","status":"partial","existing":"Workspace DOM / Time & Sales / Footprint; modules/own_orderflow.py and orderflow_panel.py","gap":"Connect executed trades to reusable Delta/CVD, trade-based volume profile and absorption; add replay history."},
 {"id":"liquidity","name":"Liquidity & Microstructure","status":"partial","existing":"OKX / Hyperliquid order-book views and Workspace liquidity map","gap":"Normalize incremental L2, sequence recovery, pull/stack history and cross-venue depth."},
 {"id":"volume_auction","name":"Volume Profile & Auction Market Theory","status":"partial","existing":"Candle-derived approximate profile in Order Flow Desk; concepts in flow_manual.py","gap":"Trade-level Volume Profile, TPO sessions, composite profiles and developing POC."},
 {"id":"options","name":"Options & Dealer Positioning","status":"partial","existing":"Deribit BTC/ETH public options + DVOL; Cboe delayed unofficial adapter; GEX estimator; Unusual Whales client code","gap":"Verified licensed US options data, historical snapshots, IV surface and validated options flow."},
 {"id":"smc_ict","name":"ICT / SMC & Market Structure","status":"partial","existing":"Existing chart scanners, FVG / structure / pattern tooling and alerts","gap":"Unify definitions, closed-bar behavior, provenance and out-of-sample validation."},
 {"id":"vwap_execution","name":"VWAP & Execution Benchmarks","status":"partial","existing":"Existing chart studies and execution/risk context","gap":"Anchored VWAP, session bands and benchmark slippage from eligible trade data."},
 {"id":"quant","name":"Quantitative Research","status":"partial","existing":"Backtests, Strategy Lab, holdout gates, calibration and risk modules","gap":"Common experiment protocol, walk-forward, costs, regime splits and reproducible datasets."},
 {"id":"macro","name":"Macro & Intermarket","status":"partial","existing":"FRED, CMC, macro regime and intermarket modules","gap":"Release timestamps/revisions, cross-asset lead/lag and source-health display."},
 {"id":"positioning","name":"Positioning & Sentiment","status":"partial","existing":"Crypto funding, OI and liquidation context in existing market views","gap":"COT, validated equity positioning and cross-venue aggregation."},
 {"id":"elliott_gann","name":"Elliott / Gann / Harmonic","status":"partial","existing":"Existing Elliott, Gann, harmonic and pattern modules / Workspace alerts","gap":"Publish outputs as separate evidence; validate repaint/lookahead behavior."},
 {"id":"risk","name":"Portfolio & Risk","status":"partial","existing":"desk_risk.py, decision desk, journal limits and Strategy Ledger","gap":"Unified exposure, correlation clusters, scenario shocks and risk attribution."},
]

WIDGETS = [
 {"id":"market_overview","name":"Market Regime & Cross-Asset Board","school":"Macro / Intermarket","status":"planned","data":"OHLCV, FRED, volatility, cross-asset prices"},
 {"id":"footprint","name":"Footprint / Bid × Ask","school":"Order Flow","status":"existing_partial","data":"Executed trades with aggressor side; candles alone are insufficient"},
 {"id":"delta_cvd","name":"Delta & CVD","school":"Order Flow","status":"existing_partial","data":"Executed trades with reliable aggressor classification"},
 {"id":"tape","name":"Time & Sales","school":"Order Flow","status":"existing","data":"Exchange trade stream"},
 {"id":"dom","name":"DOM / Depth Ladder","school":"Liquidity","status":"existing","data":"Order-book snapshots or incremental L2"},
 {"id":"liquidity_heatmap","name":"Liquidity Heatmap / Pull-Stack","school":"Liquidity","status":"existing_partial","data":"Sequenced L2 events; snapshot-only coverage must be labelled"},
 {"id":"volume_profile","name":"Trade Volume Profile / POC / VAH / VAL","school":"Volume & Auction","status":"planned","data":"Executed trades by price; candle allocation is approximate"},
 {"id":"tpo","name":"TPO / Market Profile","school":"Volume & Auction","status":"planned","data":"Timestamped trades or session bars with declared methodology"},
 {"id":"vwap","name":"Session & Anchored VWAP","school":"VWAP & Execution","status":"existing_partial","data":"Trades or provider VWAP with session/anchor definition"},
 {"id":"gex","name":"GEX / Gamma Flip / Walls","school":"Options","status":"existing_partial","data":"Option chain, OI, Greeks, multiplier, underlying and sign assumptions"},
 {"id":"options_chain","name":"Options Chain / Greeks / OI","school":"Options","status":"existing_partial","data":"Licensed or public option-chain provider"},
 {"id":"iv_surface","name":"IV Surface / Skew / Term Structure","school":"Options","status":"planned","data":"Option IV, expiries, strikes and quality filters"},
 {"id":"options_flow","name":"Unusual Options Flow","school":"Options","status":"candidate_paid","data":"Provider flow feed, subscription and redistribution license"},
 {"id":"liquidations","name":"Liquidation Map / Funding / OI","school":"Positioning","status":"existing_partial","data":"Exchange-reported liquidation events; estimates labelled as estimates"},
 {"id":"smc","name":"BOS / CHoCH / FVG / Order Blocks","school":"ICT / SMC","status":"existing_partial","data":"OHLCV with closed-bar and no-lookahead rules"},
 {"id":"gann_elliott","name":"Elliott / Gann / Harmonic Map","school":"Elliott / Gann / Harmonic","status":"existing_partial","data":"Existing school engines and historical validation"},
 {"id":"risk_board","name":"Exposure / Drawdown / Scenario Risk","school":"Portfolio & Risk","status":"existing_partial","data":"Journal, positions, portfolio and risk parameters"},
 {"id":"replay","name":"Market Replay & Research Recorder","school":"Quantitative Research","status":"planned","data":"Timestamped raw events and reproducible snapshots"},
 {"id":"confluence","name":"Evidence Confluence & Specialist Agents","school":"Intelligence Core","status":"planned","data":"Validated outputs with provenance, age, units and conflicts"},
]

PROVIDERS = [
 {"id":"okx","name":"OKX public feeds","markets":"Crypto spot / derivatives","status":"connected_existing","coverage":"Existing Workspace browser feeds: candles, book and trades; verify channel and history coverage per widget.","cost":"Public market data; exchange limits and terms apply."},
 {"id":"hyperliquid","name":"Hyperliquid public feeds","markets":"Crypto perps / spot","status":"connected_existing","coverage":"Existing feed integration; book sampling is not necessarily a complete cancellation event tape.","cost":"Public data; validate rate limits and retention."},
 {"id":"deribit","name":"Deribit public API","markets":"BTC / ETH options and DVOL","status":"connected_existing","coverage":"Existing options_desk.py: public option summaries and daily DVOL; BTC/ETH scope.","cost":"Public endpoints; current read-only use needs no trading key."},
 {"id":"cboe_delayed","name":"Cboe delayed quotes JSON","markets":"US listed options / indices","status":"experimental_unofficial","coverage":"Existing parser; undocumented endpoint, about 15-minute delayed; mock-tested, not verified live in build sandbox.","cost":"Reuse rights and production entitlement need review."},
 {"id":"unusual_whales","name":"Unusual Whales API","markets":"US options flow / equities","status":"code_only_paid_unverified","coverage":"Existing options_flow.py client; paid key and live response validation outstanding.","cost":"Paid plan/API; verify contract and redistribution rights."},
 {"id":"fred","name":"FRED API","markets":"US macro / rates / economic series","status":"connected_existing","coverage":"Existing fred_feed.py and regime modules; preserve release dates and revisions.","cost":"Free API access requires registered API key."},
 {"id":"coinmarketcap","name":"CoinMarketCap","markets":"Crypto market context","status":"connected_existing","coverage":"Existing integration; context, not trade-by-trade flow or L2.","cost":"Plan/key limits apply."},
 {"id":"yahoo","name":"Yahoo Finance / yfinance","markets":"Equities / ETFs / macro proxies","status":"existing_reference","coverage":"Historical/reference usage; unofficial, not guaranteed realtime or institutional feed.","cost":"No paid entitlement assumed; terms/reliability need review."},
 {"id":"binance","name":"Binance public market streams","markets":"Crypto spot / futures","status":"candidate_free_public","coverage":"Candidate trades, depth, klines and WebSocket; not yet normalized in this extension.","cost":"Public endpoints subject to limits, regional access and terms."},
 {"id":"coinbase","name":"Coinbase Exchange market data","markets":"Crypto spot","status":"candidate_free_public","coverage":"Candidate trades, Level 2 and ticker; default WebSocket limits apply.","cost":"Default limits are free; enhanced limits are paid."},
 {"id":"bybit_kraken","name":"Bybit / Kraken / Gate / Bitget","markets":"Crypto spot / derivatives","status":"candidate_free_public","coverage":"Candidate connectors; add after schema, sequence and reconnect tests.","cost":"Public endpoints subject to venue limits and terms."},
 {"id":"ccxt","name":"CCXT","markets":"Multi-exchange crypto","status":"candidate_library","coverage":"REST normalization library; it is not itself a market-data provider.","cost":"Open-source library; exchange terms apply."},
 {"id":"alpaca","name":"Alpaca Basic","markets":"US equities / options","status":"candidate_free_limited","coverage":"Basic equities feed is IEX, not full consolidated tape; options Basic is indicative, not OPRA.","cost":"Free tier; full coverage is paid."},
 {"id":"twelve_data","name":"Twelve Data","markets":"Equities / FX / crypto","status":"candidate_free_limited","coverage":"Quota-limited; not assumed to be L2 or institutional options flow.","cost":"Free quota and commercial display terms need review."},
 {"id":"cme","name":"CME / CQG / Rithmic / dxFeed","markets":"Futures / commodities","status":"candidate_licensed","coverage":"Commercial route for reliable ES/NQ/GC/CL depth and history; delayed website quotes are not a feed.","cost":"Licensed exchange/vendor entitlements."},
]

PLATFORMS = [
 {"id":"bookmap","name":"Bookmap","kind":"commercial_benchmark","fit":"Liquidity heatmap, depth events and replay.","license":"Proprietary; benchmark only."},
 {"id":"sierra","name":"Sierra Chart","kind":"commercial_benchmark","fit":"Numbers Bars, depth, TPO and replay.","license":"Proprietary; benchmark only."},
 {"id":"quantower","name":"Quantower","kind":"commercial_benchmark","fit":"Modular workspace, DOM and cluster charts.","license":"Proprietary / plan-dependent."},
 {"id":"gocharting","name":"GoCharting","kind":"commercial_benchmark","fit":"Footprint, profile and options presentation.","license":"Proprietary / plan-dependent."},
 {"id":"tradingview","name":"TradingView","kind":"commercial_benchmark","fit":"Chart UX and studies; separate from Lightweight Charts.","license":"Platform proprietary; inspect library license separately."},
 {"id":"tradoor","name":"tradoor terminal","kind":"oss_reference","fit":"Rust/WASM/WebGL2: multi-exchange DOM, Footprint, TPO, liquidation, CVD, replay and backtest.","license":"AGPL-3.0; network copyleft review before reuse."},
 {"id":"flowdepth","name":"Flowdepth","kind":"oss_reference","fit":"Rust desktop: Footprint, historical L2 heatmap, tape, DOM, VP, CVD, Deribit GEX and recovery.","license":"GPL-3.0-or-later; strong copyleft review before reuse."},
 {"id":"openalgo_charts","name":"OpenAlgo Charts","kind":"oss_reference","fit":"Data-agnostic Canvas engine with Footprint, Volume Profile, TPO, CVD, DOM and registries.","license":"Apache-2.0 per upstream README; prototype candidate."},
 {"id":"order_flow_screener","name":"Order Flow Screener","kind":"oss_reference","fit":"Crypto/selected FX footprint, CVD, L2 heatmap, OI, funding, liquidations and replay.","license":"Verify exact repository and dependency licenses."},
 {"id":"nautilus","name":"NautilusTrader","kind":"oss_reference","fit":"Event-driven research and backtesting architecture candidate.","license":"Verify current license/version before adoption."},
 {"id":"openbb","name":"OpenBB","kind":"oss_reference","fit":"Financial research and provider integration, not exchange-grade L2.","license":"Verify current license and each provider extension."},
 {"id":"quantlib","name":"QuantLib","kind":"oss_reference","fit":"Derivatives pricing and quantitative finance primitives.","license":"Verify license and bundling obligations."},
 {"id":"vectorbt","name":"vectorbt","kind":"oss_reference","fit":"Vectorized research and backtesting candidate.","license":"Verify edition/license before production."},
]

MODELS = [
 {"id":"timesfm","name":"Google TimesFM 3.0 / 2.5","use":"General time-series forecasting baseline.","status":"evaluate_model_card"},
 {"id":"chronos","name":"Amazon Chronos-2 / Chronos-3","use":"Probabilistic forecasting and uncertainty intervals.","status":"evaluate_model_card"},
 {"id":"kronos","name":"Kronos","use":"Financial OHLCV-specific research.","status":"evaluate_model_card"},
 {"id":"moirai","name":"Salesforce Moirai","use":"General time-series benchmark.","status":"evaluate_model_card"},
 {"id":"tirex","name":"TiRex","use":"Additional forecasting benchmark.","status":"evaluate_model_card"},
]

INTEGRATIONS = [
 {"id":"ccxt","name":"CCXT / exchange adapter","kind":"library","status":"candidate","purpose":"Normalize REST market-data calls across crypto exchanges; not a feed or a WebSocket entitlement by itself."},
 {"id":"ccxt_mcp","name":"CCXT MCP-style server","kind":"mcp","status":"research","purpose":"Expose approved exchange read methods to specialist agents; verify exact upstream project and schema."},
 {"id":"openbb","name":"OpenBB / financial research MCP","kind":"mcp","status":"research","purpose":"Financial research and provider discovery; not a substitute for exchange L2."},
 {"id":"unusual_whales","name":"Unusual Whales connector","kind":"plugin_api","status":"existing_code_paid_unverified","purpose":"Options flow and GEX context; current repo client needs paid key and live API validation."},
 {"id":"github_gitlab","name":"GitHub / GitLab connectors","kind":"plugin","status":"external_integration","purpose":"Source review, issue/MR tracking and upstream catalog refresh; not market data."},
 {"id":"huggingface","name":"Hugging Face Hub","kind":"model_registry","status":"candidate","purpose":"Model cards, datasets, weights and inference; check model-specific license and compute."},
 {"id":"fred","name":"FRED connector","kind":"provider_skill","status":"existing_adapter","purpose":"Macro time series with API key; preserve observation, release and revision timestamps."},
 {"id":"data_steward_skill","name":"Data Steward Skill","kind":"skill","status":"planned","purpose":"Validate provider health, freshness, event timestamps, units, coverage and licensing."},
 {"id":"orderflow_skill","name":"Order Flow Skill","kind":"skill","status":"planned","purpose":"Read executed trades, bid/ask aggressor, footprint, Delta/CVD and absorption with limitations."},
 {"id":"options_skill","name":"Options Intelligence Skill","kind":"skill","status":"planned","purpose":"Read option chains, Greeks, GEX, IV surface and dealer-sign assumptions."},
 {"id":"quant_validation_skill","name":"Quant Validation Skill","kind":"skill","status":"planned","purpose":"Enforce replay, holdout, walk-forward, costs, no-lookahead and calibration."},
 {"id":"license_audit_skill","name":"Data & License Audit Skill","kind":"skill","status":"planned","purpose":"Track API terms, display/redistribution rights, rate limits and model/code licenses."},
 {"id":"widget_publishing_skill","name":"Widget Publishing Skill","kind":"skill","status":"planned","purpose":"Validate widget manifests, data contracts, permissions and cross-page embedding."},
]

AGENTS = [
 {"id":"data_steward","name":"Data Steward","role":"Provider health, freshness, timestamps, schema and license checks."},
 {"id":"orderflow","name":"Order Flow Specialist","role":"Executed trades, Delta, CVD, Footprint, absorption and tape."},
 {"id":"liquidity","name":"Liquidity Specialist","role":"L2 depth, heatmap, imbalance, pull/stack and recovery."},
 {"id":"options","name":"Options Specialist","role":"Option chain, Greeks, GEX, IV surface and flow provenance."},
 {"id":"auction","name":"Auction / Volume Specialist","role":"Volume Profile, TPO, POC, value area and session context."},
 {"id":"schools","name":"Market Schools Specialist","role":"ICT/SMC, Elliott, Gann, Harmonic and VWAP as separate evidence."},
 {"id":"quant","name":"Quant Validation Specialist","role":"Backtests, holdout, walk-forward, costs, calibration and replay."},
 {"id":"macro","name":"Macro / Intermarket Specialist","role":"Rates, dollar, volatility, events and cross-asset relationships."},
 {"id":"risk","name":"Risk Specialist","role":"Exposure, drawdown, invalidation, scenario and risk limits."},
 {"id":"confluence","name":"Confluence Director","role":"Resolve agreement and disagreement without blindly averaging correlated signals."},
]
