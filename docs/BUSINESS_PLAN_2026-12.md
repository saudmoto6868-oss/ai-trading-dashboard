# Business plan, 2026-12 (draft for the owner)

Status: a proposal. Prices, the legal entity, payments, keys and publishing all need the owner's yes.
Rule for numbers: every number not taken from our own repo is an **estimate** or a **quoted list price**, with its
source and the date it was checked. List prices change often (promos, country, tax). Check the official page before
quoting any of them.

Inputs: `PROJECT_STATUS.md`, `docs/COMPETITOR_GAP_PLAN_2026-11-20.md`,
`docs/PLATFORM_COMPARISON_AND_CONTINUOUS_BACKTEST_2026-11-20.md`, `docs/THREE_PROJECTS_COMPARISON_2026-11-20.md`
(the three docs come in with PR #355), and one strategy question to Fable (2026-12-06). The prices below come from
web search (2026-12-06, standard mode).

## 1. Positioning: sell the workstation, not signals

**One line:** "The honest trading workstation: real order flow on crypto, gold, oil and indices, every school in
one chart, and a public record of what is proven and what is **not**. Arabic first."

Why not signals:
- Our own evidence says no detector or filter has passed the bar yet. `PROJECT_STATUS.md` row 1: "no filter passes
  the evidence bar". `THREE_PROJECTS_COMPARISON` / Capital Desk: no detector passes after real costs. Selling
  "winning signals" would be untrue.
- Paid signals carry the highest regulatory risk (section 7).
- The honesty itself is the product. The competitor docs say no rival shows walk-forward, IS/OOS, costs and
  "n < 30 = not evidence" next to a setup (`COMPETITOR_GAP_PLAN` section 2).

Do **not** claim "non-repaint" yet. `PLATFORM_COMPARISON` says signal freezing at bar close was not verified.

## 2. Where we stand against the big names

| Tool | What they sell | Quoted list price (monthly billing, USD) | Where we differ |
|---|---|---|---|
| TradingView | Charts, community, Pine, replay; footprint on higher plans | Essential ~14.95, Plus ~34.95, Premium ~69.95, Ultimate ~239.95 (tradingview.com/pricing via search, 2026-12-06; annual billing is lower) | We give free real-time order flow on crypto + Hyperliquid xyz (gold, oil, indices, FX, ~100 stocks), Arabic UI, and the evidence ledger. They win on community, breadth and replay. |
| TrendSpider | Auto trendlines/patterns, no-code backtests, AI "Sidekick" | Reported 82 / 137 / 183 / 321 (quantum-algo.com, snapshot 2026-11-25). Older list 89 / 149 / 197 / 447 (financialtechwiz.com). Sources disagree. | Our lab is stricter (costs, IS/OOS, pre-registration). We have no no-code builder. |
| Coinglass | Crypto derivatives data (OI, funding, liquidations) + API | API: Hobbyist 29, Professional 699 (coinglass.com/pricing, 2026-12-06). Its own app tiers were not checked. | We are a workstation over that kind of data, not a data vendor. Coinglass is crypto only; we also cover TradFi on Hyperliquid xyz. |
| Bookmap | Order-book heatmap (the reference) | Global 49, Global+ 99, Premium 199; market data extra (bookmap.com pages via search, 2026-12-06) | Our heatmap/DOM/footprint is free in the browser. Bookmap is deeper and has replay. |
| ATAS / Quantower | Footprint, DOM, market replay | **Not checked** (search returned no ATAS price) | Same class as Bookmap. |
| LuxAlgo / Flux Charts | Indicator subscriptions on TradingView, backtester inside indicators | Not checked this round | We show the backtest beside the signal from our own lab, not from a vendor. |

## 3. Our edge: built or half-built tools

Built (in the repo now):
1. **Signal ledger + weekly lab with costs** (`modules/signal_ledger.py`, `modules/ledger_page.py`, Strategy Ledger
   page 23, lab pages). This is the trust moat: forward-only, replayed, explained, ranked.
2. **Free real-time order flow**: footprint, delta / CVD, DOM, heatmap, own descriptive indicators
   (`modules/own_orderflow.py`, `modules/ws/21h_own_of.js`), real taker flow (`modules/taker_flow.py`).
3. **Many schools in one chart** (ICT/SMC, Wyckoff, Elliott, harmonic, Gann, BPR...) with lab keys.
4. **Arabic first**: `modules/i18n.py`, Academy page. Nothing similar exists in Arabic at this depth (an estimate
   from our own competitor docs, not measured).
5. **Local hooks**: Prop Firms tracker (page 10), Spot desk with EGP pricing (page 11).
6. **AI guide + live voice** (`modules/guide_ai.py`, Gemini, daily caps already exist).

Half-built, highest value to finish (`COMPETITOR_GAP_PLAN` section 3):
- Evidence beside each signal on the chart (n, avg R, t for that exact setup). Gap item 3.
- Bar / market replay (also proves anti-repaint). Gap item 2.
- One trade-review database (`research/trade_db`, `tools/mcp_6868`). Gap item 1, the owner's top ask.

## 4. Packaging for commercial export

- **Product shape:** keep the web app (no install). Streamlit hosting terms and limits for a paid multi-user product
  must be checked. A paid host may be needed (owner decision).
- **Accounts:** `modules/auth.py` exists and is OFF by owner rule until launch. A paid tier needs real per-user
  accounts (not one shared password), so this is a phase-2 build.
- **Entitlements seam:** one module decides what a tier can open. It stays fully open while `PAYWALL_ENABLED` is
  unset (phase 1, below).
- **Per-feed licence switch:** each data feed (OKX, Hyperliquid, Yahoo, Finnhub, Cboe) must be checked for
  commercial display. A paid tier must be able to turn a feed off (`docs/DATA_SOURCES_COMMERCIAL.md`, phase 1).
- **Code exposure:** the repo is public. A paywall means little while anyone can run the code. Going private, or
  picking a licence, is an owner decision.

## 5. Pricing tiers (all prices are ESTIMATES to test with real users)

Reasoning: stay well under TradingView Plus (~34.95) for the trader tier, because many users will keep TradingView
as well. Price Pro under Bookmap Global+ (~99), because we bundle order flow and evidence. MENA buying power is
lower, so a regional price is likely needed (estimate; test it).

| Tier | Price (estimate) | Contents |
|---|---|---|
| Free | 0 | Chart + crypto data, Academy, one watchlist, ledger **summary** (delayed), small AI daily cap |
| Trader | 10-20 USD / month | All asset classes, order flow / footprint / DOM, own order-flow indicators, all schools, alerts, Prop Firms, Spot desk |
| Pro | 30-50 USD / month | Full ledger + per-setup evidence, lab results, replay when built, higher AI + voice caps, exports |
| Founders | locked price, first N users (N = owner) | Pro at a locked price; funds the launch |

Annual billing: an estimated ~15-20% discount, in line with how TradingView and Bookmap show annual prices. EGP
pricing: later, after a payment provider is chosen.

## 6. Phased build list

**Phase 1: makes it sellable, needs no owner decision. All flags OFF, nothing changes for the live app.**
1. `modules/entitlements.py`: `tier()`, `can(feature)`. `PAYWALL_ENABLED` unset means everything stays open.
   Unit test. *(done in this round, own PR)*
2. AI guide guard: refuse personal buy/sell/size requests and add a short "educational, not advice" line.
   Unit test. *(done in this round, own PR)*
3. Legal drafts `docs/legal/` (Terms, Risk disclosure, Privacy), Arabic + English, marked **DRAFT, needs a lawyer**.
   Plus `docs/DATA_SOURCES_COMMERCIAL.md`: per feed, what to verify for commercial use. *(done in this round, own PR)*
4. Disclaimer line on the Setup Card and the Telegram alerts. *(Not done now: the Setup Card lives in
   `modules/ws/*`, which another session owns. Next round.)*
5. Verify signal freezing at bar close in the ledger, and add a test. This blocks any anti-repaint claim.
6. Arabic first-run tour (in `modules/ws/*`, after that session is done).
7. Per-feed kill flags in `market_cache.get_klines` (reads the data-source sheet).
8. Landing page copy and comparison table, using only claims we can verify.

**Phase 2: needs the owner's yes**
- Real per-user accounts, then turn the login gate on.
- Payment provider / merchant of record, prices, refund policy.
- Repo private + licence. Hosting choice.
- Paid data (CME etc.) and any API keys.

**Phase 3: product depth**
- Evidence beside each signal on the chart. Bar / market replay. One trade-review DB inside the app.

## 7. Risks: verify with a lawyer (these are not statements of law)

- **Egypt:** does FRA licensing apply to paid signals, to "plans" with entry / stop / target, or to analysis content?
- **Egypt:** does promoting crypto trading need central bank approval? This affects marketing and the Spot desk.
- **Gulf:** Saudi CMA, UAE SCA / VARA rules before advertising in each market.
- **Personal advice:** the AI guide and voice are the most likely route. Keep refusals (phase 1 item 2) and logs.
- **Performance claims:** publish only ledger numbers with n and costs. No win rates. "Not evidence" under n = 30.
- **Data licensing:** commercial display of Yahoo and exchange data. Yahoo is the first to check.
- **Payments, tax, consumer and privacy law** for user accounts and EGP vs USD billing.
- **Prop Firms tracker:** claim no affiliation with any firm.

## 8. Owner decisions (summary)
1. Prices and founders offer. 2. Payment provider. 3. Legal entity + lawyer. 4. Repo private / licence.
5. Hosting. 6. When the login gate goes on. 7. Whether Yahoo-fed symbols stay in paid tiers. 8. Marketing channels.

## Sources (checked 2026-12-06)
- TradingView pricing: https://www.tradingview.com/pricing/
- TrendSpider pricing: https://trendspider.com/pricing/ ; snapshot https://www.quantum-algo.com/best/trendspider-review/ ; older list https://www.financialtechwiz.com/post/trendspider-pricing/
- Coinglass API pricing: https://coinglass.com/pricing
- Bookmap plans: https://bookmap.com/en/packages-comparison-2
