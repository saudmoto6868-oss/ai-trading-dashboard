# Strategy lab - real candles (2026-12-04)

Symbols: HL:xyz:GOLD, HL:xyz:SILVER, HL:xyz:CL, HL:xyz:BRENTOIL, HL:xyz:EUR, HL:xyz:JPY, HL:xyz:GBP, HL:xyz:SP500, HL:xyz:XYZ100, BTC-USDT, ETH-USDT, SOL-USDT · timeframes: 1m, 15m, 1h, 4h, 1d · stop 1.5 ATR, target 1.5R, break-even win rate 40% · avg R has no costs; the net column takes 0.1R per trade off (planning estimate) · n < 30 = not evidence.

## Every detector on its own (all timeframes)

| rank | key | school | n | win % | avg R | net avg R | random win % | random avg R | edge |
|---|---|---|---|---|---|---|---|---|---|
| 1 | sma1040 | Trend (hedge fund) | 52 | 61.5 | 0.664 | 0.564 | 30.8 | -0.041 | YES |
| 2 | turtle55 | Trend (hedge fund) | 89 | 44.9 | 0.271 | 0.171 | 43.8 | 0.219 |  |
| 3 | rect | Chart patterns (range) | 33 | 45.5 | 0.172 | 0.072 | 39.4 | -0.015 |  |
| 4 | wavec | Elliott wave | 176 | 43.2 | 0.155 | 0.055 | 36.9 | -0.019 |  |
| 5 | dbl | Chart patterns (range) | 689 | 41.4 | 0.063 | -0.037 | 39.3 | 0.027 |  |
| 6 | ew_r2_d1 | Elliott wave | 582 | 38.8 | 0.056 | -0.044 | 38.3 | 0.055 |  |
| 7 | donch | Trend (hedge fund) | 2810 | 40.2 | 0.049 | -0.051 | 36.3 | -0.053 | YES |
| 8 | judas | Time (sessions) | 2894 | 41.0 | 0.047 | -0.053 | 39.5 | 0.023 |  |
| 9 | vwap | Trend (MA) | 7436 | 39.6 | 0.041 | -0.059 | 38.2 | 0.003 |  |
| 10 | tlbreak | Levels / breakouts | 2310 | 39.9 | 0.039 | -0.061 | 39.7 | 0.033 |  |
| 11 | fib | Fibonacci | 2344 | 39.2 | 0.031 | -0.069 | 37.6 | -0.014 |  |
| 12 | ob | SMC / ICT | 1487 | 38.7 | 0.024 | -0.076 | 40.3 | 0.054 |  |
| 13 | ohl_open | Levels / breakouts | 3187 | 39.2 | 0.023 | -0.077 | 38.0 | -0.001 |  |
| 14 | m2022 | SMC / ICT | 670 | 38.2 | 0.022 | -0.078 | 40.3 | 0.082 |  |
| 15 | ew_r2_d2 | Elliott wave | 329 | 37.7 | 0.022 | -0.078 | 34.7 | -0.023 |  |
| 16 | fvg | SMC / ICT | 3104 | 38.9 | 0.021 | -0.079 | 38.1 | -0.0 |  |
| 17 | liqline | Liquidity | 2783 | 39.2 | 0.018 | -0.082 | 38.7 | 0.013 |  |
| 18 | ema_stack | Trend (MA) | 5033 | 38.8 | 0.014 | -0.086 | 37.1 | -0.026 |  |
| 19 | ma_cross | Trend (MA) | 2772 | 38.9 | 0.014 | -0.086 | 39.1 | 0.024 |  |
| 20 | ew3 | Elliott wave | 1023 | 39.5 | 0.01 | -0.09 | 37.4 | -0.036 |  |
| 21 | po3 | Time (sessions) | 120 | 37.5 | -0.003 | -0.103 | 41.7 | 0.101 |  |
| 22 | breakout | Levels / breakouts | 1103 | 38.3 | -0.004 | -0.104 | 39.1 | 0.015 |  |
| 23 | ote | Fibonacci | 810 | 38.1 | -0.006 | -0.106 | 37.8 | -0.019 |  |
| 24 | ew5 | Elliott wave | 218 | 37.2 | -0.01 | -0.11 | 38.5 | 0.056 |  |
| 25 | rsi_div | Momentum / divergence | 1152 | 36.9 | -0.01 | -0.11 | 39.1 | 0.026 |  |
| 26 | cisd | SMC / ICT | 1022 | 37.4 | -0.014 | -0.114 | 40.2 | 0.055 |  |
| 27 | smt | Intermarket (SMT) | 1690 | 37.6 | -0.016 | -0.116 | 39.1 | 0.018 |  |
| 28 | ew_r2_v | Elliott wave | 881 | 36.3 | -0.019 | -0.119 | 38.4 | 0.031 |  |
| 29 | macd_div | Momentum / divergence | 1407 | 36.6 | -0.029 | -0.129 | 37.4 | -0.019 |  |
| 30 | ew_r3_d1 | Elliott wave | 279 | 34.1 | -0.029 | -0.129 | 32.3 | -0.067 |  |
| 31 | abc | Elliott wave | 129 | 34.9 | -0.031 | -0.131 | 38.0 | 0.028 |  |
| 32 | zombie | Liquidity | 892 | 37.3 | -0.034 | -0.134 | 36.7 | -0.04 |  |
| 33 | msb_ob | SMC / ICT | 1902 | 36.9 | -0.035 | -0.135 | 36.8 | -0.038 |  |
| 34 | ohl_break | Levels / breakouts | 856 | 37.3 | -0.038 | -0.138 | 40.0 | 0.033 |  |
| 35 | sess_amd | Time (sessions) | 494 | 36.8 | -0.042 | -0.142 | 36.6 | -0.048 |  |
| 36 | harm_abcd_tight | Harmonic: AB=CD | 33 | 36.4 | -0.042 | -0.142 | 33.3 | -0.167 |  |
| 37 | level | Levels / breakouts | 4831 | 36.8 | -0.043 | -0.143 | 37.6 | -0.023 |  |
| 38 | harm_abcd | Harmonic: AB=CD | 98 | 35.7 | -0.053 | -0.153 | 33.7 | -0.121 |  |
| 39 | pa_engulf | Price action | 327 | 36.7 | -0.063 | -0.163 | 36.4 | -0.066 |  |
| 40 | harm_vol_abcd | Harmonic: Abcd (vol swings) | 82 | 34.1 | -0.069 | -0.169 | 41.5 | 0.118 |  |
| 41 | ew_r3_v | Elliott wave | 385 | 33.5 | -0.072 | -0.172 | 34.3 | -0.065 |  |
| 42 | sweep | Liquidity | 3722 | 34.9 | -0.073 | -0.173 | 36.7 | -0.032 |  |
| 43 | wyck | Wyckoff | 189 | 32.8 | -0.076 | -0.176 | 33.9 | -0.057 |  |
| 44 | pa_inside | Price action | 350 | 35.4 | -0.083 | -0.183 | 35.1 | -0.082 |  |
| 45 | ew_r3_d2 | Elliott wave | 131 | 31.3 | -0.086 | -0.186 | 34.4 | -0.03 |  |
| 46 | unicorn | SMC / ICT | 434 | 34.6 | -0.088 | -0.188 | 38.5 | 0.015 |  |
| 47 | crt | Liquidity | 1001 | 34.0 | -0.096 | -0.196 | 35.6 | -0.059 |  |
| 48 | pa_star | Price action | 53 | 32.1 | -0.12 | -0.22 | 43.4 | 0.163 |  |
| 49 | breaker | SMC / ICT | 372 | 32.5 | -0.121 | -0.221 | 34.7 | -0.069 |  |
| 50 | pa_pin | Price action | 324 | 32.7 | -0.125 | -0.225 | 35.8 | -0.028 |  |
| 51 | orb | Time (sessions) | 177 | 33.3 | -0.154 | -0.254 | 34.5 | -0.126 |  |
| 52 | kzs | Time (sessions) | 43 | 27.9 | -0.177 | -0.277 | 39.5 | -0.012 |  |
| 53 | harm_crab_tight | Harmonic: Crab | 1 | 100.0 | 1.5 | 1.4 | 0.0 | -1.0 |  |
| 54 | harm_gartley_tight | Harmonic: Gartley | 1 | 100.0 | 1.5 | 1.4 | 0.0 | -1.0 |  |
| 55 | harm_deepcrab | Harmonic: Deep Crab | 1 | 100.0 | 1.5 | 1.4 | 0.0 | -1.0 |  |
| 56 | harm_vol_fiveo_tight | Harmonic: Fiveo (vol swings) | 4 | 75.0 | 1.278 | 1.178 | 50.0 | 0.25 |  |
| 57 | harm_vol_butterfly_tight | Harmonic: Butterfly (vol swings) | 3 | 66.7 | 0.667 | 0.567 | 33.3 | -0.167 |  |
| 58 | harm_vol_fiveo | Harmonic: Fiveo (vol swings) | 11 | 54.5 | 0.546 | 0.446 | 36.4 | -0.091 |  |
| 59 | harm_cypher_tight | Harmonic: Cypher | 5 | 60.0 | 0.5 | 0.4 | 20.0 | -0.5 |  |
| 60 | harm_vol_cypher | Harmonic: Cypher (vol swings) | 14 | 57.1 | 0.429 | 0.329 | 42.9 | 0.071 |  |
| 61 | harm_vol_deepcrab | Harmonic: Deepcrab (vol swings) | 7 | 42.9 | 0.398 | 0.298 | 28.6 | 0.265 |  |
| 62 | harm_fiveo_tight | Harmonic: 5-0 | 3 | 33.3 | 0.371 | 0.271 | 33.3 | -0.167 |  |
| 63 | harm_vol_gartley | Harmonic: Gartley (vol swings) | 10 | 50.0 | 0.355 | 0.255 | 20.0 | -0.395 |  |
| 64 | harm_vol_butterfly | Harmonic: Butterfly (vol swings) | 15 | 46.7 | 0.321 | 0.221 | 46.7 | 0.203 |  |
| 65 | harm_vol_crab | Harmonic: Crab (vol swings) | 4 | 50.0 | 0.25 | 0.15 | 25.0 | -0.375 |  |
| 66 | harm_crab | Harmonic: Crab | 4 | 50.0 | 0.25 | 0.15 | 0.0 | -1.0 |  |
| 67 | harm_butterfly_tight | Harmonic: Butterfly | 2 | 50.0 | 0.25 | 0.15 | 50.0 | 0.25 |  |
| 68 | harm_gartley | Harmonic: Gartley | 12 | 33.3 | 0.066 | -0.034 | 8.3 | -0.682 |  |
| 69 | harm_butterfly | Harmonic: Butterfly | 15 | 40.0 | 0.036 | -0.064 | 33.3 | -0.131 |  |
| 70 | harm_vol_abcd_tight | Harmonic: Abcd (vol swings) | 21 | 33.3 | -0.015 | -0.115 | 33.3 | 0.006 |  |
| 71 | harm_cypher | Harmonic: Cypher | 16 | 37.5 | -0.062 | -0.162 | 25.0 | -0.375 |  |
| 72 | harm_vol_shark_tight | Harmonic: Shark (vol swings) | 13 | 30.8 | -0.149 | -0.249 | 61.5 | 0.611 |  |
| 73 | harm_shark | Harmonic: Shark | 16 | 31.2 | -0.153 | -0.253 | 43.8 | 0.153 |  |
| 74 | harm_bat_tight | Harmonic: Bat | 3 | 33.3 | -0.167 | -0.267 | 66.7 | 0.667 |  |
| 75 | harm_vol_threedrives | Harmonic: Threedrives (vol swings) | 9 | 33.3 | -0.167 | -0.267 | 33.3 | 0.048 |  |
| 76 | harm_vol_cypher_tight | Harmonic: Cypher (vol swings) | 3 | 33.3 | -0.167 | -0.267 | 33.3 | -0.167 |  |
| 77 | harm_fiveo | Harmonic: 5-0 | 9 | 22.2 | -0.222 | -0.322 | 44.4 | 0.111 |  |
| 78 | harm_bat | Harmonic: Bat | 7 | 28.6 | -0.286 | -0.386 | 57.1 | 0.429 |  |
| 79 | harm_threedrives | Harmonic: Three Drives | 8 | 25.0 | -0.375 | -0.475 | 25.0 | -0.134 |  |
| 80 | harm_vol_shark | Harmonic: Shark (vol swings) | 19 | 21.1 | -0.418 | -0.518 | 52.6 | 0.365 |  |
| 81 | harm_vol_threedrives_tight | Harmonic: Threedrives (vol swings) | 5 | 20.0 | -0.5 | -0.6 | 20.0 | -0.114 |  |
| 82 | harm_shark_tight | Harmonic: Shark | 8 | 12.5 | -0.555 | -0.655 | 12.5 | -0.57 |  |
| 83 | harm_threedrives_tight | Harmonic: Three Drives | 6 | 16.7 | -0.583 | -0.683 | 0.0 | -0.679 |  |
| 84 | harm_vol_bat | Harmonic: Bat (vol swings) | 6 | 16.7 | -0.583 | -0.683 | 33.3 | 0.224 |  |
| 85 | harm_vol_crab_tight | Harmonic: Crab (vol swings) | 1 | 0.0 | -1.0 | -1.1 | 0.0 | -1.0 |  |
| 86 | harm_vol_altbat | Harmonic: Altbat (vol swings) | 2 | 0.0 | -1.0 | -1.1 | 50.0 | 0.25 |  |
| 87 | harm_vol_bat_tight | Harmonic: Bat (vol swings) | 2 | 0.0 | -1.0 | -1.1 | 50.0 | 0.25 |  |

## Stop study: where should the stop sit? (same entries, target fixed at 2.25 ATR, results in ATR, cost 0.15 ATR)

| group | stop | n | target hit % | stopped % | avg ATR | net ATR | mirror avg ATR | t (net vs 0) |
|---|---|---|---|---|---|---|---|---|
| all | 1.0 ATR | 65576 | 30.6 | 67.4 | 0.026 | -0.124 | 0.047 | -21.27 |
| all | 1.5 ATR | 65576 | 38.2 | 57.9 | 0.003 | -0.147 | 0.015 | -20.83 |
| all | 2.0 ATR | 65576 | 43.8 | 50.1 | -0.009 | -0.159 | -0.0 | -19.77 |
| all | 2.5 ATR | 65576 | 47.8 | 43.8 | -0.026 | -0.176 | -0.014 | -19.75 |
| all | 3.0 ATR | 65576 | 50.6 | 38.6 | -0.052 | -0.202 | -0.05 | -20.79 |
| 1m | 1.0 ATR | 12555 | 33.7 | 65.7 | 0.103 | -0.047 | 0.098 | -3.45 |
| 1m | 1.5 ATR | 12555 | 41.3 | 57.7 | 0.064 | -0.086 | 0.045 | -5.22 |
| 1m | 2.0 ATR | 12555 | 46.8 | 51.7 | 0.02 | -0.13 | -0.012 | -6.89 |
| 1m | 2.5 ATR | 12555 | 51.6 | 46.0 | 0.008 | -0.142 | -0.058 | -6.79 |
| 1m | 3.0 ATR | 12555 | 55.3 | 41.5 | -0.011 | -0.161 | -0.133 | -7.01 |
| 15m | 1.0 ATR | 18067 | 31.4 | 67.6 | 0.035 | -0.115 | 0.089 | -10.24 |
| 15m | 1.5 ATR | 18067 | 39.0 | 59.1 | -0.002 | -0.152 | 0.04 | -11.22 |
| 15m | 2.0 ATR | 18067 | 45.0 | 52.0 | -0.023 | -0.173 | 0.018 | -11.12 |
| 15m | 2.5 ATR | 18067 | 49.3 | 46.5 | -0.055 | -0.205 | 0.004 | -11.78 |
| 15m | 3.0 ATR | 18067 | 52.7 | 41.7 | -0.082 | -0.232 | -0.033 | -12.22 |
| 1h | 1.0 ATR | 17515 | 30.0 | 67.4 | 0.017 | -0.133 | 0.004 | -11.87 |
| 1h | 1.5 ATR | 17515 | 37.8 | 57.4 | 0.003 | -0.147 | -0.014 | -10.81 |
| 1h | 2.0 ATR | 17515 | 43.8 | 49.5 | 0.005 | -0.145 | -0.007 | -9.34 |
| 1h | 2.5 ATR | 17515 | 47.8 | 43.4 | -0.017 | -0.167 | -0.012 | -9.70 |
| 1h | 3.0 ATR | 17515 | 50.4 | 39.0 | -0.061 | -0.211 | -0.042 | -11.23 |
| 4h | 1.0 ATR | 13611 | 28.0 | 69.8 | -0.053 | -0.203 | 0.029 | -16.18 |
| 4h | 1.5 ATR | 13611 | 35.6 | 59.2 | -0.069 | -0.219 | 0.015 | -14.34 |
| 4h | 2.0 ATR | 13611 | 40.6 | 49.7 | -0.065 | -0.215 | 0.028 | -12.37 |
| 4h | 2.5 ATR | 13611 | 44.2 | 42.0 | -0.064 | -0.214 | 0.028 | -11.19 |
| 4h | 3.0 ATR | 13611 | 46.4 | 34.7 | -0.066 | -0.216 | 0.018 | -10.54 |
| 1d | 1.0 ATR | 3828 | 29.0 | 64.1 | 0.048 | -0.102 | -0.058 | -4.30 |
| 1d | 1.5 ATR | 3828 | 35.5 | 50.6 | 0.081 | -0.069 | -0.065 | -2.45 |
| 1d | 2.0 ATR | 3828 | 38.8 | 40.0 | 0.093 | -0.057 | -0.117 | -1.84 |
| 1d | 2.5 ATR | 3828 | 41.0 | 32.4 | 0.087 | -0.063 | -0.12 | -1.89 |
| 1d | 3.0 ATR | 3828 | 41.9 | 27.0 | 0.048 | -0.102 | -0.149 | -2.86 |

| group | question | n | value |
|---|---|---|---|
| all | stopped at 1.5 ATR, target reached later | 48223 | 31.5 % reached it later (mirror direction 31.9 %); 73.5 % of all trades were stopped |
| all | MAE of trades that reached the target (ATR) | 40655 | p50 1.02 · p75 2.31 · p90 4.48 |
| 1m | stopped at 1.5 ATR, target reached later | 9545 | 35.8 % reached it later (mirror direction 33.5 %); 76.0 % of all trades were stopped |
| 1m | MAE of trades that reached the target (ATR) | 8667 | p50 1.04 · p75 2.52 · p90 4.67 |
| 15m | stopped at 1.5 ATR, target reached later | 14182 | 35.8 % reached it later (mirror direction 36.4 %); 78.5 % of all trades were stopped |
| 15m | MAE of trades that reached the target (ATR) | 12249 | p50 1.15 · p75 2.71 · p90 5.63 |
| 1h | stopped at 1.5 ATR, target reached later | 13050 | 32.4 % reached it later (mirror direction 34.9 %); 74.5 % of all trades were stopped |
| 1h | MAE of trades that reached the target (ATR) | 10955 | p50 1.07 · p75 2.39 · p90 4.48 |
| 4h | stopped at 1.5 ATR, target reached later | 9339 | 23.5 % reached it later (mirror direction 23.7 %); 68.6 % of all trades were stopped |
| 4h | MAE of trades that reached the target (ATR) | 7121 | p50 0.91 · p75 1.83 · p90 3.2 |
| 1d | stopped at 1.5 ATR, target reached later | 2107 | 13.4 % reached it later (mirror direction 11.9 %); 55.0 % of all trades were stopped |
| 1d | MAE of trades that reached the target (ATR) | 1663 | p50 0.71 · p75 1.24 · p90 2.01 |

Reading: a stop that is never reached only helps if the AVERAGE (net ATR) goes up, not just the target-hit share; compare with the mirror column (the opposite direction on the same bars).


## Pre-registered tests (signals after the freeze date only; docs/PREREG_2026-11-01.md)

| hypothesis | n | win % | avg R | net avg R | t vs random | net 1st half (n) | net 2nd half (n) | PASS |
|---|---|---|---|---|---|---|---|---|
| H1 sess_amd + loc | 144 | 34.0 | -0.12 | -0.22 | -0.13 | -0.208 (72) | -0.232 (72) |  |
| H2 ohl_open + Late 20-24 | 365 | 41.1 | 0.06 | -0.04 | +0.31 | -0.101 (182) | 0.02 (183) |  |

Gate: n >= 100, t > 3.0, net > 0 overall and in both time halves. Under n = 100 it is not evidence, whatever the numbers say.


## Schools of analysis (all their detectors pooled)

| rank | school | n | avg R |
|---|---|---|---|
| 1 | Harmonic: Deep Crab | 1 | 1.5 |
| 2 | Harmonic: Fiveo (vol swings) | 15 | 0.741 |
| 3 | Harmonic: Crab | 5 | 0.5 |
| 4 | Harmonic: Deepcrab (vol swings) | 7 | 0.398 |
| 5 | Harmonic: Butterfly (vol swings) | 18 | 0.379 |
| 6 | Harmonic: Gartley (vol swings) | 10 | 0.355 |
| 7 | Harmonic: Cypher (vol swings) | 17 | 0.324 |
| 8 | Harmonic: Gartley | 13 | 0.176 |
| 9 | Harmonic: Cypher | 21 | 0.072 |
| 10 | Chart patterns (range) | 722 | 0.068 |
| 11 | Trend (hedge fund) | 2951 | 0.067 |
| 12 | Harmonic: Butterfly | 17 | 0.061 |
| 13 | Trend (MA) | 15241 | 0.027 |
| 14 | Fibonacci | 3154 | 0.021 |
| 15 | Time (sessions) | 3728 | 0.021 |
| 16 | Elliott wave | 4133 | 0.002 |
| 17 | Harmonic: Crab (vol swings) | 5 | 0.0 |
| 18 | SMC / ICT | 8991 | -0.005 |
| 19 | Levels / breakouts | 12287 | -0.007 |
| 20 | Intermarket (SMT) | 1690 | -0.016 |
| 21 | Momentum / divergence | 2559 | -0.02 |
| 22 | Liquidity | 8398 | -0.041 |
| 23 | Harmonic: AB=CD | 131 | -0.05 |
| 24 | Harmonic: Abcd (vol swings) | 103 | -0.058 |
| 25 | Harmonic: 5-0 | 12 | -0.074 |
| 26 | Wyckoff | 189 | -0.076 |
| 27 | Price action | 1054 | -0.092 |
| 28 | Harmonic: Bat | 10 | -0.25 |
| 29 | Harmonic: Threedrives (vol swings) | 14 | -0.286 |
| 30 | Harmonic: Shark | 24 | -0.287 |
| 31 | Harmonic: Shark (vol swings) | 32 | -0.309 |
| 32 | Harmonic: Three Drives | 14 | -0.464 |
| 33 | Harmonic: Bat (vol swings) | 8 | -0.687 |
| 34 | Harmonic: Altbat (vol swings) | 2 | -1.0 |

## Best timeframe per detector (n >= 30)

| key | tf | n | win % | avg R | net avg R |
|---|---|---|---|---|---|
| abc | 15m | 43 | 23.3 | -0.381 | -0.481 |
| breaker | 4h | 104 | 35.6 | -0.003 | -0.103 |
| breakout | 1d | 54 | 48.1 | 0.312 | 0.212 |
| cisd | 4h | 207 | 42.5 | 0.139 | 0.039 |
| crt | 15m | 378 | 37.0 | -0.039 | -0.139 |
| dbl | 1h | 155 | 45.8 | 0.165 | 0.065 |
| donch | 1m | 541 | 43.6 | 0.104 | 0.004 |
| ema_stack | 1m | 1028 | 44.6 | 0.13 | 0.03 |
| ew3 | 1d | 64 | 39.1 | 0.069 | -0.031 |
| ew5 | 1m | 44 | 47.7 | 0.193 | 0.093 |
| ew_r2_d1 | 1h | 175 | 48.0 | 0.251 | 0.151 |
| ew_r2_d2 | 1h | 69 | 49.3 | 0.258 | 0.158 |
| ew_r2_v | 1m | 145 | 40.7 | 0.034 | -0.066 |
| ew_r3_d1 | 15m | 58 | 51.7 | 0.296 | 0.196 |
| ew_r3_d2 | 1d | 30 | 40.0 | 0.25 | 0.15 |
| ew_r3_v | 1d | 32 | 37.5 | 0.209 | 0.109 |
| fib | 1m | 429 | 42.7 | 0.076 | -0.024 |
| fvg | 1d | 125 | 39.2 | 0.146 | 0.046 |
| harm_abcd | 4h | 31 | 41.9 | 0.174 | 0.074 |
| judas | 1m | 987 | 43.6 | 0.097 | -0.003 |
| level | 1m | 1172 | 39.6 | 0.001 | -0.099 |
| liqline | 1d | 159 | 39.6 | 0.212 | 0.112 |
| m2022 | 1d | 82 | 48.8 | 0.376 | 0.276 |
| ma_cross | 1d | 136 | 47.1 | 0.309 | 0.209 |
| macd_div | 1d | 75 | 48.0 | 0.318 | 0.218 |
| msb_ob | 1m | 341 | 42.5 | 0.071 | -0.029 |
| ob | 1m | 214 | 44.9 | 0.124 | 0.024 |
| ohl_break | 1d | 47 | 48.9 | 0.298 | 0.198 |
| ohl_open | 1h | 852 | 40.6 | 0.063 | -0.037 |
| orb | 15m | 171 | 33.9 | -0.139 | -0.239 |
| ote | 4h | 155 | 42.6 | 0.134 | 0.034 |
| pa_engulf | 1m | 42 | 38.1 | -0.048 | -0.148 |
| pa_inside | 15m | 94 | 40.4 | 0.011 | -0.089 |
| pa_pin | 1h | 104 | 37.5 | 0.025 | -0.075 |
| po3 | 15m | 54 | 38.9 | 0.008 | -0.092 |
| rsi_div | 15m | 325 | 42.8 | 0.095 | -0.005 |
| sess_amd | 1h | 246 | 43.5 | 0.139 | 0.039 |
| sma1040 | 1d | 52 | 61.5 | 0.664 | 0.564 |
| smt | 15m | 414 | 42.3 | 0.066 | -0.034 |
| sweep | 1m | 561 | 39.2 | -0.015 | -0.115 |
| tlbreak | 1d | 154 | 37.7 | 0.103 | 0.003 |
| turtle55 | 1d | 89 | 44.9 | 0.271 | 0.171 |
| unicorn | 1m | 65 | 47.7 | 0.223 | 0.123 |
| vwap | 1m | 1392 | 46.7 | 0.177 | 0.077 |
| wavec | 1h | 51 | 54.9 | 0.391 | 0.291 |
| wyck | 4h | 54 | 44.4 | 0.201 | 0.101 |
| zombie | 1d | 55 | 43.6 | 0.239 | 0.139 |

## Long vs short

| key | long n | long avg R | short n | short avg R |
|---|---|---|---|---|
| *ALL* | 0 | None | 0 | None |
| abc | 69 | -0.204 | 60 | 0.168 |
| breaker | 183 | -0.317 | 189 | 0.069 |
| breakout | 494 | -0.11 | 609 | 0.083 |
| cisd | 557 | -0.062 | 465 | 0.043 |
| crt | 502 | -0.162 | 499 | -0.03 |
| dbl | 310 | 0.027 | 379 | 0.093 |
| donch | 1173 | -0.053 | 1637 | 0.122 |
| ema_stack | 2256 | -0.088 | 2777 | 0.097 |
| ew3 | 482 | -0.155 | 541 | 0.156 |
| ew5 | 93 | -0.198 | 125 | 0.13 |
| ew_r2_d1 | 229 | -0.123 | 353 | 0.172 |
| ew_r2_d2 | 149 | -0.149 | 180 | 0.163 |
| ew_r2_v | 410 | -0.134 | 471 | 0.081 |
| ew_r3_d1 | 120 | -0.177 | 159 | 0.083 |
| ew_r3_d2 | 50 | -0.322 | 81 | 0.06 |
| ew_r3_v | 174 | -0.211 | 211 | 0.043 |
| fib | 1123 | -0.068 | 1221 | 0.121 |
| fvg | 1641 | -0.07 | 1463 | 0.123 |
| harm_abcd | 50 | -0.093 | 48 | -0.01 |
| harm_abcd_tight | 13 | -0.107 | 20 | 0.0 |
| harm_bat | 6 | -0.583 | 1 | 1.5 |
| harm_bat_tight | 2 | -1.0 | 1 | 1.5 |
| harm_butterfly | 10 | 0.054 | 5 | 0.0 |
| harm_butterfly_tight | 2 | 0.25 | 0 | None |
| harm_crab | 3 | 0.667 | 1 | -1.0 |
| harm_crab_tight | 1 | 1.5 | 0 | None |
| harm_cypher | 6 | -1.0 | 10 | 0.5 |
| harm_cypher_tight | 1 | -1.0 | 4 | 0.875 |
| harm_deepcrab | 1 | 1.5 | 0 | None |
| harm_fiveo | 6 | -0.249 | 3 | -0.167 |
| harm_fiveo_tight | 1 | 0.613 | 2 | 0.25 |
| harm_gartley | 5 | -0.5 | 7 | 0.47 |
| harm_gartley_tight | 0 | None | 1 | 1.5 |
| harm_shark | 9 | 0.111 | 7 | -0.492 |
| harm_shark_tight | 4 | -0.375 | 4 | -0.736 |
| harm_threedrives | 6 | -0.167 | 2 | -1.0 |
| harm_threedrives_tight | 5 | -0.5 | 1 | -1.0 |
| harm_vol_abcd | 44 | -0.115 | 38 | -0.015 |
| harm_vol_abcd_tight | 6 | 0.069 | 15 | -0.048 |
| harm_vol_altbat | 0 | None | 2 | -1.0 |
| harm_vol_bat | 4 | -1.0 | 2 | 0.25 |
| harm_vol_bat_tight | 2 | -1.0 | 0 | None |
| harm_vol_butterfly | 8 | 0.227 | 7 | 0.429 |
| harm_vol_butterfly_tight | 1 | 1.5 | 2 | 0.25 |
| harm_vol_crab | 3 | -0.167 | 1 | 1.5 |
| harm_vol_crab_tight | 1 | -1.0 | 0 | None |
| harm_vol_cypher | 6 | 0.25 | 8 | 0.562 |
| harm_vol_cypher_tight | 1 | -1.0 | 2 | 0.25 |
| harm_vol_deepcrab | 5 | 0.414 | 2 | 0.356 |
| harm_vol_fiveo | 5 | 0.401 | 6 | 0.667 |
| harm_vol_fiveo_tight | 1 | 0.613 | 3 | 1.5 |
| harm_vol_gartley | 4 | -0.375 | 6 | 0.842 |
| harm_vol_shark | 12 | -0.375 | 7 | -0.492 |
| harm_vol_shark_tight | 7 | 0.071 | 6 | -0.407 |
| harm_vol_threedrives | 4 | -0.375 | 5 | 0.0 |
| harm_vol_threedrives_tight | 4 | -0.375 | 1 | -1.0 |
| judas | 1347 | -0.076 | 1547 | 0.154 |
| kzs | 21 | -0.167 | 22 | -0.187 |
| level | 3151 | -0.118 | 1680 | 0.099 |
| liqline | 1276 | -0.083 | 1507 | 0.103 |
| m2022 | 315 | -0.064 | 355 | 0.098 |
| ma_cross | 1433 | -0.045 | 1339 | 0.077 |
| macd_div | 797 | -0.081 | 610 | 0.039 |
| msb_ob | 978 | -0.152 | 924 | 0.088 |
| ob | 688 | -0.215 | 799 | 0.23 |
| ohl_break | 411 | -0.097 | 445 | 0.016 |
| ohl_open | 1515 | -0.082 | 1672 | 0.117 |
| orb | 84 | -0.289 | 93 | -0.032 |
| ote | 385 | -0.17 | 425 | 0.142 |
| pa_engulf | 169 | -0.151 | 158 | 0.031 |
| pa_inside | 170 | -0.178 | 180 | 0.008 |
| pa_pin | 191 | -0.222 | 133 | 0.014 |
| pa_star | 33 | -0.47 | 20 | 0.456 |
| po3 | 72 | -0.035 | 48 | 0.046 |
| rect | 17 | -0.048 | 16 | 0.406 |
| rsi_div | 611 | -0.106 | 541 | 0.097 |
| sess_amd | 267 | -0.153 | 227 | 0.089 |
| sma1040 | 24 | 0.782 | 28 | 0.562 |
| smt | 834 | -0.143 | 856 | 0.109 |
| sweep | 2125 | -0.145 | 1597 | 0.022 |
| tlbreak | 1146 | -0.099 | 1164 | 0.174 |
| turtle55 | 39 | 0.119 | 50 | 0.39 |
| unicorn | 221 | -0.232 | 213 | 0.061 |
| vwap | 3461 | -0.069 | 3975 | 0.137 |
| wavec | 92 | -0.134 | 84 | 0.472 |
| wyck | 110 | -0.134 | 79 | 0.004 |
| zombie | 451 | -0.079 | 441 | 0.011 |

## Trend filter: signal WITH vs AGAINST the 100-bar trend (time-series momentum)

| key | with n | with win % | with avg R | against n | against win % | against avg R |
|---|---|---|---|---|---|---|
| *ALL* | 38786 | 38.9 | 0.021 | 26568 | 37.2 | -0.025 |
| abc | 40 | 30.0 | -0.067 | 89 | 37.1 | -0.015 |
| breaker | 184 | 36.4 | -0.031 | 188 | 28.7 | -0.208 |
| breakout | 782 | 38.9 | 0.008 | 317 | 37.5 | -0.02 |
| cisd | 363 | 39.1 | 0.035 | 656 | 36.6 | -0.037 |
| crt | 373 | 34.0 | -0.103 | 627 | 34.0 | -0.09 |
| dbl | 427 | 42.6 | 0.086 | 262 | 39.3 | 0.025 |
| donch | 2475 | 40.1 | 0.048 | 327 | 41.3 | 0.068 |
| ema_stack | 4156 | 38.0 | -0.004 | 863 | 42.8 | 0.106 |
| ew3 | 635 | 40.9 | 0.051 | 382 | 36.9 | -0.062 |
| ew5 | 176 | 39.8 | 0.059 | 42 | 26.2 | -0.299 |
| ew_r2_d1 | 342 | 38.3 | 0.039 | 240 | 39.6 | 0.08 |
| ew_r2_d2 | 171 | 38.0 | 0.041 | 158 | 37.3 | 0.001 |
| ew_r2_v | 535 | 38.9 | 0.027 | 345 | 32.5 | -0.087 |
| ew_r3_d1 | 236 | 33.9 | -0.033 | 43 | 34.9 | -0.007 |
| ew_r3_d2 | 112 | 28.6 | -0.132 | 19 | 47.4 | 0.184 |
| ew_r3_v | 342 | 32.5 | -0.093 | 43 | 41.9 | 0.097 |
| fib | 1206 | 41.2 | 0.076 | 1130 | 37.1 | -0.02 |
| fvg | 1772 | 40.1 | 0.059 | 1313 | 37.3 | -0.031 |
| harm_abcd | 37 | 37.8 | -0.054 | 61 | 34.4 | -0.052 |
| harm_abcd_tight | 11 | 27.3 | -0.318 | 22 | 40.9 | 0.096 |
| harm_bat | 3 | 0.0 | -1.0 | 4 | 50.0 | 0.25 |
| harm_bat_tight | 2 | 0.0 | -1.0 | 1 | 100.0 | 1.5 |
| harm_butterfly | 5 | 80.0 | 1.0 | 10 | 20.0 | -0.446 |
| harm_butterfly_tight | 1 | 100.0 | 1.5 | 1 | 0.0 | -1.0 |
| harm_crab | 0 | None | None | 4 | 50.0 | 0.25 |
| harm_crab_tight | 0 | None | None | 1 | 100.0 | 1.5 |
| harm_cypher | 6 | 16.7 | -0.583 | 10 | 50.0 | 0.25 |
| harm_cypher_tight | 3 | 33.3 | -0.167 | 2 | 100.0 | 1.5 |
| harm_deepcrab | 1 | 100.0 | 1.5 | 0 | None | None |
| harm_fiveo | 7 | 28.6 | -0.055 | 2 | 0.0 | -0.805 |
| harm_fiveo_tight | 3 | 33.3 | 0.371 | 0 | None | None |
| harm_gartley | 7 | 42.9 | 0.32 | 5 | 20.0 | -0.29 |
| harm_gartley_tight | 0 | None | None | 1 | 100.0 | 1.5 |
| harm_shark | 8 | 12.5 | -0.555 | 8 | 50.0 | 0.25 |
| harm_shark_tight | 5 | 0.0 | -0.789 | 3 | 33.3 | -0.167 |
| harm_threedrives | 4 | 25.0 | -0.375 | 4 | 25.0 | -0.375 |
| harm_threedrives_tight | 4 | 25.0 | -0.375 | 2 | 0.0 | -1.0 |
| harm_vol_abcd | 28 | 46.4 | 0.224 | 54 | 27.8 | -0.22 |
| harm_vol_abcd_tight | 6 | 33.3 | 0.13 | 15 | 33.3 | -0.073 |
| harm_vol_altbat | 0 | None | None | 2 | 0.0 | -1.0 |
| harm_vol_bat | 3 | 0.0 | -1.0 | 3 | 33.3 | -0.167 |
| harm_vol_bat_tight | 1 | 0.0 | -1.0 | 1 | 0.0 | -1.0 |
| harm_vol_butterfly | 3 | 66.7 | 0.667 | 12 | 41.7 | 0.235 |
| harm_vol_butterfly_tight | 1 | 100.0 | 1.5 | 2 | 50.0 | 0.25 |
| harm_vol_crab | 0 | None | None | 4 | 50.0 | 0.25 |
| harm_vol_crab_tight | 0 | None | None | 1 | 0.0 | -1.0 |
| harm_vol_cypher | 7 | 28.6 | -0.286 | 7 | 85.7 | 1.143 |
| harm_vol_cypher_tight | 2 | 0.0 | -1.0 | 1 | 100.0 | 1.5 |
| harm_vol_deepcrab | 1 | 100.0 | 1.5 | 6 | 33.3 | 0.214 |
| harm_vol_fiveo | 7 | 57.1 | 0.659 | 4 | 50.0 | 0.348 |
| harm_vol_fiveo_tight | 3 | 66.7 | 1.204 | 1 | 100.0 | 1.5 |
| harm_vol_gartley | 7 | 42.9 | 0.071 | 3 | 66.7 | 1.017 |
| harm_vol_shark | 4 | 25.0 | -0.111 | 15 | 20.0 | -0.5 |
| harm_vol_shark_tight | 3 | 33.3 | 0.186 | 10 | 30.0 | -0.25 |
| harm_vol_threedrives | 3 | 33.3 | -0.167 | 6 | 33.3 | -0.167 |
| harm_vol_threedrives_tight | 3 | 33.3 | -0.167 | 2 | 0.0 | -1.0 |
| judas | 1990 | 42.4 | 0.079 | 891 | 38.2 | -0.019 |
| kzs | 11 | 18.2 | -0.186 | 32 | 31.2 | -0.174 |
| level | 2256 | 37.4 | -0.034 | 2554 | 36.3 | -0.052 |
| liqline | 1632 | 40.7 | 0.057 | 1141 | 37.0 | -0.037 |
| m2022 | 390 | 37.7 | 0.013 | 277 | 39.4 | 0.045 |
| ma_cross | 1637 | 39.4 | 0.031 | 1119 | 38.0 | -0.012 |
| macd_div | 220 | 35.9 | -0.017 | 1184 | 36.7 | -0.031 |
| msb_ob | 955 | 37.7 | -0.008 | 936 | 35.9 | -0.065 |
| ob | 795 | 35.7 | -0.037 | 684 | 42.1 | 0.093 |
| ohl_break | 557 | 37.3 | -0.039 | 297 | 37.4 | -0.03 |
| ohl_open | 1768 | 39.8 | 0.032 | 1413 | 38.4 | 0.01 |
| orb | 99 | 34.3 | -0.141 | 76 | 32.9 | -0.149 |
| ote | 374 | 41.4 | 0.069 | 433 | 35.3 | -0.07 |
| pa_engulf | 160 | 32.5 | -0.162 | 167 | 40.7 | 0.031 |
| pa_inside | 220 | 39.5 | 0.008 | 129 | 28.7 | -0.23 |
| pa_pin | 131 | 35.1 | -0.056 | 193 | 31.1 | -0.173 |
| pa_star | 14 | 28.6 | -0.286 | 39 | 33.3 | -0.061 |
| po3 | 50 | 38.0 | 0.049 | 70 | 37.1 | -0.04 |
| rect | 29 | 48.3 | 0.248 | 4 | 25.0 | -0.375 |
| rsi_div | 258 | 39.5 | 0.074 | 892 | 36.1 | -0.036 |
| sess_amd | 190 | 42.1 | 0.083 | 301 | 33.6 | -0.119 |
| sma1040 | 18 | 55.6 | 0.466 | 34 | 64.7 | 0.768 |
| smt | 846 | 35.5 | -0.055 | 842 | 39.8 | 0.023 |
| sweep | 1603 | 36.1 | -0.038 | 2110 | 34.0 | -0.099 |
| tlbreak | 1073 | 41.4 | 0.068 | 1226 | 38.6 | 0.013 |
| turtle55 | 67 | 41.8 | 0.212 | 22 | 54.5 | 0.45 |
| unicorn | 229 | 40.6 | 0.051 | 204 | 27.9 | -0.24 |
| vwap | 6091 | 39.4 | 0.035 | 1318 | 40.7 | 0.063 |
| wavec | 49 | 53.1 | 0.468 | 126 | 38.9 | 0.023 |
| wyck | 79 | 34.2 | -0.066 | 110 | 31.8 | -0.083 |
| zombie | 479 | 38.4 | -0.005 | 410 | 36.3 | -0.061 |

## Time of day (UTC session, intraday bars) and weekday - every detector pooled

| when | n | win % | avg R |
|---|---|---|---|
| Fri | 13993 | 37.1 | 0.035 |
| Mon | 7870 | 37.4 | -0.047 |
| Sat | 6593 | 36.7 | -0.056 |
| Sun | 7445 | 36.9 | -0.055 |
| Thu | 13976 | 39.4 | 0.032 |
| Tue | 7823 | 40.6 | 0.036 |
| Wed | 7876 | 39.0 | 0.007 |
| Asia 00-07 | 17230 | 40.0 | 0.03 |
| Late 20-24 | 12439 | 36.4 | -0.05 |
| London 07-12 | 11102 | 40.6 | 0.036 |
| New York 12-20 | 20977 | 37.1 | -0.018 |

## Chain grades (docs/PIPELINE.md): every detector signal tagged with 5 context layers - htf trend, location (discount/premium), volume, volatility regime, session

Gate for a grade to count: n >= 100, t > 3 vs random direction, avg R > 0 in BOTH halves (first half = in-sample, second half = out-of-sample).

| group | n | win % | avg R | random avg R | t | 1st half n | 1st half avg R | 2nd half n | 2nd half avg R | passes gate |
|---|---|---|---|---|---|---|---|---|---|---|
| all signals | 65576 | 38.2 | 0.002 | -0.005 | +1.11 | 28202 | 0.001 | 37374 | 0.002 |  |
| grade A+++ | 524 | 40.3 | 0.079 | -0.033 | +1.68 | 221 | 0.039 | 303 | 0.108 |  |
| grade A+ | 9217 | 36.7 | -0.011 | -0.0 | -0.65 | 4028 | 0.002 | 5189 | -0.021 |  |
| grade A | 20872 | 37.7 | -0.003 | -0.028 | +2.38 | 9213 | -0.014 | 11659 | 0.006 |  |
| grade B | 22363 | 38.9 | 0.015 | 0.02 | -0.49 | 9374 | 0.006 | 12989 | 0.021 |  |
| grade C | 12600 | 38.9 | -0.007 | -0.012 | +0.37 | 5366 | 0.018 | 7234 | -0.026 |  |
| layer htf | 38786 | 38.9 | 0.021 | -0.018 | +4.81 | 16751 | 0.025 | 22035 | 0.017 | YES |
| layer loc | 14765 | 34.9 | -0.077 | 0.011 | -6.86 | 6427 | -0.096 | 8338 | -0.062 |  |
| layer vol | 20692 | 38.3 | -0.0 | -0.013 | +1.18 | 8737 | -0.012 | 11955 | 0.009 |  |
| layer reg | 47643 | 37.7 | 0.004 | -0.005 | +1.24 | 19411 | 0.003 | 28232 | 0.005 |  |
| layer time | 35907 | 38.0 | 0.006 | -0.003 | +1.13 | 16961 | 0.006 | 18946 | 0.007 |  |
| no htf | 26790 | 37.2 | -0.025 | 0.014 | -4.00 | 11451 | -0.033 | 15339 | -0.019 |  |
| no loc | 50811 | 39.2 | 0.025 | -0.009 | +4.90 | 21775 | 0.03 | 29036 | 0.021 | YES |
| no vol | 44884 | 38.2 | 0.003 | -0.001 | +0.54 | 19465 | 0.007 | 25419 | -0.001 |  |
| no reg | 17933 | 39.6 | -0.004 | -0.005 | +0.11 | 8791 | -0.003 | 9142 | -0.005 |  |
| no time | 29669 | 38.5 | -0.003 | -0.007 | +0.40 | 11241 | -0.005 | 18428 | -0.002 |  |
| no loc / sma1040 | 47 | 63.8 | 0.722 | 0.031 | +3.29 | 15 | 1.0 | 32 | 0.592 |  |
| grade A / wavec | 39 | 56.4 | 0.56 | 0.268 | +1.12 | 16 | 0.719 | 23 | 0.45 |  |
| grade B / harm_abcd | 32 | 53.1 | 0.378 | -0.062 | +1.37 | 16 | 0.35 | 16 | 0.406 |  |
| no loc / turtle55 | 89 | 44.9 | 0.271 | 0.219 | +0.33 | 32 | 0.192 | 57 | 0.315 |  |
| grade A / turtle55 | 39 | 46.2 | 0.219 | 0.545 | -1.38 | 15 | 0.385 | 24 | 0.115 |  |
| grade C / ew_r2_d2 | 35 | 45.7 | 0.198 | 0.126 | +0.27 | 16 | 0.562 | 19 | -0.109 |  |
| grade B / wavec | 64 | 45.3 | 0.191 | 0.051 | +0.66 | 27 | 0.023 | 37 | 0.314 |  |
| grade A+ / ew_r3_d1 | 35 | 42.9 | 0.186 | -0.138 | +1.25 | 17 | 0.319 | 18 | 0.061 |  |
| no loc / wavec | 122 | 44.3 | 0.185 | -0.017 | +1.40 | 43 | 0.282 | 79 | 0.132 |  |
| no loc / rect | 33 | 45.5 | 0.172 | -0.015 | +0.57 | 17 | 0.029 | 16 | 0.324 |  |
| grade A+ / fvg | 257 | 42.4 | 0.155 | 0.075 | +0.85 | 107 | 0.346 | 150 | 0.02 |  |
| grade C / ote | 138 | 44.9 | 0.146 | -0.016 | +1.30 | 53 | 0.047 | 85 | 0.208 |  |
| grade A / wyck | 66 | 43.9 | 0.145 | -0.07 | +1.04 | 28 | 0.107 | 38 | 0.172 |  |
| grade A+++ / vwap | 30 | 43.3 | 0.144 | 0.144 | +0.00 | 13 | -0.231 | 17 | 0.43 |  |
| grade C / dbl | 146 | 44.5 | 0.137 | 0.087 | +0.38 | 66 | 0.076 | 80 | 0.188 |  |

## Conflicts (pointing opposite ways on the same bar)

| a | b | together | opposite | % |
|---|---|---|---|---|
| sweep | vwap | 6641 | 4110 | 61.9 |
| level | vwap | 7910 | 4010 | 50.7 |
| ema_stack | sweep | 3508 | 2650 | 75.5 |
| ema_stack | level | 3889 | 2162 | 55.6 |
| macd_div | vwap | 2126 | 1753 | 82.5 |
| fvg | vwap | 4473 | 1729 | 38.7 |
| ohl_open | vwap | 4135 | 1649 | 39.9 |
| judas | level | 3018 | 1609 | 53.3 |
| level | sweep | 3601 | 1489 | 41.3 |
| fib | vwap | 3010 | 1479 | 49.1 |
| msb_ob | vwap | 2734 | 1438 | 52.6 |
| rsi_div | vwap | 1752 | 1391 | 79.4 |
| tlbreak | vwap | 2721 | 1357 | 49.9 |
| liqline | vwap | 3684 | 1347 | 36.6 |
| judas | sweep | 2173 | 1345 | 61.9 |
| ma_cross | sweep | 2020 | 1311 | 64.9 |
| fvg | level | 3005 | 1308 | 43.5 |
| judas | vwap | 4863 | 1303 | 26.8 |
| level | ma_cross | 2418 | 1291 | 53.4 |
| ma_cross | vwap | 4129 | 1250 | 30.3 |
| ob | vwap | 2325 | 1220 | 52.5 |
| smt | vwap | 2695 | 1197 | 44.4 |
| level | ohl_open | 2238 | 1165 | 52.1 |
| fvg | sweep | 1717 | 1020 | 59.4 |
| ohl_open | sweep | 1924 | 996 | 51.8 |

## Confluence: more agreeing families = better?

| agreeing families | n | win % | avg R |
|---|---|---|---|
| 1 families | 34 | 35.3 | -0.036 |
| 2 families | 407 | 38.3 | 0.019 |
| 2 families (with opposition) | 1287 | 39.3 | 0.044 |
| 3 families | 1112 | 36.6 | -0.023 |
| 3 families (with opposition) | 4689 | 38.9 | 0.016 |
| 4+ families | 987 | 37.0 | -0.04 |
| 4+ families (with opposition) | 4404 | 40.8 | 0.063 |

## Gann time cycles: another swing pivot within +-2 bars of pivot + 30/45/60/90/120/144/180 bars vs ordinary offsets

| tf | Gann hit % | Gann tries | ordinary hit % | ordinary tries | difference (sigma) |
|---|---|---|---|---|---|
| 1m | 82.3 | 26087 | 82.2 | 360479 | +0.3 |
| 1m shapes 120/180/240/360 deg | 79.4 | 11167 | 79.4 | 11206 | -0.1 |
| 15m | 66.0 | 20764 | 65.3 | 288289 | +2.1 |
| 15m shapes 120/180/240/360 deg | 63.9 | 10615 | 64.4 | 10581 | -1.0 |
| 1h | 57.5 | 15954 | 57.5 | 220756 | +0.1 |
| 1h shapes 120/180/240/360 deg | 56.2 | 8766 | 56.4 | 8762 | -0.4 |
| 4h | 56.1 | 12082 | 57.3 | 166825 | -2.7 |
| 4h shapes 120/180/240/360 deg | 56.8 | 6820 | 56.5 | 6828 | +0.5 |
| 1d | 55.2 | 3291 | 55.5 | 44305 | -0.3 |
| 1d shapes 120/180/240/360 deg | 57.1 | 2082 | 56.4 | 2091 | +0.6 |

Rough sigma (overlapping tries). Above +3 on several timeframes would be evidence for Gann timing; around 0 = ordinary offsets. Random-walk self-tests: fixed counts -1.2; shapes (control = same points with the cycle length of another swing) +0.4 to +2.5 over 4 seeds, so only > +3 on several timeframes counts.

## Gann zone trades OUT OF SAMPLE (walk-forward: grid refitted on everything before each 10 % slice of the last half, traded only in that slice; Workspace rule incl. time stop)

| tf | trades | win % | avg R | random-direction avg R | difference (t) |
|---|---|---|---|---|---|
| 15m | 97 | 19.6 | -0.146 | +0.014 | -0.62 |
| 1d | 54 | 37.0 | -0.034 | +0.243 | -1.15 |
| 1h | 104 | 24.0 | -0.114 | -0.339 | +0.98 |
| 4h | 99 | 35.4 | +0.177 | +0.199 | -0.10 |

Random-walk self-test (walk-forward, 6 x 5000 bars): +0.07R vs random -0.02R, t +0.65 (198 trades) - so only t > +3 with n >= 100 on several timeframes counts as evidence. No costs.

## Gann astro: lunar phase (daily bars, all symbols pooled; Dichev & Janes 2001 found new-moon days about twice the full-moon days)

| window | days | mean daily return % |
|---|---|---|
| 15 days around new moon | 2380 | -0.116 |
| 15 days around full moon | 2448 | 0.026 |

Difference t = -1.78 (|t| > 2 would be a hint, > 3 evidence; overlapping symbols are correlated, so this is generous).

## Exit variants on the SAME entries (RR and break-even stop)

Which target / exit gives the best expectancy. Break-even break = win rate needed = 1/(1+RR). t = mean R vs 0 (paired across the same entries, roughly). Only the totals below are for the whole pool; per-detector rows are in the JSON.

Costs: 0.1R per trade assumed (net column = avg R - costs). Costs are a planning estimate, not measured.

| exit | n | win % | avg R | net avg R (after costs) | total R | t |
|---|---|---|---|---|---|---|
| rr1.0 | 65576 | 49.2 | -0.014 | -0.114 | -939.3 | -3.70 |
| rr1.5 | 65576 | 40.6 | 0.002 | -0.098 | 129.8 | +0.42 |
| rr2.0 | 65576 | 35.7 | 0.026 | -0.074 | 1701.4 | +4.80 |
| rr3.0 | 65576 | 30.2 | 0.052 | -0.048 | 3395.2 | +8.00 |
| rr1.5_be | 65576 | 34.7 | 0.004 | -0.096 | 269.7 | +0.94 |
| rr2.0_be | 65576 | 27.9 | 0.027 | -0.073 | 1739.0 | +5.48 |
| rr1.5_h16 | 65576 | 42.1 | 0.0 | -0.1 | 32.8 | +0.11 |
| rr2.0_h16 | 65576 | 39.0 | 0.015 | -0.085 | 962.8 | +2.99 |
| pt_1.5_3 | 65576 | 49.2 | 0.036 | -0.064 | 2389.8 | +7.99 |
| pt_1.0_3 | 65576 | 49.2 | 0.025 | -0.075 | 1609.0 | +5.76 |
| pt_1.5_5 | 65576 | 49.2 | 0.05 | -0.05 | 3309.8 | +10.72 |
| trail_only | 65576 | 49.2 | 0.091 | -0.009 | 5993.5 | +16.83 |

## Exit variant x timeframe x trend (is the htf sign flip caused by the exit? docs/PREREG_2026-11-01.md)

Same entries, every detector pooled. If 'with' stays below 'against' on 1h / 1m under every exit, the exit is not the cause.

| tf | exit | with n | with avg R | with t | against n | against avg R | against t |
|---|---|---|---|---|---|---|---|
| 15m | rr1.0 | 10654 | -0.026 | -2.68 | 7328 | -0.013 | -1.13 |
| 15m | rr1.5 | 10654 | 0.006 | +0.50 | 7328 | -0.01 | -0.72 |
| 15m | rr2.0 | 10654 | 0.027 | +2.02 | 7328 | 0.016 | +0.97 |
| 15m | rr3.0 | 10654 | 0.04 | +2.44 | 7328 | 0.028 | +1.43 |
| 15m | rr1.5_be | 10654 | -0.001 | -0.10 | 7328 | 0.001 | +0.05 |
| 15m | rr2.0_be | 10654 | 0.011 | +0.93 | 7328 | 0.037 | +2.52 |
| 15m | rr1.5_h16 | 10654 | -0.007 | -0.66 | 7328 | -0.014 | -1.06 |
| 15m | rr2.0_h16 | 10654 | -0.0 | -0.03 | 7328 | -0.001 | -0.08 |
| 15m | pt_1.5_3 | 10654 | 0.016 | +1.39 | 7328 | 0.045 | +3.29 |
| 15m | pt_1.0_3 | 10654 | 0.003 | +0.29 | 7328 | 0.032 | +2.47 |
| 15m | pt_1.5_5 | 10654 | 0.03 | +2.60 | 7328 | 0.06 | +4.18 |
| 15m | trail_only | 10654 | 0.06 | +4.56 | 7328 | 0.105 | +6.38 |
| 1d | rr1.0 | 2256 | -0.035 | -1.73 | 1572 | 0.12 | +4.91 |
| 1d | rr1.5 | 2256 | -0.028 | -1.17 | 1572 | 0.172 | +5.80 |
| 1d | rr2.0 | 2256 | -0.037 | -1.38 | 1572 | 0.229 | +6.82 |
| 1d | rr3.0 | 2256 | 0.008 | +0.27 | 1572 | 0.33 | +8.25 |
| 1d | rr1.5_be | 2256 | -0.054 | -2.41 | 1572 | 0.137 | +4.96 |
| 1d | rr2.0_be | 2256 | -0.052 | -2.15 | 1572 | 0.199 | +6.38 |
| 1d | rr1.5_h16 | 2256 | -0.013 | -0.57 | 1572 | 0.166 | +5.75 |
| 1d | rr2.0_h16 | 2256 | -0.001 | -0.05 | 1572 | 0.216 | +6.67 |
| 1d | pt_1.5_3 | 2256 | -0.037 | -1.63 | 1572 | 0.186 | +6.34 |
| 1d | pt_1.0_3 | 2256 | -0.03 | -1.37 | 1572 | 0.174 | +6.37 |
| 1d | pt_1.5_5 | 2256 | -0.039 | -1.69 | 1572 | 0.198 | +6.57 |
| 1d | trail_only | 2256 | -0.027 | -1.07 | 1572 | 0.252 | +7.20 |
| 1h | rr1.0 | 10084 | 0.0 | +0.02 | 7392 | -0.007 | -0.57 |
| 1h | rr1.5 | 10084 | -0.004 | -0.33 | 7392 | 0.013 | +0.91 |
| 1h | rr2.0 | 10084 | 0.008 | +0.61 | 7392 | 0.032 | +2.00 |
| 1h | rr3.0 | 10084 | 0.031 | +1.89 | 7392 | 0.037 | +1.93 |
| 1h | rr1.5_be | 10084 | -0.005 | -0.44 | 7392 | 0.009 | +0.69 |
| 1h | rr2.0_be | 10084 | 0.006 | +0.48 | 7392 | 0.035 | +2.40 |
| 1h | rr1.5_h16 | 10084 | 0.003 | +0.31 | 7392 | 0.016 | +1.24 |
| 1h | rr2.0_h16 | 10084 | 0.007 | +0.57 | 7392 | 0.034 | +2.32 |
| 1h | pt_1.5_3 | 10084 | 0.017 | +1.54 | 7392 | 0.032 | +2.42 |
| 1h | pt_1.0_3 | 10084 | 0.018 | +1.70 | 7392 | 0.023 | +1.86 |
| 1h | pt_1.5_5 | 10084 | 0.026 | +2.25 | 7392 | 0.037 | +2.73 |
| 1h | trail_only | 10084 | 0.053 | +4.05 | 7392 | 0.063 | +4.10 |
| 1m | rr1.0 | 7752 | 0.053 | +4.68 | 4711 | -0.11 | -7.59 |
| 1m | rr1.5 | 7752 | 0.135 | +9.59 | 4711 | -0.112 | -6.45 |
| 1m | rr2.0 | 7752 | 0.211 | +12.72 | 4711 | -0.081 | -4.02 |
| 1m | rr3.0 | 7752 | 0.271 | +13.14 | 4711 | -0.005 | -0.20 |
| 1m | rr1.5_be | 7752 | 0.134 | +10.10 | 4711 | -0.082 | -5.01 |
| 1m | rr2.0_be | 7752 | 0.196 | +12.99 | 4711 | -0.063 | -3.52 |
| 1m | rr1.5_h16 | 7752 | 0.103 | +7.65 | 4711 | -0.087 | -5.23 |
| 1m | rr2.0_h16 | 7752 | 0.154 | +10.10 | 4711 | -0.07 | -3.78 |
| 1m | pt_1.5_3 | 7752 | 0.202 | +14.01 | 4711 | -0.028 | -1.59 |
| 1m | pt_1.0_3 | 7752 | 0.162 | +12.19 | 4711 | -0.045 | -2.76 |
| 1m | pt_1.5_5 | 7752 | 0.241 | +15.70 | 4711 | 0.004 | +0.24 |
| 1m | trail_only | 7752 | 0.349 | +18.58 | 4711 | 0.084 | +3.73 |
| 4h | rr1.0 | 8040 | -0.031 | -2.76 | 5565 | -0.047 | -3.56 |
| 4h | rr1.5 | 8040 | -0.026 | -1.95 | 5565 | -0.074 | -4.71 |
| 4h | rr2.0 | 8040 | 0.003 | +0.20 | 5565 | -0.103 | -5.88 |
| 4h | rr3.0 | 8040 | 0.047 | +2.66 | 5565 | -0.15 | -7.66 |
| 4h | rr1.5_be | 8040 | -0.019 | -1.50 | 5565 | -0.059 | -4.05 |
| 4h | rr2.0_be | 8040 | 0.004 | +0.31 | 5565 | -0.073 | -4.65 |
| 4h | rr1.5_h16 | 8040 | -0.024 | -1.97 | 5565 | -0.064 | -4.33 |
| 4h | rr2.0_h16 | 8040 | -0.009 | -0.67 | 5565 | -0.086 | -5.36 |
| 4h | pt_1.5_3 | 8040 | 0.014 | +1.11 | 5565 | -0.054 | -3.68 |
| 4h | pt_1.0_3 | 8040 | 0.003 | +0.26 | 5565 | -0.054 | -3.88 |
| 4h | pt_1.5_5 | 8040 | 0.019 | +1.46 | 5565 | -0.051 | -3.40 |
| 4h | trail_only | 8040 | 0.046 | +3.16 | 5565 | -0.053 | -3.30 |
