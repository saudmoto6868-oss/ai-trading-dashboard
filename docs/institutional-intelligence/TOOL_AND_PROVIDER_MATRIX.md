# Tool, School and Provider Matrix

This matrix distinguishes what is already in the XPiX repository from candidates discussed for Institutional Intelligence. “Existing” means source code is present; it does not imply live-provider verification, complete historical coverage, or commercial redistribution rights.

## A. Schools and current coverage

| School | Existing XPiX coverage | Gap / next option |
|---|---|---|
| Order Flow | Workspace DOM, Time & Sales, Footprint views; own_orderflow.py calculations | Connect normalized executed trades; add replay, CVD/Delta validation and historical footprint |
| Liquidity / Microstructure | OKX / Hyperliquid book views and heatmap-like displays | Full incremental L2, sequence recovery, cross-venue book, event-level pull/stack |
| Volume Profile / Auction | Approximate candle-based profile in Order Flow Desk; profile notes in flow manual | True trade-volume profile, TPO, composite and developing POC |
| Options / Dealer Positioning | Deribit BTC/ETH chain + DVOL; Cboe delayed parser; GEX estimator | Verified US options data, IV surface, historical GEX and licensed options flow |
| ICT / SMC | Existing FVG / structure / pattern tooling | Shared definitions, closed-bar contracts, independent validation |
| VWAP / Execution | Existing chart studies and execution context | Anchored VWAP, benchmark slippage, TWAP/VWAP analytics |
| Quant / Statistics | Strategy Lab, backtests, holdout and risk components | Shared experiment protocol, walk-forward and model calibration |
| Macro / Intermarket | FRED, CMC, macro regime and intermarket modules | Release revisions, cross-asset event alignment and coverage labels |
| Positioning / Sentiment | Crypto funding, OI and liquidation context | COT and validated cross-market positioning |
| Elliott / Gann / Harmonic | Existing engines, shapes and pattern alerts | Publish their evidence separately; test repaint/lookahead and OOS performance |
| Portfolio / Risk | Desk risk, journal, limits and Strategy Ledger | Unified exposures, scenarios, attribution and correlation clusters |

## B. Existing provider comparison

| Provider | In repository | Actual scope / limitation | Decision |
|---|---|---|---|
| OKX | Connected in Workspace | Existing public browser feeds; inspect channel-specific history and book semantics | Reuse first |
| Hyperliquid | Connected in Workspace | Public data; current book sampling must not be described as every order event | Reuse first |
| Deribit | options_desk.py | Public BTC/ETH option summary + daily DVOL; no broad US options coverage | Reuse first |
| Cboe delayed JSON | cboe_options.py | Undocumented endpoint, about 15-minute delayed; mock-tested, not verified live from build sandbox | Experimental only |
| Unusual Whales | options_flow.py | Paid API key; live schema/API not verified in current project | Do not present as connected |
| FRED | fred_feed.py | Macro time series; API key required; release date/revision semantics matter | Reuse first |
| CoinMarketCap | Existing integration | Broad crypto market context, not trade-by-trade or L2 | Reuse for context |
| Yahoo / yfinance | Existing reference/history usage | Unofficial; not institutional realtime or guaranteed service | Research fallback only |

## C. New public / limited providers

| Candidate | Free access | Useful data | Limit / decision |
|---|---|---|---|
| Binance public market data | Public endpoints | Trades, depth, klines, WebSocket spot/futures | High priority after rate-limit, sequence and regional checks |
| Coinbase Exchange | Default public tier | Trades, Level 2, ticker | Default WebSocket subscription limits; enhanced limits are paid |
| Bybit / Kraken / Gate / Bitget | Public endpoints vary | Trades, depth, derivatives context | Add one by one; validate schema and sequence recovery |
| CCXT | Open-source library | REST normalization across many exchanges | Not itself a data provider; WebSocket Pro and exchange terms are separate |
| Alpaca Basic | Free, limited | IEX equities; indicative options feed | Not full consolidated US tape or OPRA |
| Twelve Data | Limited free quota | Equities, FX and crypto bars/quotes | Not L2 or institutional options; commercial display terms need review |
| CoinGecko / DefiLlama / GeckoTerminal | Public or quota-limited APIs | Crypto market, protocol and on-chain context | Context only; not exchange trade tape |
| ECB / World Bank / IMF / OECD / EIA / US Treasury | Public data services vary | FX reference, macro, energy, rates and economic series | Use for macro context; check API keys, update cadence and terms per source |
| CFTC COT | Public reports | Futures positioning by report category | Weekly, delayed and classification-dependent; not intraday flow |
| CME / CQG / Rithmic / dxFeed | Generally licensed | ES/NQ/GC/CL futures and depth | Required route for reliable institutional futures coverage; budget separately |

## D. Presentation benchmarks

- Bookmap: benchmark for liquidity heatmap, depth events and replay; commercial, do not embed.
- Sierra Chart: benchmark for Numbers Bars, depth, TPO and replay; commercial.
- Quantower: benchmark for modular multi-panel workspace, DOM and cluster charts; commercial/plan-dependent.
- GoCharting: benchmark for footprint, profiles and options views; commercial/plan-dependent.
- TradingView: chart UX benchmark; distinguish proprietary platform from its separate Lightweight Charts library.
- OpenAlgo Charts: candidate chart component; Apache-2.0, supports Footprint, Volume Profile, TPO, CVD and DOM. Its upstream README states Footprint needs trade-by-trade bid/ask data and is live-session-only without a recorder.
- tradoor terminal: broad open-source terminal reference; AGPL-3.0, multi-exchange DOM/Footprint/TPO/liquidations/replay/backtest. Study architecture; no direct copy without AGPL review.
- Flowdepth: Rust desktop reference; GPL-3.0-or-later, Footprint/L2 heatmap/DOM/VP/CVD/Deribit GEX. Study architecture; strong copyleft review required.
- Order Flow Screener: useful crypto/FX reference for footprint, CVD, L2, OI, funding, liquidations and replay; verify exact license and dependency terms before reuse.

## E. Data source rules

1. Free API access does not grant rights to redistribute exchange data.
2. Delayed data must be visibly marked delayed.
3. A public REST snapshot cannot be called a real-time event feed.
4. GEX is an estimate; public OI does not reveal dealer inventory sign.
5. A candle-volume approximation must not be labelled true footprint or trade-level VP.
6. Provider health, freshness, coverage and entitlement are shown per widget.


## F. Options-data route comparison

| Route | What we can get | Main limitation | Role |
|---|---|---|---|
| Deribit public (existing) | BTC/ETH option summaries, OI, volume, mark IV, DVOL history | Crypto options only; current adapter is summary-oriented | Keep as first free options source |
| Cboe delayed endpoint (existing) | US option chain fields parsed by current adapter | Undocumented JSON path, delayed, not live-verified, terms not established | Experimental fallback only |
| Alpaca Basic | US equities IEX; options indicative feed | IEX is not the full consolidated tape; indicative options are not OPRA | Useful for prototyping, not institutional options flow |
| Tradier | Potential option chain / quotes depending on account and plan | Confirm brokerage/account requirements, OPRA entitlement, delay, historical coverage and redistribution | Evaluate against a documented plan |
| Massive / Polygon | US equity and options datasets depending on plan | Paid tiers and exchange entitlements; validate exact historical/realtime fields | Paid candidate |
| Unusual Whales | Options flow, prints and GEX views | Paid API; current XPiX client not live-verified; prints do not prove opening/closing intent | Existing code, gated |
| ORATS / ThetaData / Cboe LiveVol | Specialist options history, Greeks, volatility analytics | Commercial licensing and methodology differences | Compare only if options becomes a core requirement |
| CME / dxFeed / CQG / Rithmic | Futures and depth feeds | Commercial exchange/vendor licensing | Required budget route for serious ES/NQ/GC/CL institutional data |

## G. Official provider references

- Binance public market streams: https://developers.binance.info/en/docs/catalog/core-trading-spot-trading/api/ws-streams/~
- Coinbase Exchange WebSocket feeds: https://help.coinbase.com/en/developer-platform/websocket-feeds/exchange
- Coinbase market-data connection limits: https://help.coinbase.com/en/exchange/managing-my-account/market-data-connections
- Deribit API documentation: https://docs.deribit.com/
- Alpaca market-data plan comparison: https://docs.alpaca.markets/us/v1.1/docs/about-market-data-api
- Twelve Data pricing and usage license: https://twelvedata.com/pricing
- FRED API key requirements: https://fred.stlouisfed.org/docs/api/fred/v2/api_key.html
- CFTC Commitments of Traders reports: https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm

### Verified free-tier details that affect architecture

- Binance public market streams expose public trade, book and ticker streams without a trading credential; sequence handling and depth reconstruction still belong in our adapter.
- Coinbase Exchange provides Level 2 and matches channels, but its default WebSocket subscription allowance is limited; higher limits are paid.
- Alpaca Basic is free but equity coverage is IEX only and options coverage is indicative, not OPRA. It is not a full consolidated US equity/options feed.
- Twelve Data Basic is free for personal/internal use with 8 API credits per minute, 800 per day and 8 trial WebSocket credits. The provider explicitly says customer-facing or public display requires a business plan; Basic is not licensed for commercial use.
- FRED web-service calls require an API key even though the service is free.
- Deribit public options summaries and DVOL are the existing practical crypto-options baseline; do not extrapolate them to SPX/ES options.
