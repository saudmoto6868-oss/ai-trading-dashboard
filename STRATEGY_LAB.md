# Strategy lab - real candles (2026-12-04)

Symbols: HL:xyz:GOLD, HL:xyz:SILVER, HL:xyz:CL, HL:xyz:BRENTOIL, HL:xyz:EUR, HL:xyz:JPY, HL:xyz:GBP, HL:xyz:SP500, HL:xyz:XYZ100, BTC-USDT, ETH-USDT, SOL-USDT · timeframes: 1m, 15m, 1h, 4h, 1d · stop 1.5 ATR, target 1.5R, break-even win rate 40% · avg R has no costs; the net column takes 0.1R per trade off (planning estimate) · n < 30 = not evidence.

## Every detector on its own (all timeframes)

| rank | key | school | n | win % | avg R | net avg R | random win % | random avg R | edge |
|---|---|---|---|---|---|---|---|---|---|
| 1 | sma1040 | Trend (hedge fund) | 57 | 54.4 | 0.487 | 0.387 | 36.8 | 0.09 |  |
| 2 | turtle55 | Trend (hedge fund) | 82 | 43.9 | 0.292 | 0.192 | 43.9 | 0.261 |  |
| 3 | wavec | Elliott wave | 165 | 46.1 | 0.207 | 0.107 | 36.4 | -0.045 |  |
| 4 | harm_vol_abcd | Harmonic: Abcd (vol swings) | 84 | 41.7 | 0.166 | 0.066 | 38.1 | 0.061 |  |
| 5 | abc | Elliott wave | 129 | 40.3 | 0.123 | 0.023 | 45.7 | 0.188 |  |
| 6 | sess_amd | Time (sessions) | 559 | 43.1 | 0.111 | 0.011 | 41.9 | 0.078 |  |
| 7 | po3 | Time (sessions) | 116 | 40.5 | 0.079 | -0.021 | 34.5 | -0.069 |  |
| 8 | pa_pin | Price action | 310 | 41.0 | 0.07 | -0.03 | 38.1 | -0.019 |  |
| 9 | ote | Fibonacci | 847 | 40.9 | 0.065 | -0.035 | 39.6 | 0.032 |  |
| 10 | dbl | Chart patterns (range) | 672 | 40.6 | 0.057 | -0.043 | 36.5 | -0.045 |  |
| 11 | ew3 | Elliott wave | 1051 | 41.1 | 0.05 | -0.05 | 40.0 | 0.027 |  |
| 12 | donch | Trend (hedge fund) | 2829 | 40.0 | 0.046 | -0.054 | 39.6 | 0.036 |  |
| 13 | breakout | Levels / breakouts | 1086 | 40.6 | 0.044 | -0.056 | 37.8 | -0.023 |  |
| 14 | judas | Time (sessions) | 2782 | 40.4 | 0.039 | -0.061 | 40.1 | 0.037 |  |
| 15 | zombie | Liquidity | 928 | 40.2 | 0.036 | -0.064 | 40.3 | 0.04 |  |
| 16 | tlbreak | Levels / breakouts | 2270 | 39.0 | 0.023 | -0.077 | 36.6 | -0.04 |  |
| 17 | fvg | SMC / ICT | 3060 | 39.0 | 0.023 | -0.077 | 37.3 | -0.023 |  |
| 18 | ema_stack | Trend (MA) | 5019 | 39.2 | 0.022 | -0.078 | 38.6 | 0.008 |  |
| 19 | ew_r2_d1 | Elliott wave | 586 | 37.9 | 0.02 | -0.08 | 39.4 | 0.064 |  |
| 20 | liqline | Liquidity | 2727 | 39.2 | 0.018 | -0.082 | 39.5 | 0.027 |  |
| 21 | ma_cross | Trend (MA) | 2760 | 38.8 | 0.016 | -0.084 | 39.2 | 0.026 |  |
| 22 | fib | Fibonacci | 2333 | 38.2 | 0.012 | -0.088 | 37.8 | 0.002 |  |
| 23 | ohl_open | Levels / breakouts | 3156 | 38.7 | 0.012 | -0.088 | 37.6 | -0.009 |  |
| 24 | macd_div | Momentum / divergence | 1419 | 37.9 | 0.01 | -0.09 | 39.2 | 0.037 |  |
| 25 | vwap | Trend (MA) | 7457 | 38.5 | 0.009 | -0.091 | 39.3 | 0.03 |  |
| 26 | cisd | SMC / ICT | 1058 | 38.4 | 0.008 | -0.092 | 39.5 | 0.032 |  |
| 27 | m2022 | SMC / ICT | 719 | 38.0 | 0.006 | -0.094 | 38.2 | 0.011 |  |
| 28 | ohl_break | Levels / breakouts | 905 | 38.8 | 0.004 | -0.096 | 39.9 | 0.018 |  |
| 29 | ew_r3_d1 | Elliott wave | 266 | 36.8 | 0.003 | -0.097 | 36.1 | 0.013 |  |
| 30 | ew_r2_d2 | Elliott wave | 324 | 36.1 | 0.002 | -0.098 | 37.0 | 0.043 |  |
| 31 | ew5 | Elliott wave | 220 | 36.8 | -0.0 | -0.1 | 34.5 | -0.031 |  |
| 32 | kzs | Time (sessions) | 50 | 40.0 | 0.0 | -0.1 | 32.0 | -0.2 |  |
| 33 | rsi_div | Momentum / divergence | 1192 | 36.7 | -0.014 | -0.114 | 38.8 | 0.036 |  |
| 34 | ew_r3_d2 | Elliott wave | 130 | 35.4 | -0.018 | -0.118 | 30.0 | -0.134 |  |
| 35 | ew_r2_v | Elliott wave | 881 | 36.2 | -0.02 | -0.12 | 38.4 | 0.036 |  |
| 36 | ob | SMC / ICT | 1560 | 37.2 | -0.021 | -0.121 | 40.0 | 0.047 |  |
| 37 | wyck | Wyckoff | 180 | 35.6 | -0.023 | -0.123 | 35.6 | -0.022 |  |
| 38 | level | Levels / breakouts | 4880 | 37.4 | -0.033 | -0.133 | 39.3 | 0.017 |  |
| 39 | msb_ob | SMC / ICT | 1963 | 36.9 | -0.039 | -0.139 | 38.4 | -0.003 |  |
| 40 | sweep | Liquidity | 3729 | 36.2 | -0.043 | -0.143 | 37.2 | -0.018 |  |
| 41 | unicorn | SMC / ICT | 446 | 35.7 | -0.049 | -0.149 | 37.4 | -0.019 |  |
| 42 | pa_engulf | Price action | 287 | 36.6 | -0.056 | -0.156 | 41.1 | 0.053 |  |
| 43 | ew_r3_v | Elliott wave | 390 | 35.4 | -0.057 | -0.157 | 37.7 | 0.006 |  |
| 44 | smt | Intermarket (SMT) | 1721 | 36.0 | -0.064 | -0.164 | 38.9 | 0.02 |  |
| 45 | crt | Liquidity | 965 | 34.8 | -0.064 | -0.164 | 36.9 | -0.014 |  |
| 46 | pa_inside | Price action | 381 | 36.0 | -0.072 | -0.172 | 41.7 | 0.089 |  |
| 47 | harm_abcd | Harmonic: AB=CD | 91 | 33.0 | -0.086 | -0.186 | 41.8 | 0.129 |  |
| 48 | orb | Time (sessions) | 185 | 33.5 | -0.107 | -0.207 | 38.4 | -0.014 |  |
| 49 | breaker | SMC / ICT | 380 | 32.4 | -0.13 | -0.23 | 36.1 | -0.044 |  |
| 50 | pa_star | Price action | 40 | 30.0 | -0.148 | -0.248 | 45.0 | 0.125 |  |
| 51 | harm_crab_tight | Harmonic: Crab | 1 | 100.0 | 1.5 | 1.4 | 100.0 | 1.5 |  |
| 52 | harm_cypher_tight | Harmonic: Cypher | 3 | 100.0 | 1.5 | 1.4 | 33.3 | -0.167 |  |
| 53 | harm_vol_butterfly_tight | Harmonic: Butterfly (vol swings) | 2 | 100.0 | 1.5 | 1.4 | 50.0 | 0.25 |  |
| 54 | harm_vol_cypher_tight | Harmonic: Cypher (vol swings) | 3 | 100.0 | 1.5 | 1.4 | 66.7 | 0.667 |  |
| 55 | harm_butterfly_tight | Harmonic: Butterfly | 3 | 100.0 | 1.5 | 1.4 | 0.0 | -1.0 |  |
| 56 | harm_vol_gartley | Harmonic: Gartley (vol swings) | 5 | 80.0 | 1.0 | 0.9 | 40.0 | 0.0 |  |
| 57 | harm_vol_fiveo_tight | Harmonic: Fiveo (vol swings) | 4 | 75.0 | 0.875 | 0.775 | 75.0 | 0.875 |  |
| 58 | harm_deepcrab | Harmonic: Deep Crab | 3 | 66.7 | 0.667 | 0.567 | 33.3 | -0.167 |  |
| 59 | harm_threedrives_tight | Harmonic: Three Drives | 3 | 66.7 | 0.667 | 0.567 | 33.3 | -0.167 |  |
| 60 | harm_vol_cypher | Harmonic: Cypher (vol swings) | 12 | 58.3 | 0.458 | 0.358 | 50.0 | 0.25 |  |
| 61 | harm_vol_fiveo | Harmonic: Fiveo (vol swings) | 7 | 57.1 | 0.429 | 0.329 | 57.1 | 0.429 |  |
| 62 | harm_butterfly | Harmonic: Butterfly | 18 | 55.6 | 0.419 | 0.319 | 33.3 | -0.137 |  |
| 63 | harm_cypher | Harmonic: Cypher | 11 | 54.5 | 0.364 | 0.264 | 36.4 | -0.091 |  |
| 64 | harm_crab | Harmonic: Crab | 4 | 50.0 | 0.25 | 0.15 | 25.0 | -0.375 |  |
| 65 | harm_vol_crab | Harmonic: Crab (vol swings) | 2 | 50.0 | 0.25 | 0.15 | 0.0 | -1.0 |  |
| 66 | harm_bat_tight | Harmonic: Bat | 4 | 50.0 | 0.25 | 0.15 | 75.0 | 0.875 |  |
| 67 | harm_threedrives | Harmonic: Three Drives | 4 | 50.0 | 0.25 | 0.15 | 25.0 | -0.375 |  |
| 68 | harm_vol_threedrives_tight | Harmonic: Threedrives (vol swings) | 8 | 50.0 | 0.25 | 0.15 | 25.0 | -0.375 |  |
| 69 | harm_fiveo_tight | Harmonic: 5-0 | 2 | 50.0 | 0.25 | 0.15 | 50.0 | 0.25 |  |
| 70 | harm_vol_bat_tight | Harmonic: Bat (vol swings) | 2 | 50.0 | 0.25 | 0.15 | 50.0 | 0.25 |  |
| 71 | harm_vol_threedrives | Harmonic: Threedrives (vol swings) | 15 | 46.7 | 0.167 | 0.067 | 33.3 | -0.167 |  |
| 72 | harm_shark | Harmonic: Shark | 13 | 46.2 | 0.154 | 0.054 | 38.5 | -0.038 |  |
| 73 | harm_vol_deepcrab | Harmonic: Deepcrab (vol swings) | 8 | 37.5 | 0.137 | 0.037 | 25.0 | -0.375 |  |
| 74 | harm_shark_tight | Harmonic: Shark | 7 | 42.9 | 0.071 | -0.029 | 42.9 | 0.071 |  |
| 75 | harm_gartley | Harmonic: Gartley | 7 | 42.9 | 0.071 | -0.029 | 57.1 | 0.429 |  |
| 76 | harm_fiveo | Harmonic: 5-0 | 10 | 40.0 | 0.0 | -0.1 | 30.0 | -0.25 |  |
| 77 | harm_vol_butterfly | Harmonic: Butterfly (vol swings) | 15 | 33.3 | -0.107 | -0.207 | 40.0 | 0.186 |  |
| 78 | rect | Chart patterns (range) | 29 | 34.5 | -0.138 | -0.238 | 31.0 | -0.172 |  |
| 79 | harm_vol_bat | Harmonic: Bat (vol swings) | 6 | 33.3 | -0.167 | -0.267 | 50.0 | 0.25 |  |
| 80 | harm_vol_abcd_tight | Harmonic: Abcd (vol swings) | 18 | 22.2 | -0.237 | -0.337 | 44.4 | 0.319 |  |
| 81 | harm_vol_shark_tight | Harmonic: Shark (vol swings) | 10 | 30.0 | -0.25 | -0.35 | 60.0 | 0.5 |  |
| 82 | harm_vol_shark | Harmonic: Shark (vol swings) | 16 | 25.0 | -0.375 | -0.475 | 56.2 | 0.406 |  |
| 83 | harm_bat | Harmonic: Bat | 8 | 25.0 | -0.375 | -0.475 | 62.5 | 0.562 |  |
| 84 | harm_abcd_tight | Harmonic: AB=CD | 27 | 18.5 | -0.537 | -0.637 | 63.0 | 0.618 |  |
| 85 | harm_vol_altbat | Harmonic: Altbat (vol swings) | 1 | 0.0 | -1.0 | -1.1 | 0.0 | -1.0 |  |

## Stop study: where should the stop sit? (same entries, target fixed at 2.25 ATR, results in ATR, cost 0.15 ATR)

| group | stop | n | target hit % | stopped % | avg ATR | net ATR | mirror avg ATR | t (net vs 0) |
|---|---|---|---|---|---|---|---|---|
| all | 1.0 ATR | 65718 | 30.8 | 67.4 | 0.03 | -0.12 | 0.026 | -20.61 |
| all | 1.5 ATR | 65718 | 38.4 | 57.8 | 0.01 | -0.14 | -0.005 | -19.90 |
| all | 2.0 ATR | 65718 | 44.2 | 50.0 | 0.005 | -0.145 | -0.011 | -17.98 |
| all | 2.5 ATR | 65718 | 48.1 | 43.5 | -0.013 | -0.163 | -0.029 | -18.25 |
| all | 3.0 ATR | 65718 | 50.8 | 38.4 | -0.042 | -0.192 | -0.044 | -19.81 |
| 1m | 1.0 ATR | 12871 | 32.3 | 67.2 | 0.058 | -0.092 | 0.097 | -6.85 |
| 1m | 1.5 ATR | 12871 | 39.5 | 59.3 | 0.005 | -0.145 | 0.057 | -9.01 |
| 1m | 2.0 ATR | 12871 | 44.9 | 53.2 | -0.048 | -0.198 | 0.034 | -10.66 |
| 1m | 2.5 ATR | 12871 | 49.7 | 47.4 | -0.069 | -0.219 | 0.003 | -10.58 |
| 1m | 3.0 ATR | 12871 | 53.2 | 42.1 | -0.084 | -0.234 | -0.033 | -10.37 |
| 15m | 1.0 ATR | 17948 | 31.7 | 67.1 | 0.051 | -0.099 | 0.041 | -8.73 |
| 15m | 1.5 ATR | 17948 | 39.3 | 58.6 | 0.015 | -0.135 | -0.001 | -9.94 |
| 15m | 2.0 ATR | 17948 | 45.7 | 50.9 | 0.018 | -0.132 | -0.007 | -8.48 |
| 15m | 2.5 ATR | 17948 | 49.7 | 45.4 | -0.019 | -0.169 | -0.031 | -9.74 |
| 15m | 3.0 ATR | 17948 | 52.6 | 41.4 | -0.071 | -0.221 | -0.046 | -11.65 |
| 1h | 1.0 ATR | 17528 | 30.1 | 67.5 | 0.015 | -0.135 | 0.005 | -12.04 |
| 1h | 1.5 ATR | 17528 | 37.9 | 57.5 | 0.001 | -0.149 | -0.013 | -10.97 |
| 1h | 2.0 ATR | 17528 | 43.9 | 49.7 | 0.0 | -0.15 | -0.006 | -9.60 |
| 1h | 2.5 ATR | 17528 | 48.0 | 43.7 | -0.021 | -0.171 | -0.009 | -9.88 |
| 1h | 3.0 ATR | 17528 | 50.6 | 39.2 | -0.065 | -0.215 | -0.038 | -11.45 |
| 4h | 1.0 ATR | 13585 | 29.1 | 68.8 | -0.021 | -0.171 | -0.031 | -13.52 |
| 4h | 1.5 ATR | 13585 | 37.4 | 57.7 | -0.008 | -0.158 | -0.043 | -10.26 |
| 4h | 2.0 ATR | 13585 | 43.3 | 48.3 | 0.02 | -0.13 | -0.046 | -7.39 |
| 4h | 2.5 ATR | 13585 | 46.4 | 40.1 | 0.026 | -0.124 | -0.053 | -6.50 |
| 4h | 3.0 ATR | 13585 | 48.6 | 33.3 | 0.035 | -0.115 | -0.03 | -5.62 |
| 1d | 1.0 ATR | 3786 | 30.1 | 63.4 | 0.078 | -0.072 | 0.019 | -2.97 |
| 1d | 1.5 ATR | 3786 | 36.4 | 50.3 | 0.106 | -0.044 | -0.054 | -1.54 |
| 1d | 2.0 ATR | 3786 | 39.4 | 41.7 | 0.088 | -0.062 | -0.082 | -1.95 |
| 1d | 2.5 ATR | 3786 | 41.3 | 32.0 | 0.106 | -0.044 | -0.13 | -1.30 |
| 1d | 3.0 ATR | 3786 | 42.3 | 27.0 | 0.073 | -0.077 | -0.146 | -2.13 |

| group | question | n | value |
|---|---|---|---|
| all | stopped at 1.5 ATR, target reached later | 48541 | 31.8 % reached it later (mirror direction 32.9 %); 73.9 % of all trades were stopped |
| all | MAE of trades that reached the target (ATR) | 41078 | p50 1.03 · p75 2.33 · p90 4.53 |
| 1m | stopped at 1.5 ATR, target reached later | 10028 | 36.7 % reached it later (mirror direction 35.6 %); 77.9 % of all trades were stopped |
| 1m | MAE of trades that reached the target (ATR) | 8805 | p50 1.13 · p75 2.76 · p90 4.96 |
| 15m | stopped at 1.5 ATR, target reached later | 14058 | 36.5 % reached it later (mirror direction 38.1 %); 78.3 % of all trades were stopped |
| 15m | MAE of trades that reached the target (ATR) | 12266 | p50 1.16 · p75 2.8 · p90 5.55 |
| 1h | stopped at 1.5 ATR, target reached later | 13109 | 32.4 % reached it later (mirror direction 35.1 %); 74.8 % of all trades were stopped |
| 1h | MAE of trades that reached the target (ATR) | 11017 | p50 1.07 · p75 2.39 · p90 4.49 |
| 4h | stopped at 1.5 ATR, target reached later | 9297 | 23.1 % reached it later (mirror direction 24.3 %); 68.4 % of all trades were stopped |
| 4h | MAE of trades that reached the target (ATR) | 7337 | p50 0.9 · p75 1.77 · p90 3.0 |
| 1d | stopped at 1.5 ATR, target reached later | 2049 | 12.4 % reached it later (mirror direction 10.3 %); 54.1 % of all trades were stopped |
| 1d | MAE of trades that reached the target (ATR) | 1653 | p50 0.7 · p75 1.12 · p90 1.96 |

Reading: a stop that is never reached only helps if the AVERAGE (net ATR) goes up, not just the target-hit share; compare with the mirror column (the opposite direction on the same bars).


## Pre-registered tests (signals after the freeze date only; docs/PREREG_2026-11-01.md)

| hypothesis | n | win % | avg R | net avg R | t vs random | net 1st half (n) | net 2nd half (n) | PASS |
|---|---|---|---|---|---|---|---|---|
| H1 sess_amd + loc | 161 | 42.2 | 0.082 | -0.018 | -2.21 | -0.016 (80) | -0.02 (81) |  |
| H2 ohl_open + Late 20-24 | 289 | 42.2 | 0.081 | -0.019 | +0.35 | -0.088 (144) | 0.05 (145) |  |

Gate: n >= 100, t > 3.0, net > 0 overall and in both time halves. Under n = 100 it is not evidence, whatever the numbers say.


## Schools of analysis (all their detectors pooled)

| rank | school | n | avg R |
|---|---|---|---|
| 1 | Harmonic: Gartley (vol swings) | 5 | 1.0 |
| 2 | Harmonic: Deep Crab | 3 | 0.667 |
| 3 | Harmonic: Cypher (vol swings) | 15 | 0.666 |
| 4 | Harmonic: Cypher | 14 | 0.607 |
| 5 | Harmonic: Fiveo (vol swings) | 11 | 0.591 |
| 6 | Harmonic: Butterfly | 21 | 0.573 |
| 7 | Harmonic: Crab | 5 | 0.5 |
| 8 | Harmonic: Three Drives | 7 | 0.429 |
| 9 | Harmonic: Crab (vol swings) | 2 | 0.25 |
| 10 | Harmonic: Threedrives (vol swings) | 23 | 0.196 |
| 11 | Harmonic: Deepcrab (vol swings) | 8 | 0.137 |
| 12 | Harmonic: Shark | 20 | 0.125 |
| 13 | Harmonic: Abcd (vol swings) | 102 | 0.095 |
| 14 | Harmonic: Butterfly (vol swings) | 17 | 0.082 |
| 15 | Harmonic: Gartley | 7 | 0.071 |
| 16 | Trend (hedge fund) | 2968 | 0.061 |
| 17 | Chart patterns (range) | 701 | 0.049 |
| 18 | Time (sessions) | 3692 | 0.043 |
| 19 | Harmonic: 5-0 | 12 | 0.042 |
| 20 | Fibonacci | 3180 | 0.026 |
| 21 | Elliott wave | 4142 | 0.018 |
| 22 | Trend (MA) | 15236 | 0.015 |
| 23 | Momentum / divergence | 2611 | -0.001 |
| 24 | Levels / breakouts | 12297 | -0.002 |
| 25 | SMC / ICT | 9186 | -0.011 |
| 26 | Liquidity | 8349 | -0.017 |
| 27 | Wyckoff | 180 | -0.023 |
| 28 | Price action | 1018 | -0.027 |
| 29 | Harmonic: Bat (vol swings) | 8 | -0.063 |
| 30 | Intermarket (SMT) | 1721 | -0.064 |
| 31 | Harmonic: Bat | 12 | -0.167 |
| 32 | Harmonic: AB=CD | 118 | -0.189 |
| 33 | Harmonic: Shark (vol swings) | 26 | -0.327 |
| 34 | Harmonic: Altbat (vol swings) | 1 | -1.0 |

## Best timeframe per detector (n >= 30)

| key | tf | n | win % | avg R | net avg R |
|---|---|---|---|---|---|
| abc | 15m | 42 | 42.9 | 0.149 | 0.049 |
| breaker | 4h | 105 | 41.9 | 0.142 | 0.042 |
| breakout | 1d | 53 | 52.8 | 0.389 | 0.289 |
| cisd | 4h | 210 | 39.0 | 0.057 | -0.043 |
| crt | 4h | 265 | 37.0 | 0.007 | -0.093 |
| dbl | 1d | 37 | 45.9 | 0.336 | 0.236 |
| donch | 1d | 161 | 40.4 | 0.158 | 0.058 |
| ema_stack | 1d | 303 | 38.6 | 0.111 | 0.011 |
| ew3 | 1d | 68 | 44.1 | 0.123 | 0.023 |
| ew5 | 1h | 45 | 37.8 | 0.064 | -0.036 |
| ew_r2_d1 | 1h | 174 | 48.3 | 0.247 | 0.147 |
| ew_r2_d2 | 1h | 70 | 48.6 | 0.236 | 0.136 |
| ew_r2_v | 15m | 213 | 37.6 | -0.003 | -0.103 |
| ew_r3_d1 | 1d | 38 | 39.5 | 0.24 | 0.14 |
| ew_r3_d2 | 1d | 32 | 46.9 | 0.314 | 0.214 |
| ew_r3_v | 1d | 34 | 44.1 | 0.272 | 0.172 |
| fib | 4h | 485 | 40.0 | 0.061 | -0.039 |
| fvg | 1d | 133 | 41.4 | 0.224 | 0.124 |
| judas | 1m | 818 | 42.7 | 0.082 | -0.018 |
| level | 1d | 91 | 40.7 | 0.054 | -0.046 |
| liqline | 1d | 127 | 44.1 | 0.269 | 0.169 |
| m2022 | 1d | 83 | 47.0 | 0.32 | 0.22 |
| ma_cross | 1d | 135 | 43.0 | 0.266 | 0.166 |
| macd_div | 1d | 72 | 45.8 | 0.307 | 0.207 |
| msb_ob | 1m | 378 | 41.0 | 0.03 | -0.07 |
| ob | 1h | 453 | 38.2 | 0.008 | -0.092 |
| ohl_break | 1d | 40 | 45.0 | 0.215 | 0.115 |
| ohl_open | 1d | 167 | 35.9 | 0.097 | -0.003 |
| orb | 15m | 172 | 33.7 | -0.097 | -0.197 |
| ote | 4h | 175 | 47.4 | 0.258 | 0.158 |
| pa_engulf | 15m | 74 | 47.3 | 0.224 | 0.124 |
| pa_inside | 15m | 95 | 38.9 | 0.006 | -0.094 |
| pa_pin | 4h | 63 | 46.0 | 0.205 | 0.105 |
| po3 | 15m | 47 | 44.7 | 0.167 | 0.067 |
| rsi_div | 1h | 305 | 37.7 | 0.033 | -0.067 |
| sess_amd | 15m | 232 | 44.8 | 0.141 | 0.041 |
| sma1040 | 1d | 57 | 54.4 | 0.487 | 0.387 |
| smt | 1h | 415 | 38.6 | 0.022 | -0.078 |
| sweep | 1m | 590 | 39.8 | 0.011 | -0.089 |
| tlbreak | 1d | 161 | 41.0 | 0.154 | 0.054 |
| turtle55 | 1d | 82 | 43.9 | 0.292 | 0.192 |
| unicorn | 4h | 115 | 43.5 | 0.163 | 0.063 |
| vwap | 1d | 438 | 35.2 | 0.039 | -0.061 |
| wavec | 1h | 51 | 54.9 | 0.391 | 0.291 |
| wyck | 4h | 45 | 55.6 | 0.41 | 0.31 |
| zombie | 1d | 55 | 41.8 | 0.21 | 0.11 |

## Long vs short

| key | long n | long avg R | short n | short avg R |
|---|---|---|---|---|
| *ALL* | 0 | None | 0 | None |
| abc | 71 | 0.178 | 58 | 0.056 |
| breaker | 193 | -0.381 | 187 | 0.129 |
| breakout | 478 | -0.05 | 608 | 0.118 |
| cisd | 567 | -0.106 | 491 | 0.139 |
| crt | 518 | -0.143 | 447 | 0.028 |
| dbl | 297 | 0.055 | 375 | 0.058 |
| donch | 1198 | -0.082 | 1631 | 0.139 |
| ema_stack | 2234 | -0.085 | 2785 | 0.108 |
| ew3 | 490 | -0.081 | 561 | 0.164 |
| ew5 | 87 | -0.236 | 133 | 0.154 |
| ew_r2_d1 | 233 | -0.162 | 353 | 0.14 |
| ew_r2_d2 | 140 | -0.205 | 184 | 0.16 |
| ew_r2_v | 405 | -0.176 | 476 | 0.112 |
| ew_r3_d1 | 111 | -0.113 | 155 | 0.086 |
| ew_r3_d2 | 46 | -0.157 | 84 | 0.058 |
| ew_r3_v | 170 | -0.172 | 220 | 0.032 |
| fib | 1115 | -0.108 | 1218 | 0.122 |
| fvg | 1613 | -0.1 | 1447 | 0.16 |
| harm_abcd | 49 | -0.058 | 42 | -0.117 |
| harm_abcd_tight | 10 | -0.75 | 17 | -0.412 |
| harm_bat | 7 | -0.643 | 1 | 1.5 |
| harm_bat_tight | 3 | -0.167 | 1 | 1.5 |
| harm_butterfly | 9 | -0.107 | 9 | 0.944 |
| harm_butterfly_tight | 1 | 1.5 | 2 | 1.5 |
| harm_crab | 4 | 0.25 | 0 | None |
| harm_crab_tight | 1 | 1.5 | 0 | None |
| harm_cypher | 2 | 0.25 | 9 | 0.389 |
| harm_cypher_tight | 0 | None | 3 | 1.5 |
| harm_deepcrab | 2 | 1.5 | 1 | -1.0 |
| harm_fiveo | 7 | -0.286 | 3 | 0.667 |
| harm_fiveo_tight | 1 | -1.0 | 1 | 1.5 |
| harm_gartley | 5 | 0.0 | 2 | 0.25 |
| harm_shark | 6 | -0.583 | 7 | 0.786 |
| harm_shark_tight | 3 | -1.0 | 4 | 0.875 |
| harm_threedrives | 3 | 0.667 | 1 | -1.0 |
| harm_threedrives_tight | 3 | 0.667 | 0 | None |
| harm_vol_abcd | 45 | 0.04 | 39 | 0.312 |
| harm_vol_abcd_tight | 4 | 0.114 | 14 | -0.337 |
| harm_vol_altbat | 0 | None | 1 | -1.0 |
| harm_vol_bat | 4 | -0.375 | 2 | 0.25 |
| harm_vol_bat_tight | 2 | 0.25 | 0 | None |
| harm_vol_butterfly | 10 | -0.16 | 5 | 0.0 |
| harm_vol_butterfly_tight | 2 | 1.5 | 0 | None |
| harm_vol_crab | 1 | -1.0 | 1 | 1.5 |
| harm_vol_cypher | 2 | -1.0 | 10 | 0.75 |
| harm_vol_cypher_tight | 0 | None | 3 | 1.5 |
| harm_vol_deepcrab | 5 | 0.0 | 3 | 0.365 |
| harm_vol_fiveo | 3 | -0.167 | 4 | 0.875 |
| harm_vol_fiveo_tight | 1 | -1.0 | 3 | 1.5 |
| harm_vol_gartley | 2 | 0.25 | 3 | 1.5 |
| harm_vol_shark | 9 | -0.444 | 7 | -0.286 |
| harm_vol_shark_tight | 5 | 0.0 | 5 | -0.5 |
| harm_vol_threedrives | 8 | 0.25 | 7 | 0.071 |
| harm_vol_threedrives_tight | 5 | 0.5 | 3 | -0.167 |
| judas | 1216 | -0.05 | 1566 | 0.108 |
| kzs | 25 | 0.1 | 25 | -0.1 |
| level | 3181 | -0.1 | 1699 | 0.092 |
| liqline | 1281 | -0.051 | 1446 | 0.078 |
| m2022 | 342 | -0.08 | 377 | 0.084 |
| ma_cross | 1423 | -0.035 | 1337 | 0.071 |
| macd_div | 809 | -0.037 | 610 | 0.073 |
| msb_ob | 983 | -0.184 | 980 | 0.106 |
| ob | 712 | -0.237 | 848 | 0.16 |
| ohl_break | 412 | -0.111 | 493 | 0.099 |
| ohl_open | 1508 | -0.097 | 1648 | 0.111 |
| orb | 85 | -0.037 | 100 | -0.166 |
| ote | 419 | -0.07 | 428 | 0.197 |
| pa_engulf | 149 | -0.133 | 138 | 0.026 |
| pa_inside | 186 | -0.153 | 195 | 0.005 |
| pa_pin | 185 | 0.026 | 125 | 0.136 |
| pa_star | 26 | -0.423 | 14 | 0.363 |
| po3 | 69 | 0.183 | 47 | -0.075 |
| rect | 14 | -0.107 | 15 | -0.167 |
| rsi_div | 624 | -0.079 | 568 | 0.057 |
| sess_amd | 330 | 0.058 | 229 | 0.187 |
| sma1040 | 28 | 0.686 | 29 | 0.295 |
| smt | 870 | -0.139 | 851 | 0.013 |
| sweep | 2122 | -0.095 | 1607 | 0.026 |
| tlbreak | 1155 | -0.099 | 1115 | 0.15 |
| turtle55 | 35 | 0.006 | 47 | 0.505 |
| unicorn | 226 | -0.281 | 220 | 0.189 |
| vwap | 3475 | -0.11 | 3982 | 0.114 |
| wavec | 86 | -0.192 | 79 | 0.641 |
| wyck | 103 | -0.115 | 77 | 0.1 |
| zombie | 497 | 0.003 | 431 | 0.074 |

## Trend filter: signal WITH vs AGAINST the 100-bar trend (time-series momentum)

| key | with n | with win % | with avg R | against n | against win % | against avg R |
|---|---|---|---|---|---|---|
| *ALL* | 38525 | 38.5 | 0.008 | 26935 | 38.3 | 0.003 |
| abc | 42 | 38.1 | 0.158 | 86 | 41.9 | 0.119 |
| breaker | 196 | 36.7 | -0.036 | 184 | 27.7 | -0.23 |
| breakout | 743 | 41.5 | 0.06 | 340 | 39.1 | 0.017 |
| cisd | 355 | 36.3 | -0.05 | 700 | 39.4 | 0.037 |
| crt | 337 | 34.4 | -0.092 | 626 | 35.0 | -0.05 |
| dbl | 435 | 40.5 | 0.043 | 235 | 41.3 | 0.092 |
| donch | 2487 | 40.2 | 0.05 | 333 | 39.9 | 0.037 |
| ema_stack | 4110 | 38.6 | 0.007 | 892 | 42.3 | 0.096 |
| ew3 | 675 | 39.6 | 0.01 | 371 | 43.9 | 0.123 |
| ew5 | 172 | 41.3 | 0.125 | 48 | 20.8 | -0.448 |
| ew_r2_d1 | 350 | 38.0 | 0.013 | 236 | 37.7 | 0.03 |
| ew_r2_d2 | 171 | 36.8 | -0.001 | 153 | 35.3 | 0.006 |
| ew_r2_v | 532 | 37.4 | -0.01 | 347 | 34.3 | -0.038 |
| ew_r3_d1 | 220 | 37.3 | 0.008 | 46 | 34.8 | -0.023 |
| ew_r3_d2 | 110 | 32.7 | -0.081 | 20 | 50.0 | 0.328 |
| ew_r3_v | 335 | 35.5 | -0.052 | 55 | 34.5 | -0.089 |
| fib | 1195 | 38.1 | 0.018 | 1129 | 38.3 | 0.003 |
| fvg | 1742 | 39.2 | 0.035 | 1302 | 38.7 | 0.006 |
| harm_abcd | 33 | 36.4 | -0.059 | 58 | 31.0 | -0.1 |
| harm_abcd_tight | 9 | 11.1 | -0.722 | 18 | 22.2 | -0.444 |
| harm_bat | 3 | 0.0 | -1.0 | 5 | 40.0 | 0.0 |
| harm_bat_tight | 2 | 0.0 | -1.0 | 2 | 100.0 | 1.5 |
| harm_butterfly | 8 | 75.0 | 0.875 | 10 | 40.0 | 0.054 |
| harm_butterfly_tight | 1 | 100.0 | 1.5 | 2 | 100.0 | 1.5 |
| harm_crab | 0 | None | None | 4 | 50.0 | 0.25 |
| harm_crab_tight | 0 | None | None | 1 | 100.0 | 1.5 |
| harm_cypher | 5 | 40.0 | 0.0 | 6 | 66.7 | 0.667 |
| harm_cypher_tight | 1 | 100.0 | 1.5 | 2 | 100.0 | 1.5 |
| harm_deepcrab | 1 | 100.0 | 1.5 | 2 | 50.0 | 0.25 |
| harm_fiveo | 9 | 44.4 | 0.111 | 1 | 0.0 | -1.0 |
| harm_fiveo_tight | 2 | 50.0 | 0.25 | 0 | None | None |
| harm_gartley | 3 | 66.7 | 0.667 | 4 | 25.0 | -0.375 |
| harm_shark | 6 | 33.3 | -0.167 | 7 | 57.1 | 0.429 |
| harm_shark_tight | 3 | 33.3 | -0.167 | 4 | 50.0 | 0.25 |
| harm_threedrives | 2 | 50.0 | 0.25 | 2 | 50.0 | 0.25 |
| harm_threedrives_tight | 2 | 50.0 | 0.25 | 1 | 100.0 | 1.5 |
| harm_vol_abcd | 24 | 54.2 | 0.428 | 60 | 36.7 | 0.062 |
| harm_vol_abcd_tight | 6 | 16.7 | -0.287 | 12 | 25.0 | -0.212 |
| harm_vol_altbat | 0 | None | None | 1 | 0.0 | -1.0 |
| harm_vol_bat | 3 | 0.0 | -1.0 | 3 | 66.7 | 0.667 |
| harm_vol_bat_tight | 1 | 0.0 | -1.0 | 1 | 100.0 | 1.5 |
| harm_vol_butterfly | 3 | 33.3 | -0.167 | 12 | 33.3 | -0.092 |
| harm_vol_butterfly_tight | 0 | None | None | 2 | 100.0 | 1.5 |
| harm_vol_crab | 0 | None | None | 2 | 50.0 | 0.25 |
| harm_vol_cypher | 7 | 42.9 | 0.071 | 5 | 80.0 | 1.0 |
| harm_vol_cypher_tight | 2 | 100.0 | 1.5 | 1 | 100.0 | 1.5 |
| harm_vol_deepcrab | 1 | 100.0 | 1.5 | 7 | 28.6 | -0.058 |
| harm_vol_fiveo | 6 | 50.0 | 0.25 | 1 | 100.0 | 1.5 |
| harm_vol_fiveo_tight | 3 | 66.7 | 0.667 | 1 | 100.0 | 1.5 |
| harm_vol_gartley | 3 | 66.7 | 0.667 | 2 | 100.0 | 1.5 |
| harm_vol_shark | 2 | 0.0 | -1.0 | 14 | 28.6 | -0.286 |
| harm_vol_shark_tight | 2 | 0.0 | -1.0 | 8 | 37.5 | -0.062 |
| harm_vol_threedrives | 2 | 50.0 | 0.25 | 13 | 46.2 | 0.154 |
| harm_vol_threedrives_tight | 2 | 50.0 | 0.25 | 6 | 50.0 | 0.25 |
| judas | 1895 | 40.1 | 0.028 | 879 | 41.3 | 0.066 |
| kzs | 13 | 38.5 | -0.038 | 37 | 40.5 | 0.014 |
| level | 2294 | 37.8 | -0.029 | 2556 | 37.0 | -0.038 |
| liqline | 1522 | 40.2 | 0.039 | 1190 | 37.7 | -0.016 |
| m2022 | 427 | 37.2 | -0.012 | 286 | 39.5 | 0.037 |
| ma_cross | 1622 | 38.8 | 0.016 | 1117 | 39.0 | 0.02 |
| macd_div | 243 | 39.1 | 0.045 | 1170 | 37.6 | 0.002 |
| msb_ob | 978 | 37.2 | -0.027 | 974 | 36.7 | -0.052 |
| ob | 845 | 35.1 | -0.064 | 708 | 39.5 | 0.026 |
| ohl_break | 528 | 39.8 | 0.023 | 372 | 37.1 | -0.03 |
| ohl_open | 1718 | 38.2 | -0.002 | 1428 | 39.4 | 0.031 |
| orb | 120 | 31.7 | -0.14 | 64 | 37.5 | -0.03 |
| ote | 398 | 41.0 | 0.075 | 445 | 40.7 | 0.055 |
| pa_engulf | 133 | 30.8 | -0.213 | 154 | 41.6 | 0.079 |
| pa_inside | 229 | 37.6 | -0.042 | 151 | 33.8 | -0.112 |
| pa_pin | 133 | 43.6 | 0.136 | 176 | 39.2 | 0.027 |
| pa_star | 9 | 33.3 | -0.167 | 31 | 29.0 | -0.142 |
| po3 | 52 | 38.5 | 0.072 | 63 | 41.3 | 0.062 |
| rect | 24 | 33.3 | -0.167 | 5 | 40.0 | 0.0 |
| rsi_div | 266 | 40.2 | 0.073 | 921 | 35.6 | -0.044 |
| sess_amd | 233 | 44.6 | 0.134 | 323 | 41.8 | 0.088 |
| sma1040 | 25 | 48.0 | 0.256 | 32 | 59.4 | 0.668 |
| smt | 867 | 34.1 | -0.103 | 854 | 37.9 | -0.024 |
| sweep | 1587 | 37.2 | -0.017 | 2128 | 35.5 | -0.061 |
| tlbreak | 1062 | 40.0 | 0.043 | 1203 | 38.1 | 0.005 |
| turtle55 | 60 | 40.0 | 0.213 | 22 | 54.5 | 0.508 |
| unicorn | 241 | 39.4 | 0.032 | 205 | 31.2 | -0.145 |
| vwap | 6040 | 37.9 | -0.003 | 1385 | 41.2 | 0.06 |
| wavec | 55 | 54.5 | 0.49 | 110 | 41.8 | 0.065 |
| wyck | 69 | 30.4 | -0.173 | 111 | 38.7 | 0.07 |
| zombie | 473 | 41.6 | 0.081 | 452 | 38.9 | -0.005 |

## Time of day (UTC session, intraday bars) and weekday - every detector pooled

| when | n | win % | avg R |
|---|---|---|---|
| Fri | 19612 | 37.4 | 0.013 |
| Mon | 7731 | 40.2 | 0.024 |
| Sat | 6589 | 36.0 | -0.069 |
| Sun | 7420 | 38.7 | -0.012 |
| Thu | 8711 | 38.4 | 0.01 |
| Tue | 7878 | 39.5 | 0.013 |
| Wed | 7777 | 40.0 | 0.038 |
| Asia 00-07 | 17083 | 39.0 | 0.004 |
| Late 20-24 | 10902 | 36.8 | -0.041 |
| London 07-12 | 13430 | 41.2 | 0.046 |
| New York 12-20 | 20517 | 37.2 | -0.005 |

## Chain grades (docs/PIPELINE.md): every detector signal tagged with 5 context layers - htf trend, location (discount/premium), volume, volatility regime, session

Gate for a grade to count: n >= 100, t > 3 vs random direction, avg R > 0 in BOTH halves (first half = in-sample, second half = out-of-sample).

| group | n | win % | avg R | random avg R | t | 1st half n | 1st half avg R | 2nd half n | 2nd half avg R | passes gate |
|---|---|---|---|---|---|---|---|---|---|---|
| all signals | 65718 | 38.4 | 0.006 | 0.014 | -1.32 | 27889 | 0.009 | 37829 | 0.004 |  |
| grade A+++ | 525 | 41.9 | 0.103 | 0.084 | +0.28 | 186 | 0.137 | 339 | 0.084 |  |
| grade A+ | 9260 | 38.1 | 0.016 | 0.012 | +0.26 | 3329 | 0.014 | 5931 | 0.017 |  |
| grade A | 22215 | 37.8 | 0.001 | 0.011 | -0.97 | 8242 | -0.001 | 13973 | 0.002 |  |
| grade B | 22306 | 38.7 | 0.01 | 0.017 | -0.71 | 10248 | -0.007 | 12058 | 0.024 |  |
| grade C | 11412 | 39.1 | -0.004 | 0.012 | -1.11 | 5884 | 0.043 | 5528 | -0.054 |  |
| layer htf | 38525 | 38.5 | 0.008 | 0.01 | -0.28 | 16450 | 0.029 | 22075 | -0.008 |  |
| layer loc | 15101 | 36.5 | -0.035 | 0.002 | -2.96 | 6428 | -0.125 | 8673 | 0.031 |  |
| layer vol | 20839 | 39.5 | 0.026 | 0.005 | +1.87 | 8778 | 0.016 | 12061 | 0.033 |  |
| layer reg | 48727 | 37.8 | 0.003 | 0.018 | -2.12 | 19848 | 0.004 | 28879 | 0.002 |  |
| layer time | 37733 | 38.6 | 0.02 | 0.023 | -0.26 | 13153 | 0.035 | 24580 | 0.013 |  |
| no htf | 27193 | 38.3 | 0.003 | 0.02 | -1.72 | 11439 | -0.021 | 15754 | 0.021 |  |
| no loc | 50617 | 39.0 | 0.018 | 0.018 | +0.09 | 21461 | 0.049 | 29156 | -0.004 |  |
| no vol | 44879 | 37.9 | -0.003 | 0.018 | -2.90 | 19111 | 0.005 | 25768 | -0.01 |  |
| no reg | 16991 | 40.2 | 0.015 | 0.003 | +0.96 | 8041 | 0.02 | 8950 | 0.011 |  |
| no time | 27985 | 38.2 | -0.014 | 0.003 | -1.73 | 14736 | -0.015 | 13249 | -0.013 |  |
| no loc / sma1040 | 55 | 56.4 | 0.541 | 0.129 | +2.30 | 14 | 0.786 | 41 | 0.458 |  |
| grade A / turtle55 | 44 | 47.7 | 0.397 | 0.487 | -0.38 | 17 | 0.498 | 27 | 0.334 |  |
| grade A / harm_vol_abcd | 32 | 46.9 | 0.38 | 0.182 | +0.72 | 9 | -0.549 | 23 | 0.743 |  |
| grade A / wavec | 45 | 51.1 | 0.374 | 0.123 | +0.91 | 11 | 0.591 | 34 | 0.304 |  |
| no loc / turtle55 | 82 | 43.9 | 0.292 | 0.261 | +0.19 | 30 | 0.214 | 52 | 0.337 |  |
| grade A+++ / ob | 33 | 48.5 | 0.285 | 0.002 | +0.88 | 11 | 0.364 | 22 | 0.246 |  |
| no loc / wavec | 116 | 48.3 | 0.263 | -0.055 | +2.28 | 42 | 0.453 | 74 | 0.155 |  |
| grade A+ / sess_amd | 93 | 48.4 | 0.255 | 0.279 | -0.15 | 34 | 0.25 | 59 | 0.258 |  |
| grade C / dbl | 108 | 48.1 | 0.238 | 0.03 | +1.41 | 57 | 0.312 | 51 | 0.155 |  |
| grade A / pa_pin | 91 | 47.3 | 0.23 | 0.03 | +1.20 | 27 | 0.111 | 64 | 0.28 |  |
| grade A / ew5 | 84 | 44.0 | 0.22 | -0.005 | +1.40 | 28 | 0.201 | 56 | 0.229 |  |
| loc / abc | 53 | 43.4 | 0.206 | 0.225 | -0.09 | 15 | -0.333 | 38 | 0.419 |  |
| no loc / harm_vol_abcd | 30 | 43.3 | 0.206 | 0.29 | -0.24 | 10 | -0.4 | 20 | 0.51 |  |
| grade A+ / dbl | 121 | 47.1 | 0.2 | 0.046 | +1.19 | 44 | 0.21 | 77 | 0.194 |  |
| grade A+ / ew_r2_d1 | 106 | 45.3 | 0.199 | 0.012 | +1.17 | 46 | -0.185 | 60 | 0.494 |  |

## Conflicts (pointing opposite ways on the same bar)

| a | b | together | opposite | % |
|---|---|---|---|---|
| sweep | vwap | 6626 | 4095 | 61.8 |
| level | vwap | 7986 | 4065 | 50.9 |
| ema_stack | sweep | 3446 | 2571 | 74.6 |
| ema_stack | level | 3869 | 2216 | 57.3 |
| macd_div | vwap | 2152 | 1746 | 81.1 |
| ohl_open | vwap | 4077 | 1694 | 41.6 |
| fvg | vwap | 4387 | 1665 | 38.0 |
| msb_ob | vwap | 2816 | 1509 | 53.6 |
| level | sweep | 3617 | 1505 | 41.6 |
| fib | vwap | 2995 | 1499 | 50.1 |
| judas | level | 2796 | 1462 | 52.3 |
| rsi_div | vwap | 1829 | 1459 | 79.8 |
| level | ma_cross | 2417 | 1330 | 55.0 |
| liqline | vwap | 3564 | 1315 | 36.9 |
| judas | sweep | 2096 | 1309 | 62.5 |
| tlbreak | vwap | 2654 | 1298 | 48.9 |
| ma_cross | sweep | 2021 | 1297 | 64.2 |
| ob | vwap | 2431 | 1277 | 52.5 |
| smt | vwap | 2768 | 1276 | 46.1 |
| judas | vwap | 4630 | 1264 | 27.3 |
| fvg | level | 2954 | 1256 | 42.5 |
| ma_cross | vwap | 4103 | 1249 | 30.4 |
| level | ohl_open | 2203 | 1163 | 52.8 |
| cisd | vwap | 1444 | 1042 | 72.2 |
| liqline | sweep | 1869 | 999 | 53.5 |

## Confluence: more agreeing families = better?

| agreeing families | n | win % | avg R |
|---|---|---|---|
| 1 families | 37 | 37.8 | 0.039 |
| 2 families | 436 | 37.8 | 0.013 |
| 2 families (with opposition) | 1328 | 38.6 | 0.014 |
| 3 families | 1120 | 38.9 | 0.024 |
| 3 families (with opposition) | 4730 | 38.2 | 0.005 |
| 4+ families | 962 | 36.0 | -0.066 |
| 4+ families (with opposition) | 4349 | 40.1 | 0.046 |

## Gann time cycles: another swing pivot within +-2 bars of pivot + 30/45/60/90/120/144/180 bars vs ordinary offsets

| tf | Gann hit % | Gann tries | ordinary hit % | ordinary tries | difference (sigma) |
|---|---|---|---|---|---|
| 1m | 80.4 | 26147 | 80.2 | 362177 | +0.6 |
| 1m shapes 120/180/240/360 deg | 77.1 | 11598 | 76.7 | 11568 | +1.1 |
| 15m | 65.8 | 20591 | 65.2 | 285561 | +1.9 |
| 15m shapes 120/180/240/360 deg | 63.6 | 10563 | 63.5 | 10477 | +0.3 |
| 1h | 57.4 | 15937 | 57.4 | 220569 | +0.1 |
| 1h shapes 120/180/240/360 deg | 56.1 | 8760 | 56.9 | 8747 | -1.4 |
| 4h | 56.1 | 12079 | 57.3 | 166757 | -2.7 |
| 4h shapes 120/180/240/360 deg | 56.8 | 6814 | 56.4 | 6822 | +0.6 |
| 1d | 55.1 | 3293 | 55.4 | 44343 | -0.3 |
| 1d shapes 120/180/240/360 deg | 57.1 | 2082 | 56.4 | 2091 | +0.6 |

Rough sigma (overlapping tries). Above +3 on several timeframes would be evidence for Gann timing; around 0 = ordinary offsets. Random-walk self-tests: fixed counts -1.2; shapes (control = same points with the cycle length of another swing) +0.4 to +2.5 over 4 seeds, so only > +3 on several timeframes counts.

## Gann zone trades OUT OF SAMPLE (walk-forward: grid refitted on everything before each 10 % slice of the last half, traded only in that slice; Workspace rule incl. time stop)

| tf | trades | win % | avg R | random-direction avg R | difference (t) |
|---|---|---|---|---|---|
| 15m | 92 | 20.7 | -0.031 | -0.116 | +0.26 |
| 1d | 54 | 38.9 | +0.000 | +0.464 | -1.80 |
| 1h | 102 | 23.5 | -0.047 | -0.124 | +0.31 |
| 4h | 102 | 34.3 | +0.109 | +0.101 | +0.04 |

Random-walk self-test (walk-forward, 6 x 5000 bars): +0.07R vs random -0.02R, t +0.65 (198 trades) - so only t > +3 with n >= 100 on several timeframes counts as evidence. No costs.

## Gann astro: lunar phase (daily bars, all symbols pooled; Dichev & Janes 2001 found new-moon days about twice the full-moon days)

| window | days | mean daily return % |
|---|---|---|
| 15 days around new moon | 2383 | -0.114 |
| 15 days around full moon | 2445 | 0.024 |

Difference t = -1.74 (|t| > 2 would be a hint, > 3 evidence; overlapping symbols are correlated, so this is generous).

## Exit variants on the SAME entries (RR and break-even stop)

Which target / exit gives the best expectancy. Break-even break = win rate needed = 1/(1+RR). t = mean R vs 0 (paired across the same entries, roughly). Only the totals below are for the whole pool; per-detector rows are in the JSON.

Costs: 0.1R per trade assumed (net column = avg R - costs). Costs are a planning estimate, not measured.

| exit | n | win % | avg R | net avg R (after costs) | total R | t |
|---|---|---|---|---|---|---|
| rr1.0 | 65718 | 49.7 | -0.005 | -0.105 | -337.5 | -1.33 |
| rr1.5 | 65718 | 40.8 | 0.006 | -0.094 | 391.7 | +1.27 |
| rr2.0 | 65718 | 35.5 | 0.019 | -0.081 | 1245.0 | +3.52 |
| rr3.0 | 65718 | 30.2 | 0.055 | -0.045 | 3622.2 | +8.51 |
| rr1.5_be | 65718 | 34.9 | 0.011 | -0.089 | 724.4 | +2.53 |
| rr2.0_be | 65718 | 27.8 | 0.027 | -0.073 | 1787.6 | +5.65 |
| rr1.5_h16 | 65718 | 42.7 | 0.011 | -0.089 | 724.0 | +2.50 |
| rr2.0_h16 | 65718 | 39.4 | 0.022 | -0.078 | 1424.9 | +4.42 |
| pt_1.5_3 | 65718 | 49.7 | 0.04 | -0.06 | 2660.6 | +8.91 |
| pt_1.0_3 | 65718 | 49.7 | 0.031 | -0.069 | 2011.5 | +7.20 |
| pt_1.5_5 | 65718 | 49.7 | 0.054 | -0.046 | 3547.4 | +11.51 |
| trail_only | 65718 | 49.7 | 0.093 | -0.007 | 6127.0 | +17.26 |

## Exit variant x timeframe x trend (is the htf sign flip caused by the exit? docs/PREREG_2026-11-01.md)

Same entries, every detector pooled. If 'with' stays below 'against' on 1h / 1m under every exit, the exit is not the cause.

| tf | exit | with n | with avg R | with t | against n | against avg R | against t |
|---|---|---|---|---|---|---|---|
| 15m | rr1.0 | 10548 | -0.016 | -1.66 | 7297 | 0.011 | +0.93 |
| 15m | rr1.5 | 10548 | 0.001 | +0.09 | 7297 | 0.018 | +1.25 |
| 15m | rr2.0 | 10548 | -0.005 | -0.40 | 7297 | 0.045 | +2.70 |
| 15m | rr3.0 | 10548 | 0.056 | +3.38 | 7297 | 0.075 | +3.72 |
| 15m | rr1.5_be | 10548 | 0.002 | +0.21 | 7297 | 0.041 | +3.10 |
| 15m | rr2.0_be | 10548 | 0.002 | +0.21 | 7297 | 0.068 | +4.61 |
| 15m | rr1.5_h16 | 10548 | -0.003 | -0.30 | 7297 | 0.029 | +2.18 |
| 15m | rr2.0_h16 | 10548 | -0.013 | -1.09 | 7297 | 0.044 | +2.99 |
| 15m | pt_1.5_3 | 10548 | 0.023 | +2.06 | 7297 | 0.075 | +5.39 |
| 15m | pt_1.0_3 | 10548 | 0.013 | +1.25 | 7297 | 0.058 | +4.51 |
| 15m | pt_1.5_5 | 10548 | 0.032 | +2.78 | 7297 | 0.092 | +6.36 |
| 15m | trail_only | 10548 | 0.06 | +4.56 | 7297 | 0.139 | +8.33 |
| 1d | rr1.0 | 2235 | -0.053 | -2.58 | 1551 | 0.166 | +6.79 |
| 1d | rr1.5 | 2235 | -0.051 | -2.12 | 1551 | 0.247 | +8.24 |
| 1d | rr2.0 | 2235 | -0.055 | -2.08 | 1551 | 0.325 | +9.53 |
| 1d | rr3.0 | 2235 | 0.02 | +0.63 | 1551 | 0.398 | +9.91 |
| 1d | rr1.5_be | 2235 | -0.055 | -2.40 | 1551 | 0.186 | +6.68 |
| 1d | rr2.0_be | 2235 | -0.063 | -2.55 | 1551 | 0.251 | +7.96 |
| 1d | rr1.5_h16 | 2235 | -0.033 | -1.39 | 1551 | 0.212 | +7.29 |
| 1d | rr2.0_h16 | 2235 | -0.023 | -0.87 | 1551 | 0.285 | +8.66 |
| 1d | pt_1.5_3 | 2235 | -0.04 | -1.70 | 1551 | 0.231 | +7.86 |
| 1d | pt_1.0_3 | 2235 | -0.038 | -1.72 | 1551 | 0.216 | +7.95 |
| 1d | pt_1.5_5 | 2235 | -0.041 | -1.74 | 1551 | 0.251 | +8.20 |
| 1d | trail_only | 2235 | -0.025 | -0.97 | 1551 | 0.306 | +8.55 |
| 1h | rr1.0 | 10081 | -0.002 | -0.19 | 7407 | -0.005 | -0.44 |
| 1h | rr1.5 | 10081 | -0.008 | -0.67 | 7407 | 0.015 | +1.04 |
| 1h | rr2.0 | 10081 | 0.004 | +0.30 | 7407 | 0.036 | +2.20 |
| 1h | rr3.0 | 10081 | 0.024 | +1.45 | 7407 | 0.044 | +2.25 |
| 1h | rr1.5_be | 10081 | -0.007 | -0.64 | 7407 | 0.011 | +0.89 |
| 1h | rr2.0_be | 10081 | 0.004 | +0.32 | 7407 | 0.038 | +2.66 |
| 1h | rr1.5_h16 | 10081 | 0.0 | +0.00 | 7407 | 0.018 | +1.41 |
| 1h | rr2.0_h16 | 10081 | 0.003 | +0.24 | 7407 | 0.037 | +2.58 |
| 1h | pt_1.5_3 | 10081 | 0.015 | +1.35 | 7407 | 0.036 | +2.71 |
| 1h | pt_1.0_3 | 10081 | 0.016 | +1.50 | 7407 | 0.027 | +2.14 |
| 1h | pt_1.5_5 | 10081 | 0.024 | +2.04 | 7407 | 0.041 | +3.00 |
| 1h | trail_only | 10081 | 0.05 | +3.83 | 7407 | 0.068 | +4.41 |
| 1m | rr1.0 | 7744 | -0.009 | -0.82 | 5019 | -0.024 | -1.70 |
| 1m | rr1.5 | 7744 | 0.014 | +1.01 | 5019 | -0.016 | -0.94 |
| 1m | rr2.0 | 7744 | 0.07 | +4.34 | 5019 | -0.0 | -0.01 |
| 1m | rr3.0 | 7744 | 0.167 | +8.28 | 5019 | 0.0 | +0.02 |
| 1m | rr1.5_be | 7744 | 0.023 | +1.78 | 5019 | 0.008 | +0.49 |
| 1m | rr2.0_be | 7744 | 0.075 | +5.14 | 5019 | 0.035 | +1.97 |
| 1m | rr1.5_h16 | 7744 | 0.021 | +1.60 | 5019 | -0.006 | -0.37 |
| 1m | rr2.0_h16 | 7744 | 0.07 | +4.65 | 5019 | 0.027 | +1.49 |
| 1m | pt_1.5_3 | 7744 | 0.077 | +5.59 | 5019 | 0.065 | +3.78 |
| 1m | pt_1.0_3 | 7744 | 0.058 | +4.53 | 5019 | 0.044 | +2.75 |
| 1m | pt_1.5_5 | 7744 | 0.114 | +7.71 | 5019 | 0.094 | +5.19 |
| 1m | trail_only | 7744 | 0.199 | +11.10 | 5019 | 0.17 | +7.80 |
| 4h | rr1.0 | 7917 | 0.016 | +1.39 | 5661 | -0.041 | -3.12 |
| 4h | rr1.5 | 7917 | 0.048 | +3.52 | 5661 | -0.08 | -5.12 |
| 4h | rr2.0 | 7917 | 0.046 | +3.00 | 5661 | -0.115 | -6.66 |
| 4h | rr3.0 | 7917 | 0.097 | +5.41 | 5661 | -0.157 | -8.08 |
| 4h | rr1.5_be | 7917 | 0.033 | +2.59 | 5661 | -0.045 | -3.09 |
| 4h | rr2.0_be | 7917 | 0.033 | +2.37 | 5661 | -0.063 | -4.02 |
| 4h | rr1.5_h16 | 7917 | 0.046 | +3.60 | 5661 | -0.06 | -4.05 |
| 4h | rr2.0_h16 | 7917 | 0.029 | +2.03 | 5661 | -0.07 | -4.34 |
| 4h | pt_1.5_3 | 7917 | 0.06 | +4.62 | 5661 | -0.046 | -3.16 |
| 4h | pt_1.0_3 | 7917 | 0.049 | +4.03 | 5661 | -0.044 | -3.16 |
| 4h | pt_1.5_5 | 7917 | 0.066 | +4.93 | 5661 | -0.04 | -2.66 |
| 4h | trail_only | 7917 | 0.093 | +6.23 | 5661 | -0.033 | -2.00 |

## Per market (each market alone, all timeframes, all sides; same gate, not evidence on its own)

Gate for a row to count: n >= 100, t > 3, net > 0 overall and in both halves (costs as above).

| market | key | n | avg R | net avg R | t | 1st half net | 2nd half net |
|---|---|---|---|---|---|---|---|
| HL:xyz:GOLD | judas | 282 | 0.296 | None | 3.05 | 0.073 | 0.448 |
| HL:xyz:GOLD | ohl_break | 56 | 0.224 | None | 2.66 | 0.279 | 0.191 |
| HL:xyz:GOLD | pa_star | 4 | 0.207 | None | 2.07 | 0.856 | -0.009 |
| HL:xyz:GOLD | wavec | 21 | 0.754 | None | 2.01 | 0.75 | 0.758 |
| HL:xyz:GOLD | breakout | 89 | 0.208 | None | 1.95 | 0.149 | 0.25 |
| HL:xyz:SILVER | ema_stack | 432 | 0.138 | None | 1.83 | 0.211 | 0.087 |
| HL:xyz:SILVER | ew3 | 84 | 0.22 | None | 1.65 | 0.161 | 0.258 |
| HL:xyz:SILVER | judas | 300 | 0.181 | None | 1.47 | 0.394 | 0.043 |
| HL:xyz:SILVER | pa_inside | 21 | 0.31 | None | 1.45 | 0.25 | 0.333 |
| HL:xyz:SILVER | dbl | 61 | 0.252 | None | 1.26 | 0.3 | 0.21 |
| HL:xyz:CL | po3 | 7 | 1.143 | None | 2.83 | 1.5 | 1.0 |
| HL:xyz:CL | sweep | 325 | 0.047 | None | 2.37 | -0.065 | 0.137 |
| HL:xyz:CL | vwap | 623 | 0.086 | None | 2.34 | 0.038 | 0.121 |
| HL:xyz:CL | ohl_open | 275 | 0.132 | None | 2.2 | 0.273 | 0.036 |
| HL:xyz:CL | ema_stack | 419 | 0.076 | None | 1.96 | 0.091 | 0.065 |
| HL:xyz:BRENTOIL | ew3 | 101 | 0.191 | None | 2.51 | 0.316 | 0.115 |
| HL:xyz:BRENTOIL | zombie | 85 | 0.319 | None | 2.47 | 0.195 | 0.424 |
| HL:xyz:BRENTOIL | judas | 226 | 0.174 | None | 2.36 | 0.212 | 0.143 |
| HL:xyz:BRENTOIL | ema_stack | 402 | 0.148 | None | 2.13 | 0.087 | 0.197 |
| HL:xyz:BRENTOIL | fib | 192 | 0.041 | None | 2.1 | 0.028 | 0.05 |
| HL:xyz:EUR | ote | 57 | 0.365 | None | 2.42 | 0.666 | 0.129 |
| HL:xyz:EUR | crt | 71 | 0.041 | None | 1.25 | 0.131 | -0.021 |
| HL:xyz:EUR | kzs | 5 | 0.5 | None | 1.0 | 1.5 | 0.25 |
| HL:xyz:EUR | harm_vol_abcd | 4 | -0.105 | None | 1.0 | None | -0.105 |
| HL:xyz:EUR | turtle55 | 5 | 0.801 | None | 1.0 | -1.0 | 1.251 |
| HL:xyz:JPY | sma1040 | 6 | 0.548 | None | 2.24 | 1.5 | 0.358 |
| HL:xyz:JPY | ote | 69 | 0.197 | None | 2.03 | 0.297 | 0.11 |
| HL:xyz:JPY | harm_vol_deepcrab | 3 | 1.198 | None | 1.87 | 1.5 | 0.594 |
| HL:xyz:JPY | rsi_div | 85 | 0.091 | None | 1.77 | 0.009 | 0.157 |
| HL:xyz:JPY | pa_pin | 23 | 0.259 | None | 1.73 | 0.269 | 0.25 |
| HL:xyz:GBP | wavec | 13 | 0.538 | None | 1.48 | 0.667 | 0.5 |
| HL:xyz:GBP | pa_pin | 15 | 0.167 | None | 1.38 | 0.071 | 0.25 |
| HL:xyz:GBP | sess_amd | 33 | 0.136 | None | 1.0 | 0.0 | 0.196 |
| HL:xyz:GBP | crt | 51 | -0.003 | None | 0.81 | 0.098 | -0.062 |
| HL:xyz:GBP | ew_r2_d1 | 7 | 0.429 | None | 0.55 | 0.25 | 0.667 |
| HL:xyz:SP500 | macd_div | 123 | 0.209 | None | 3.21 | 0.355 | 0.086 |
| HL:xyz:SP500 | breaker | 36 | 0.319 | None | 2.47 | 0.346 | 0.304 |
| HL:xyz:SP500 | harm_vol_abcd | 6 | 1.083 | None | 2.24 | 1.5 | 1.0 |
| HL:xyz:SP500 | tlbreak | 202 | 0.189 | None | 1.92 | 0.141 | 0.235 |
| HL:xyz:SP500 | ote | 66 | 0.222 | None | 1.82 | 0.493 | 0.077 |
| HL:xyz:XYZ100 | tlbreak | 195 | 0.111 | None | 2.39 | 0.179 | 0.068 |
| HL:xyz:XYZ100 | kzs | 6 | 0.667 | None | 2.24 | 0.875 | 0.25 |
| HL:xyz:XYZ100 | wavec | 22 | 0.868 | None | 2.18 | 0.591 | 1.146 |
| HL:xyz:XYZ100 | ob | 144 | 0.055 | None | 1.62 | 0.121 | 0.009 |
| HL:xyz:XYZ100 | ew_r2_d2 | 25 | 0.144 | None | 1.48 | -0.5 | 0.573 |
| BTC-USDT | harm_fiveo | 3 | 0.667 | None | 1.0 | 1.5 | 0.25 |
| BTC-USDT | harm_shark | 5 | 0.0 | None | 1.0 | -1.0 | 0.25 |
| BTC-USDT | harm_vol_abcd | 7 | 0.071 | None | 1.0 | -1.0 | 0.25 |
| BTC-USDT | donch | 279 | 0.066 | None | 0.71 | -0.126 | 0.197 |
| BTC-USDT | cisd | 92 | 0.21 | None | 0.56 | 0.341 | 0.105 |
| ETH-USDT | dbl | 58 | 0.242 | None | 2.7 | 0.056 | 0.417 |
| ETH-USDT | unicorn | 49 | 0.182 | None | 1.9 | 0.4 | 0.066 |
| ETH-USDT | tlbreak | 252 | 0.085 | None | 1.71 | 0.174 | 0.019 |
| ETH-USDT | ew5 | 16 | -0.116 | None | 1.32 | -0.661 | 0.429 |
| ETH-USDT | donch | 285 | 0.145 | None | 1.0 | 0.079 | 0.195 |
| SOL-USDT | fvg | 240 | 0.116 | None | 2.44 | 0.086 | 0.134 |
| SOL-USDT | ema_stack | 458 | 0.065 | None | 1.49 | 0.071 | 0.06 |
| SOL-USDT | judas | 257 | 0.108 | None | 1.43 | 0.126 | 0.094 |
| SOL-USDT | abc | 10 | 0.428 | None | 1.3 | 0.071 | 0.667 |
| SOL-USDT | sma1040 | 14 | 0.598 | None | 1.11 | 1.0 | 0.375 |
