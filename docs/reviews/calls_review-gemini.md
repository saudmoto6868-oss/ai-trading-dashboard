# calls_review - gemini

_Model opinion, not evidence. Verify every source._

### 1. What the Numbers Do and Do Not Show

* **What they do show:**
  * **Severe Right-Censoring (Timeouts):** 93 of 150 calls (62%) timed out. The 5-day horizon is fundamentally mismatched with the distance required to hit a 1.5R target derived from zig-zag leg lengths.
  * **Aggregate Noise:** The aggregate performance ($0.02R$, win rate 42.1%, 95% CI $[0.302, 0.550]$) is statistically indistinguishable from zero edge. The lower confidence bound is far below the 40% break-even threshold.
  * **Metric Distortions:** The reported win rates exclude timeouts ($24 / [24 + 33] = 42.1\%$), while Average R treats timeouts as $0R$ ($[24 \times 1.5 - 33 \times 1.0] / 150 = 0.02R$). This artificially inflates the apparent win rate while muting the true drag of unresolved positions.

* **What they do not show:**
  * **No Crypto Edge:** The $80\%$ win rate in Crypto is based on only 15 resolved trades (12 wins, 3 losses, 27 timeouts). This is statistically meaningless.
  * **No Class-Level Disqualifications:** Zero-win categories (Forex, Oil & Gas, Indices) have only 3 to 4 resolved outcomes each. They show insufficient data, not structural invalidity.
  * **No Symbol-Level Edge:** Symbols showing a 100% win rate (e.g., AAPL, ADA, BTC) have at most 2 to 4 resolved trades.

---

### 2. Risks of Reading Too Much into the Data

* **Cross-Sectional Correlation (Pseudo-Replication):** The 6–7 daily calls per asset occurred over roughly the same calendar window. Crypto pairs (BTC, ETH, SOL, ADA, XRP) moving together reflect 1–2 broad market beta events, not 12 independent statistical confirmations.
* **Multiple Comparisons / Selection Bias:** Evaluating 24 symbols and 6 asset classes over 6–7 observation days creates high likelihood of extreme outliers occurring by chance. Cherry-picking top symbols is textbook data dredging.
* **Macro Regime Dependence:** A short sample window captures only one market micro-regime (e.g., a strong trend in crypto, chop in equities). Performance will invert once volatility regimes shift.
* **Omission of Friction:** The theoretical break-even (40%) assumes zero friction. Factoring in bid-ask spreads, overnight financing (swap), borrow rates on shorts, and exchange commissions will push the true break-even win rate higher (typically 43%–46%), dragging aggregate Average R into negative territory.

---

### 3. Concrete Next Tests for the Lab

All tests must meet the global evidence gate: **$n \ge 100$ resolved trades, Student’s $t > 3.0$ on mean R, both chronological halves positive mean R, and net of realistic transaction costs/slippage.**

#### Test 1: Horizon Extension (Censoring Reduction)
* **Rule:** Maintain baseline entry, stop, and 1.5R target, but extend the time horizon from 5 bars to 15 bars to resolve at least 80% of calls via target or stop rather than timeout.
* **Evidence Gate:** $n \ge 100$, $t > 3.0$, both chronological halves positive, timeout rate $\le 20\%$, after costs.

#### Test 2: De-Correlated Single-Asset Crypto Baseline
* **Rule:** Run the baseline rule strictly on BTC-USDT or permit a maximum of 1 active crypto call at any time across the entire crypto basket to eliminate correlated duplicate wins.
* **Evidence Gate:** $n \ge 100$, $t > 3.0$, both chronological halves positive, net of 0.08% round-trip trading fee + 1 tick slippage.

#### Test 3: Volatility-Normalized Distance (ATR Stops)
* **Rule:** Replace the prior zig-zag leg start with an ATR-based stop ($1.5 \times \text{ATR}(14)$) and target at $2.25 \times \text{ATR}(14)$ (fixed 1.5R), keeping the 5-bar horizon to test if fixed-volatility bounds resolve the timeout problem.
* **Evidence Gate:** $n \ge 100$, $t > 3.0$, both chronological halves positive, timeout rate $\le 30\%$, after costs.

#### Test 4: Trend-Regime Filter
* **Rule:** Execute continuation calls only in the direction of the underlying 50-day Simple Moving Average (Long if $Close > SMA50$; Short if $Close < SMA50$).
* **Evidence Gate:** $n \ge 100$, $t > 3.0$, both chronological halves positive, after costs.

#### Test 5: Dynamic Timeout Valuation
* **Rule:** Maintain baseline rules, but mark timed-out calls strictly at market close on bar 5 (variable R) rather than treating them as uncounted in win-rate or $0R$ in expectancy.
* **Evidence Gate:** $n \ge 100$, $t > 3.0$ on net realized R, both chronological halves positive, after costs.
