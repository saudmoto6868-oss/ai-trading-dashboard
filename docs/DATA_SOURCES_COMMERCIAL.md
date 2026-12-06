# Data sources: commercial-use checklist (2026-12-06)

Business plan phase 1, item 3. **No feed has been checked yet** for paid / commercial display. Each row says what to
read and what to decide. Until a row is confirmed, treat that feed as "personal use only".

| Feed | Used for (code) | What to verify (official terms) | Status |
|---|---|---|---|
| OKX public REST / WS | crypto candles, book, trades (`okx()` in the Workspace, `market_cache`, `taker_flow.py`) | OKX API terms: display of public market data inside a paid product; attribution; rate limits | not checked |
| Hyperliquid (xyz dex) | gold, silver, oil, indices, FX, stocks, 24/7 (`hl_feed.py`, `hlOkx`) | Hyperliquid docs / terms on API data use and redistribution | not checked |
| Yahoo Finance (unofficial chart JSON) | `Y:` symbols (`yfOkx`, server Yahoo) | Yahoo terms generally restrict commercial use of this endpoint: **first to check; likely remove from paid tiers** | not checked |
| Finnhub WS / REST | extra FX (`FH:*`), news | Finnhub plan terms: the free plan may be personal-use only | not checked |
| Cboe delayed options JSON | US options page | Cboe terms for delayed data display | not checked |
| FRED / Currents / Coinversa | macro, news, Hyperliquid analytics | each provider's terms + key licence | not checked |

Next step (phase 1, item 7): one kill flag per feed in `market_cache.get_klines`, so a paid tier can drop a feed that
fails this check.
