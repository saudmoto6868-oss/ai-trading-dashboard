# Strategy lab - real candles (2026-12-04)

Symbols: HL:xyz:GOLD, HL:xyz:SILVER, HL:xyz:CL, HL:xyz:BRENTOIL, HL:xyz:EUR, HL:xyz:JPY, HL:xyz:GBP, HL:xyz:SP500, HL:xyz:XYZ100, BTC-USDT, ETH-USDT, SOL-USDT · timeframes: 1m, 15m, 1h, 4h, 1d · stop 1.5 ATR, target 1.5R, break-even win rate 40% · avg R has no costs; the net column takes 0.1R per trade off (planning estimate) · n < 30 = not evidence.

## Every detector on its own (all timeframes)

| rank | key | school | n | win % | avg R | net avg R | random win % | random avg R | edge |
|---|---|---|---|---|---|---|---|---|---|
| 1 | sma1040 | Trend (hedge fund) | 52 | 61.5 | 0.664 | 0.564 | 30.8 | -0.041 | YES |
| 2 | turtle55 | Trend (hedge fund) | 89 | 44.9 | 0.263 | 0.163 | 43.8 | 0.216 |  |
| 3 | wavec | Elliott wave | 177 | 45.8 | 0.23 | 0.13 | 41.8 | 0.116 |  |
| 4 | dbl | Chart patterns (range) | 656 | 43.6 | 0.123 | 0.023 | 42.8 | 0.106 |  |
| 5 | ew_r2_d2 | Elliott wave | 329 | 39.2 | 0.103 | 0.003 | 39.8 | 0.105 |  |
| 6 | harm_abcd | Harmonic: AB=CD | 97 | 42.3 | 0.086 | -0.014 | 38.1 | -0.008 |  |
| 7 | abc | Elliott wave | 129 | 40.3 | 0.084 | -0.016 | 40.3 | 0.076 |  |
| 8 | harm_vol_abcd | Harmonic: Abcd (vol swings) | 88 | 40.9 | 0.079 | -0.021 | 36.4 | -0.022 |  |
| 9 | m2022 | SMC / ICT | 656 | 41.2 | 0.074 | -0.026 | 39.2 | 0.042 |  |
| 10 | ew_r2_d1 | Elliott wave | 592 | 40.2 | 0.073 | -0.027 | 37.7 | 0.024 |  |
| 11 | wyck | Wyckoff | 174 | 40.8 | 0.07 | -0.03 | 36.8 | -0.036 |  |
| 12 | breakout | Levels / breakouts | 1003 | 41.8 | 0.068 | -0.032 | 40.5 | 0.042 |  |
| 13 | ew_r3_d1 | Elliott wave | 270 | 37.4 | 0.059 | -0.041 | 34.1 | -0.027 |  |
| 14 | ew3 | Elliott wave | 1013 | 41.1 | 0.057 | -0.043 | 37.4 | -0.033 |  |
| 15 | judas | Time (sessions) | 2526 | 40.9 | 0.041 | -0.059 | 39.4 | 0.011 |  |
| 16 | fvg | SMC / ICT | 3125 | 40.0 | 0.041 | -0.059 | 38.8 | 0.009 |  |
| 17 | pa_engulf | Price action | 292 | 40.1 | 0.04 | -0.06 | 41.8 | 0.076 |  |
| 18 | donch | Trend (hedge fund) | 2758 | 39.3 | 0.033 | -0.067 | 38.0 | -0.001 |  |
| 19 | po3 | Time (sessions) | 134 | 37.3 | 0.031 | -0.069 | 29.1 | -0.194 |  |
| 20 | zombie | Liquidity | 889 | 39.7 | 0.029 | -0.071 | 38.5 | 0.004 |  |
| 21 | ema_stack | Trend (MA) | 4987 | 39.5 | 0.028 | -0.072 | 38.2 | 0.001 |  |
| 22 | tlbreak | Levels / breakouts | 2233 | 39.3 | 0.028 | -0.072 | 37.1 | -0.027 |  |
| 23 | fib | Fibonacci | 2287 | 39.2 | 0.026 | -0.074 | 38.5 | 0.009 |  |
| 24 | vwap | Trend (MA) | 7435 | 39.2 | 0.025 | -0.075 | 38.5 | 0.006 |  |
| 25 | ohl_open | Levels / breakouts | 3149 | 39.4 | 0.023 | -0.077 | 39.7 | 0.033 |  |
| 26 | liqline | Liquidity | 2696 | 39.0 | 0.021 | -0.079 | 37.9 | -0.003 |  |
| 27 | ote | Fibonacci | 805 | 39.1 | 0.019 | -0.081 | 36.6 | -0.042 |  |
| 28 | ma_cross | Trend (MA) | 2754 | 39.0 | 0.017 | -0.083 | 38.3 | 0.001 |  |
| 29 | harm_abcd_tight | Harmonic: AB=CD | 30 | 40.0 | 0.0 | -0.1 | 30.0 | -0.25 |  |
| 30 | ew5 | Elliott wave | 214 | 37.4 | -0.014 | -0.114 | 32.2 | -0.092 |  |
| 31 | ob | SMC / ICT | 1518 | 37.3 | -0.019 | -0.119 | 39.5 | 0.037 |  |
| 32 | ohl_break | Levels / breakouts | 737 | 38.4 | -0.02 | -0.12 | 41.4 | 0.068 |  |
| 33 | pa_star | Price action | 51 | 39.2 | -0.02 | -0.12 | 19.6 | -0.51 |  |
| 34 | ew_r3_v | Elliott wave | 392 | 36.0 | -0.03 | -0.13 | 39.5 | 0.052 |  |
| 35 | cisd | SMC / ICT | 1028 | 37.0 | -0.032 | -0.132 | 39.3 | 0.013 |  |
| 36 | msb_ob | SMC / ICT | 1865 | 36.9 | -0.032 | -0.132 | 37.8 | -0.012 |  |
| 37 | sweep | Liquidity | 3717 | 36.6 | -0.034 | -0.134 | 38.0 | -0.003 |  |
| 38 | level | Levels / breakouts | 4892 | 37.2 | -0.035 | -0.135 | 38.8 | 0.004 |  |
| 39 | rsi_div | Momentum / divergence | 1177 | 36.5 | -0.035 | -0.135 | 39.4 | 0.036 |  |
| 40 | sess_amd | Time (sessions) | 600 | 37.5 | -0.038 | -0.138 | 35.0 | -0.104 |  |
| 41 | macd_div | Momentum / divergence | 1419 | 36.4 | -0.044 | -0.144 | 39.5 | 0.034 |  |
| 42 | crt | Liquidity | 888 | 35.0 | -0.059 | -0.159 | 37.5 | -0.003 |  |
| 43 | ew_r2_v | Elliott wave | 860 | 34.4 | -0.062 | -0.162 | 34.7 | -0.063 |  |
| 44 | unicorn | SMC / ICT | 412 | 34.7 | -0.063 | -0.163 | 34.0 | -0.091 |  |
| 45 | pa_pin | Price action | 246 | 35.0 | -0.074 | -0.174 | 35.0 | -0.072 |  |
| 46 | pa_inside | Price action | 333 | 36.0 | -0.078 | -0.178 | 41.7 | 0.068 |  |
| 47 | smt | Intermarket (SMT) | 1740 | 34.5 | -0.094 | -0.194 | 39.0 | 0.027 |  |
| 48 | ew_r3_d2 | Elliott wave | 129 | 31.0 | -0.094 | -0.194 | 25.6 | -0.193 |  |
| 49 | kzs | Time (sessions) | 55 | 34.5 | -0.11 | -0.21 | 41.8 | 0.045 |  |
| 50 | rect | Chart patterns (range) | 38 | 34.2 | -0.114 | -0.214 | 39.5 | -0.013 |  |
| 51 | breaker | SMC / ICT | 371 | 31.8 | -0.135 | -0.235 | 34.2 | -0.091 |  |
| 52 | orb | Time (sessions) | 174 | 31.0 | -0.224 | -0.324 | 36.2 | -0.09 |  |
| 53 | harm_crab_tight | Harmonic: Crab | 1 | 100.0 | 1.5 | 1.4 | 100.0 | 1.5 |  |
| 54 | harm_gartley_tight | Harmonic: Gartley | 1 | 100.0 | 1.5 | 1.4 | 0.0 | -1.0 |  |
| 55 | harm_butterfly_tight | Harmonic: Butterfly | 4 | 100.0 | 1.5 | 1.4 | 25.0 | -0.375 |  |
| 56 | harm_vol_fiveo_tight | Harmonic: Fiveo (vol swings) | 3 | 66.7 | 1.17 | 1.07 | 66.7 | 0.667 |  |
| 57 | harm_vol_butterfly_tight | Harmonic: Butterfly (vol swings) | 4 | 75.0 | 0.875 | 0.775 | 75.0 | 0.875 |  |
| 58 | harm_cypher_tight | Harmonic: Cypher | 3 | 66.7 | 0.667 | 0.567 | 33.3 | -0.167 |  |
| 59 | harm_butterfly | Harmonic: Butterfly | 14 | 64.3 | 0.646 | 0.546 | 35.7 | -0.069 |  |
| 60 | harm_vol_deepcrab | Harmonic: Deepcrab (vol swings) | 7 | 42.9 | 0.572 | 0.472 | 28.6 | 0.01 |  |
| 61 | harm_vol_fiveo | Harmonic: Fiveo (vol swings) | 11 | 54.5 | 0.561 | 0.461 | 54.5 | 0.364 |  |
| 62 | harm_fiveo_tight | Harmonic: 5-0 | 3 | 33.3 | 0.337 | 0.237 | 33.3 | -0.167 |  |
| 63 | harm_crab | Harmonic: Crab | 4 | 50.0 | 0.25 | 0.15 | 50.0 | 0.25 |  |
| 64 | harm_bat_tight | Harmonic: Bat | 4 | 50.0 | 0.25 | 0.15 | 25.0 | -0.375 |  |
| 65 | harm_vol_threedrives | Harmonic: Threedrives (vol swings) | 8 | 50.0 | 0.25 | 0.15 | 50.0 | 0.491 |  |
| 66 | harm_vol_cypher_tight | Harmonic: Cypher (vol swings) | 2 | 50.0 | 0.25 | 0.15 | 50.0 | 0.25 |  |
| 67 | harm_vol_butterfly | Harmonic: Butterfly (vol swings) | 14 | 42.9 | 0.247 | 0.147 | 50.0 | 0.289 |  |
| 68 | harm_fiveo | Harmonic: 5-0 | 8 | 37.5 | 0.208 | 0.108 | 25.0 | -0.375 |  |
| 69 | harm_vol_cypher | Harmonic: Cypher (vol swings) | 13 | 46.2 | 0.154 | 0.054 | 46.2 | 0.154 |  |
| 70 | harm_shark | Harmonic: Shark | 17 | 41.2 | 0.029 | -0.071 | 41.2 | 0.029 |  |
| 71 | harm_vol_crab | Harmonic: Crab (vol swings) | 5 | 40.0 | 0.0 | -0.1 | 20.0 | -0.5 |  |
| 72 | harm_shark_tight | Harmonic: Shark | 10 | 40.0 | 0.0 | -0.1 | 20.0 | -0.5 |  |
| 73 | harm_vol_abcd_tight | Harmonic: Abcd (vol swings) | 20 | 35.0 | -0.011 | -0.111 | 40.0 | 0.114 |  |
| 74 | harm_cypher | Harmonic: Cypher | 13 | 38.5 | -0.038 | -0.138 | 38.5 | -0.038 |  |
| 75 | harm_bat | Harmonic: Bat | 8 | 37.5 | -0.062 | -0.162 | 37.5 | -0.062 |  |
| 76 | harm_vol_gartley | Harmonic: Gartley (vol swings) | 8 | 37.5 | -0.062 | -0.162 | 25.0 | -0.375 |  |
| 77 | harm_gartley | Harmonic: Gartley | 10 | 30.0 | -0.118 | -0.218 | 20.0 | -0.368 |  |
| 78 | harm_deepcrab | Harmonic: Deep Crab | 3 | 33.3 | -0.167 | -0.267 | 0.0 | -1.0 |  |
| 79 | harm_vol_threedrives_tight | Harmonic: Threedrives (vol swings) | 3 | 33.3 | -0.167 | -0.267 | 33.3 | 0.476 |  |
| 80 | harm_vol_shark | Harmonic: Shark (vol swings) | 20 | 30.0 | -0.25 | -0.35 | 45.0 | 0.125 |  |
| 81 | harm_vol_shark_tight | Harmonic: Shark (vol swings) | 15 | 26.7 | -0.333 | -0.433 | 26.7 | -0.333 |  |
| 82 | harm_threedrives | Harmonic: Three Drives | 6 | 16.7 | -0.583 | -0.683 | 0.0 | -0.679 |  |
| 83 | harm_threedrives_tight | Harmonic: Three Drives | 4 | 0.0 | -1.0 | -1.1 | 0.0 | -0.518 |  |
| 84 | harm_vol_crab_tight | Harmonic: Crab (vol swings) | 1 | 0.0 | -1.0 | -1.1 | 0.0 | -1.0 |  |
| 85 | harm_vol_bat | Harmonic: Bat (vol swings) | 5 | 0.0 | -1.0 | -1.1 | 40.0 | 0.0 |  |
| 86 | harm_vol_altbat | Harmonic: Altbat (vol swings) | 2 | 0.0 | -1.0 | -1.1 | 0.0 | -1.0 |  |
| 87 | harm_vol_bat_tight | Harmonic: Bat (vol swings) | 2 | 0.0 | -1.0 | -1.1 | 50.0 | 0.25 |  |

## Stop study: where should the stop sit? (same entries, target fixed at 2.25 ATR, results in ATR, cost 0.15 ATR)

| group | stop | n | target hit % | stopped % | avg ATR | net ATR | mirror avg ATR | t (net vs 0) |
|---|---|---|---|---|---|---|---|---|
| all | 1.0 ATR | 64537 | 31.1 | 67.1 | 0.037 | -0.113 | 0.044 | -19.04 |
| all | 1.5 ATR | 64537 | 38.5 | 57.8 | 0.011 | -0.139 | 0.018 | -19.49 |
| all | 2.0 ATR | 64537 | 44.2 | 49.8 | 0.003 | -0.147 | 0.0 | -18.02 |
| all | 2.5 ATR | 64537 | 48.1 | 43.8 | -0.023 | -0.173 | -0.021 | -19.15 |
| all | 3.0 ATR | 64537 | 51.0 | 38.5 | -0.04 | -0.19 | -0.044 | -19.39 |
| 1m | 1.0 ATR | 12508 | 32.9 | 66.5 | 0.078 | -0.072 | 0.09 | -5.31 |
| 1m | 1.5 ATR | 12508 | 40.6 | 58.6 | 0.036 | -0.114 | 0.027 | -6.93 |
| 1m | 2.0 ATR | 12508 | 47.0 | 51.6 | 0.025 | -0.125 | -0.02 | -6.63 |
| 1m | 2.5 ATR | 12508 | 51.4 | 46.6 | -0.013 | -0.163 | -0.07 | -7.74 |
| 1m | 3.0 ATR | 12508 | 55.2 | 41.8 | -0.022 | -0.172 | -0.128 | -7.50 |
| 15m | 1.0 ATR | 17810 | 31.5 | 67.5 | 0.038 | -0.112 | 0.053 | -9.92 |
| 15m | 1.5 ATR | 17810 | 39.3 | 58.9 | 0.007 | -0.143 | 0.034 | -10.43 |
| 15m | 2.0 ATR | 17810 | 45.3 | 51.4 | -0.006 | -0.156 | 0.032 | -9.94 |
| 15m | 2.5 ATR | 17810 | 49.3 | 46.2 | -0.046 | -0.196 | 0.01 | -11.23 |
| 15m | 3.0 ATR | 17810 | 52.3 | 41.7 | -0.096 | -0.246 | -0.009 | -12.91 |
| 1h | 1.0 ATR | 17250 | 30.2 | 67.7 | 0.01 | -0.14 | 0.043 | -12.34 |
| 1h | 1.5 ATR | 17250 | 37.9 | 57.7 | -0.005 | -0.155 | 0.027 | -11.31 |
| 1h | 2.0 ATR | 17250 | 43.7 | 49.9 | -0.015 | -0.165 | 0.02 | -10.49 |
| 1h | 2.5 ATR | 17250 | 47.8 | 44.3 | -0.046 | -0.196 | 0.005 | -11.21 |
| 1h | 3.0 ATR | 17250 | 51.2 | 39.4 | -0.058 | -0.208 | -0.011 | -10.93 |
| 4h | 1.0 ATR | 13141 | 30.6 | 67.2 | 0.032 | -0.118 | 0.018 | -9.06 |
| 4h | 1.5 ATR | 13141 | 37.2 | 57.6 | -0.006 | -0.156 | 0.001 | -9.96 |
| 4h | 2.0 ATR | 13141 | 42.3 | 48.6 | -0.006 | -0.156 | -0.016 | -8.80 |
| 4h | 2.5 ATR | 13141 | 45.5 | 40.4 | -0.001 | -0.151 | -0.02 | -7.76 |
| 4h | 3.0 ATR | 13141 | 47.8 | 33.4 | 0.019 | -0.131 | -0.023 | -6.31 |
| 1d | 1.0 ATR | 3828 | 29.0 | 64.1 | 0.047 | -0.103 | -0.058 | -4.36 |
| 1d | 1.5 ATR | 3828 | 35.5 | 50.6 | 0.079 | -0.071 | -0.066 | -2.52 |
| 1d | 2.0 ATR | 3828 | 38.8 | 40.0 | 0.091 | -0.059 | -0.116 | -1.91 |
| 1d | 2.5 ATR | 3828 | 41.0 | 32.4 | 0.085 | -0.065 | -0.118 | -1.94 |
| 1d | 3.0 ATR | 3828 | 41.9 | 27.0 | 0.046 | -0.104 | -0.146 | -2.90 |

| group | question | n | value |
|---|---|---|---|
| all | stopped at 1.5 ATR, target reached later | 47505 | 32.0 % reached it later (mirror direction 32.1 %); 73.6 % of all trades were stopped |
| all | MAE of trades that reached the target (ATR) | 40464 | p50 1.01 · p75 2.35 · p90 4.62 |
| 1m | stopped at 1.5 ATR, target reached later | 9742 | 37.3 % reached it later (mirror direction 35.4 %); 77.9 % of all trades were stopped |
| 1m | MAE of trades that reached the target (ATR) | 8785 | p50 1.13 · p75 2.68 · p90 4.91 |
| 15m | stopped at 1.5 ATR, target reached later | 13905 | 35.1 % reached it later (mirror direction 36.8 %); 78.1 % of all trades were stopped |
| 15m | MAE of trades that reached the target (ATR) | 11985 | p50 1.12 · p75 2.68 · p90 5.77 |
| 1h | stopped at 1.5 ATR, target reached later | 12908 | 33.7 % reached it later (mirror direction 34.5 %); 74.8 % of all trades were stopped |
| 1h | MAE of trades that reached the target (ATR) | 10987 | p50 1.1 · p75 2.5 · p90 4.69 |
| 4h | stopped at 1.5 ATR, target reached later | 8843 | 23.2 % reached it later (mirror direction 22.8 %); 67.3 % of all trades were stopped |
| 4h | MAE of trades that reached the target (ATR) | 7044 | p50 0.82 · p75 1.78 · p90 3.16 |
| 1d | stopped at 1.5 ATR, target reached later | 2107 | 13.4 % reached it later (mirror direction 11.9 %); 55.0 % of all trades were stopped |
| 1d | MAE of trades that reached the target (ATR) | 1663 | p50 0.71 · p75 1.24 · p90 2.01 |

Reading: a stop that is never reached only helps if the AVERAGE (net ATR) goes up, not just the target-hit share; compare with the mirror column (the opposite direction on the same bars).


## Pre-registered tests (signals after the freeze date only; docs/PREREG_2026-11-01.md)

| hypothesis | n | win % | avg R | net avg R | t vs random | net 1st half (n) | net 2nd half (n) | PASS |
|---|---|---|---|---|---|---|---|---|
| H1 sess_amd + loc | 153 | 34.0 | -0.124 | -0.224 | -1.36 | -0.127 (76) | -0.321 (77) |  |
| H2 ohl_open + Late 20-24 | 341 | 40.5 | 0.038 | -0.062 | -0.32 | -0.065 (170) | -0.059 (171) |  |

Gate: n >= 100, t > 3.0, net > 0 overall and in both time halves. Under n = 100 it is not evidence, whatever the numbers say.


## Schools of analysis (all their detectors pooled)

| rank | school | n | avg R |
|---|---|---|---|
| 1 | Harmonic: Butterfly | 18 | 0.836 |
| 2 | Harmonic: Fiveo (vol swings) | 14 | 0.692 |
| 3 | Harmonic: Deepcrab (vol swings) | 7 | 0.572 |
| 4 | Harmonic: Crab | 5 | 0.5 |
| 5 | Harmonic: Butterfly (vol swings) | 18 | 0.387 |
| 6 | Harmonic: 5-0 | 11 | 0.243 |
| 7 | Harmonic: Cypher (vol swings) | 15 | 0.167 |
| 8 | Harmonic: Threedrives (vol swings) | 11 | 0.136 |
| 9 | Chart patterns (range) | 694 | 0.11 |
| 10 | Harmonic: Cypher | 16 | 0.094 |
| 11 | Wyckoff | 174 | 0.07 |
| 12 | Harmonic: AB=CD | 127 | 0.066 |
| 13 | Harmonic: Abcd (vol swings) | 108 | 0.062 |
| 14 | Trend (hedge fund) | 2899 | 0.051 |
| 15 | Harmonic: Bat | 12 | 0.042 |
| 16 | Elliott wave | 4105 | 0.03 |
| 17 | Harmonic: Gartley | 11 | 0.029 |
| 18 | Trend (MA) | 15176 | 0.025 |
| 19 | Fibonacci | 3092 | 0.024 |
| 20 | Harmonic: Shark | 27 | 0.018 |
| 21 | Time (sessions) | 3489 | 0.011 |
| 22 | Levels / breakouts | 12014 | 0.001 |
| 23 | SMC / ICT | 8975 | -0.002 |
| 24 | Liquidity | 8190 | -0.012 |
| 25 | Price action | 922 | -0.036 |
| 26 | Momentum / divergence | 2596 | -0.04 |
| 27 | Harmonic: Gartley (vol swings) | 8 | -0.062 |
| 28 | Intermarket (SMT) | 1740 | -0.094 |
| 29 | Harmonic: Crab (vol swings) | 6 | -0.167 |
| 30 | Harmonic: Deep Crab | 3 | -0.167 |
| 31 | Harmonic: Shark (vol swings) | 35 | -0.286 |
| 32 | Harmonic: Three Drives | 10 | -0.75 |
| 33 | Harmonic: Bat (vol swings) | 7 | -1.0 |
| 34 | Harmonic: Altbat (vol swings) | 2 | -1.0 |

## Best timeframe per detector (n >= 30)

| key | tf | n | win % | avg R | net avg R |
|---|---|---|---|---|---|
| abc | 15m | 43 | 30.2 | -0.208 | -0.308 |
| breaker | 15m | 87 | 37.9 | -0.028 | -0.128 |
| breakout | 1d | 54 | 48.1 | 0.304 | 0.204 |
| cisd | 4h | 204 | 44.6 | 0.183 | 0.083 |
| crt | 4h | 244 | 39.8 | 0.073 | -0.027 |
| dbl | 4h | 138 | 46.4 | 0.251 | 0.151 |
| donch | 1d | 160 | 37.5 | 0.093 | -0.007 |
| ema_stack | 1d | 296 | 38.2 | 0.109 | 0.009 |
| ew3 | 1h | 245 | 42.9 | 0.112 | 0.012 |
| ew5 | 1h | 44 | 40.9 | 0.106 | 0.006 |
| ew_r2_d1 | 1h | 177 | 48.6 | 0.252 | 0.152 |
| ew_r2_d2 | 1h | 70 | 51.4 | 0.428 | 0.328 |
| ew_r2_v | 1h | 221 | 38.9 | 0.022 | -0.078 |
| ew_r3_d1 | 15m | 56 | 51.8 | 0.297 | 0.197 |
| ew_r3_d2 | 1d | 30 | 40.0 | 0.25 | 0.15 |
| ew_r3_v | 1d | 32 | 37.5 | 0.209 | 0.109 |
| fib | 15m | 622 | 43.2 | 0.093 | -0.007 |
| fvg | 1d | 125 | 39.2 | 0.144 | 0.044 |
| harm_vol_abcd | 1h | 30 | 50.0 | 0.307 | 0.207 |
| judas | 1m | 848 | 42.3 | 0.06 | -0.04 |
| level | 4h | 843 | 37.5 | 0.005 | -0.095 |
| liqline | 1d | 159 | 39.6 | 0.211 | 0.111 |
| m2022 | 1d | 82 | 48.8 | 0.376 | 0.276 |
| ma_cross | 1d | 136 | 47.1 | 0.308 | 0.208 |
| macd_div | 1d | 75 | 48.0 | 0.318 | 0.218 |
| msb_ob | 1h | 503 | 39.6 | 0.045 | -0.055 |
| ob | 1m | 236 | 41.5 | 0.038 | -0.062 |
| ohl_break | 1d | 47 | 48.9 | 0.298 | 0.198 |
| ohl_open | 15m | 884 | 42.3 | 0.082 | -0.018 |
| orb | 15m | 169 | 30.8 | -0.231 | -0.331 |
| ote | 4h | 157 | 42.0 | 0.121 | 0.021 |
| pa_engulf | 4h | 73 | 39.7 | 0.059 | -0.041 |
| pa_inside | 4h | 70 | 42.9 | 0.071 | -0.029 |
| pa_pin | 1h | 70 | 45.7 | 0.198 | 0.098 |
| po3 | 1h | 84 | 36.9 | 0.034 | -0.066 |
| rsi_div | 15m | 320 | 42.5 | 0.093 | -0.007 |
| sess_amd | 1h | 293 | 42.3 | 0.092 | -0.008 |
| sma1040 | 1d | 52 | 61.5 | 0.664 | 0.564 |
| smt | 15m | 432 | 37.5 | -0.048 | -0.148 |
| sweep | 1m | 570 | 40.7 | 0.027 | -0.073 |
| tlbreak | 1d | 154 | 37.7 | 0.104 | 0.004 |
| turtle55 | 1d | 89 | 44.9 | 0.263 | 0.163 |
| unicorn | 1m | 59 | 44.1 | 0.129 | 0.029 |
| vwap | 1d | 438 | 35.6 | 0.069 | -0.031 |
| wavec | 1h | 48 | 64.6 | 0.674 | 0.574 |
| wyck | 4h | 44 | 61.4 | 0.534 | 0.434 |
| zombie | 1d | 55 | 43.6 | 0.239 | 0.139 |

## Long vs short

| key | long n | long avg R | short n | short avg R |
|---|---|---|---|---|
| *ALL* | 0 | None | 0 | None |
| abc | 65 | 0.064 | 64 | 0.104 |
| breaker | 177 | -0.307 | 194 | 0.023 |
| breakout | 458 | -0.06 | 545 | 0.177 |
| cisd | 549 | -0.056 | 479 | -0.004 |
| crt | 465 | -0.132 | 423 | 0.022 |
| dbl | 315 | 0.055 | 341 | 0.186 |
| donch | 1193 | -0.098 | 1565 | 0.133 |
| ema_stack | 2261 | -0.082 | 2726 | 0.12 |
| ew3 | 475 | -0.138 | 538 | 0.228 |
| ew5 | 79 | -0.261 | 135 | 0.131 |
| ew_r2_d1 | 238 | -0.104 | 354 | 0.192 |
| ew_r2_d2 | 147 | -0.127 | 182 | 0.288 |
| ew_r2_v | 391 | -0.183 | 469 | 0.04 |
| ew_r3_d1 | 114 | -0.122 | 156 | 0.192 |
| ew_r3_d2 | 47 | -0.125 | 82 | -0.077 |
| ew_r3_v | 177 | -0.186 | 215 | 0.098 |
| fib | 1094 | -0.049 | 1193 | 0.096 |
| fvg | 1685 | -0.021 | 1440 | 0.113 |
| harm_abcd | 56 | -0.012 | 41 | 0.22 |
| harm_abcd_tight | 15 | -0.333 | 15 | 0.333 |
| harm_bat | 7 | -0.286 | 1 | 1.5 |
| harm_bat_tight | 3 | -0.167 | 1 | 1.5 |
| harm_butterfly | 7 | 0.506 | 7 | 0.786 |
| harm_butterfly_tight | 2 | 1.5 | 2 | 1.5 |
| harm_crab | 4 | 0.25 | 0 | None |
| harm_crab_tight | 1 | 1.5 | 0 | None |
| harm_cypher | 5 | 0.0 | 8 | -0.062 |
| harm_cypher_tight | 1 | -1.0 | 2 | 1.5 |
| harm_deepcrab | 2 | 0.25 | 1 | -1.0 |
| harm_fiveo | 5 | 0.433 | 3 | -0.167 |
| harm_fiveo_tight | 1 | 0.511 | 2 | 0.25 |
| harm_gartley | 5 | -0.5 | 5 | 0.264 |
| harm_gartley_tight | 0 | None | 1 | 1.5 |
| harm_shark | 10 | 0.0 | 7 | 0.071 |
| harm_shark_tight | 4 | -0.375 | 6 | 0.25 |
| harm_threedrives | 4 | -0.375 | 2 | -1.0 |
| harm_threedrives_tight | 3 | -1.0 | 1 | -1.0 |
| harm_vol_abcd | 52 | 0.203 | 36 | -0.101 |
| harm_vol_abcd_tight | 9 | 0.54 | 11 | -0.461 |
| harm_vol_altbat | 0 | None | 2 | -1.0 |
| harm_vol_bat | 4 | -1.0 | 1 | -1.0 |
| harm_vol_bat_tight | 2 | -1.0 | 0 | None |
| harm_vol_butterfly | 9 | 0.385 | 5 | 0.0 |
| harm_vol_butterfly_tight | 2 | 1.5 | 2 | 0.25 |
| harm_vol_crab | 4 | -0.375 | 1 | 1.5 |
| harm_vol_crab_tight | 1 | -1.0 | 0 | None |
| harm_vol_cypher | 6 | -0.583 | 7 | 0.786 |
| harm_vol_cypher_tight | 1 | -1.0 | 1 | 1.5 |
| harm_vol_deepcrab | 4 | 0.768 | 3 | 0.312 |
| harm_vol_fiveo | 7 | 0.381 | 4 | 0.875 |
| harm_vol_fiveo_tight | 1 | 0.511 | 2 | 1.5 |
| harm_vol_gartley | 4 | -0.375 | 4 | 0.25 |
| harm_vol_shark | 13 | -0.038 | 7 | -0.643 |
| harm_vol_shark_tight | 9 | 0.111 | 6 | -1.0 |
| harm_vol_threedrives | 4 | 0.25 | 4 | 0.25 |
| harm_vol_threedrives_tight | 2 | 0.25 | 1 | -1.0 |
| judas | 1010 | -0.108 | 1516 | 0.141 |
| kzs | 31 | -0.032 | 24 | -0.212 |
| level | 3211 | -0.102 | 1681 | 0.095 |
| liqline | 1272 | -0.066 | 1424 | 0.099 |
| m2022 | 298 | -0.056 | 358 | 0.181 |
| ma_cross | 1452 | -0.011 | 1302 | 0.049 |
| macd_div | 809 | -0.093 | 610 | 0.022 |
| msb_ob | 922 | -0.146 | 943 | 0.079 |
| ob | 693 | -0.245 | 825 | 0.17 |
| ohl_break | 336 | -0.107 | 401 | 0.054 |
| ohl_open | 1586 | -0.044 | 1563 | 0.092 |
| orb | 87 | -0.253 | 87 | -0.195 |
| ote | 388 | -0.139 | 417 | 0.166 |
| pa_engulf | 156 | -0.017 | 136 | 0.105 |
| pa_inside | 175 | -0.084 | 158 | -0.071 |
| pa_pin | 123 | -0.164 | 123 | 0.016 |
| pa_star | 30 | -0.25 | 21 | 0.31 |
| po3 | 81 | -0.039 | 53 | 0.137 |
| rect | 19 | -0.28 | 19 | 0.053 |
| rsi_div | 630 | -0.152 | 547 | 0.1 |
| sess_amd | 351 | -0.102 | 249 | 0.052 |
| sma1040 | 24 | 0.782 | 28 | 0.562 |
| smt | 899 | -0.204 | 841 | 0.024 |
| sweep | 2127 | -0.105 | 1590 | 0.062 |
| tlbreak | 1140 | -0.124 | 1093 | 0.186 |
| turtle55 | 39 | 0.119 | 50 | 0.376 |
| unicorn | 206 | -0.15 | 206 | 0.023 |
| vwap | 3490 | -0.065 | 3945 | 0.105 |
| wavec | 97 | -0.051 | 80 | 0.57 |
| wyck | 94 | 0.081 | 80 | 0.058 |
| zombie | 445 | -0.044 | 444 | 0.103 |

## Trend filter: signal WITH vs AGAINST the 100-bar trend (time-series momentum)

| key | with n | with win % | with avg R | against n | against win % | against avg R |
|---|---|---|---|---|---|---|
| *ALL* | 37954 | 39.1 | 0.023 | 26327 | 37.7 | -0.015 |
| abc | 42 | 42.9 | 0.229 | 87 | 39.1 | 0.013 |
| breaker | 187 | 30.5 | -0.149 | 184 | 33.2 | -0.12 |
| breakout | 711 | 41.9 | 0.066 | 289 | 41.9 | 0.084 |
| cisd | 352 | 38.9 | 0.002 | 669 | 36.2 | -0.043 |
| crt | 337 | 33.8 | -0.098 | 549 | 35.9 | -0.031 |
| dbl | 413 | 43.3 | 0.103 | 240 | 44.2 | 0.16 |
| donch | 2413 | 39.4 | 0.037 | 337 | 39.5 | 0.015 |
| ema_stack | 4095 | 39.4 | 0.027 | 871 | 40.2 | 0.042 |
| ew3 | 625 | 41.8 | 0.074 | 380 | 40.0 | 0.03 |
| ew5 | 172 | 40.7 | 0.074 | 42 | 23.8 | -0.372 |
| ew_r2_d1 | 352 | 40.3 | 0.07 | 240 | 40.0 | 0.078 |
| ew_r2_d2 | 168 | 41.1 | 0.176 | 161 | 37.3 | 0.026 |
| ew_r2_v | 522 | 38.5 | 0.038 | 337 | 28.2 | -0.214 |
| ew_r3_d1 | 220 | 37.7 | 0.069 | 50 | 36.0 | 0.017 |
| ew_r3_d2 | 111 | 28.8 | -0.127 | 18 | 44.4 | 0.111 |
| ew_r3_v | 339 | 36.3 | -0.015 | 53 | 34.0 | -0.126 |
| fib | 1165 | 39.5 | 0.034 | 1111 | 38.5 | 0.011 |
| fvg | 1792 | 40.4 | 0.059 | 1309 | 39.3 | 0.014 |
| harm_abcd | 37 | 43.2 | 0.081 | 60 | 41.7 | 0.088 |
| harm_abcd_tight | 13 | 30.8 | -0.231 | 17 | 47.1 | 0.176 |
| harm_bat | 3 | 0.0 | -1.0 | 5 | 60.0 | 0.5 |
| harm_bat_tight | 2 | 0.0 | -1.0 | 2 | 100.0 | 1.5 |
| harm_butterfly | 5 | 80.0 | 1.0 | 9 | 55.6 | 0.449 |
| harm_butterfly_tight | 2 | 100.0 | 1.5 | 2 | 100.0 | 1.5 |
| harm_crab | 1 | 100.0 | 1.5 | 3 | 33.3 | -0.167 |
| harm_crab_tight | 1 | 100.0 | 1.5 | 0 | None | None |
| harm_cypher | 4 | 0.0 | -1.0 | 9 | 55.6 | 0.389 |
| harm_cypher_tight | 0 | None | None | 3 | 66.7 | 0.667 |
| harm_deepcrab | 1 | 100.0 | 1.5 | 2 | 0.0 | -1.0 |
| harm_fiveo | 5 | 40.0 | 0.302 | 3 | 33.3 | 0.052 |
| harm_fiveo_tight | 3 | 33.3 | 0.337 | 0 | None | None |
| harm_gartley | 6 | 33.3 | 0.054 | 4 | 25.0 | -0.375 |
| harm_gartley_tight | 0 | None | None | 1 | 100.0 | 1.5 |
| harm_shark | 9 | 33.3 | -0.167 | 8 | 50.0 | 0.25 |
| harm_shark_tight | 7 | 28.6 | -0.286 | 3 | 66.7 | 0.667 |
| harm_threedrives | 2 | 0.0 | -1.0 | 4 | 25.0 | -0.375 |
| harm_threedrives_tight | 2 | 0.0 | -1.0 | 2 | 0.0 | -1.0 |
| harm_vol_abcd | 27 | 55.6 | 0.452 | 61 | 34.4 | -0.087 |
| harm_vol_abcd_tight | 6 | 50.0 | 0.404 | 14 | 28.6 | -0.189 |
| harm_vol_altbat | 0 | None | None | 2 | 0.0 | -1.0 |
| harm_vol_bat | 3 | 0.0 | -1.0 | 2 | 0.0 | -1.0 |
| harm_vol_bat_tight | 1 | 0.0 | -1.0 | 1 | 0.0 | -1.0 |
| harm_vol_butterfly | 2 | 50.0 | 0.25 | 12 | 41.7 | 0.247 |
| harm_vol_butterfly_tight | 0 | None | None | 4 | 75.0 | 0.875 |
| harm_vol_crab | 0 | None | None | 5 | 40.0 | 0.0 |
| harm_vol_crab_tight | 0 | None | None | 1 | 0.0 | -1.0 |
| harm_vol_cypher | 6 | 50.0 | 0.25 | 7 | 42.9 | 0.071 |
| harm_vol_cypher_tight | 0 | None | None | 2 | 50.0 | 0.25 |
| harm_vol_deepcrab | 1 | 100.0 | 1.5 | 6 | 33.3 | 0.418 |
| harm_vol_fiveo | 8 | 50.0 | 0.439 | 3 | 66.7 | 0.885 |
| harm_vol_fiveo_tight | 2 | 50.0 | 1.005 | 1 | 100.0 | 1.5 |
| harm_vol_gartley | 5 | 20.0 | -0.5 | 3 | 66.7 | 0.667 |
| harm_vol_shark | 5 | 20.0 | -0.5 | 15 | 33.3 | -0.167 |
| harm_vol_shark_tight | 5 | 20.0 | -0.5 | 10 | 30.0 | -0.25 |
| harm_vol_threedrives | 1 | 0.0 | -1.0 | 7 | 57.1 | 0.429 |
| harm_vol_threedrives_tight | 1 | 0.0 | -1.0 | 2 | 50.0 | 0.25 |
| judas | 1774 | 40.7 | 0.039 | 743 | 41.5 | 0.051 |
| kzs | 16 | 37.5 | -0.062 | 39 | 33.3 | -0.13 |
| level | 2299 | 37.3 | -0.039 | 2563 | 37.0 | -0.034 |
| liqline | 1535 | 40.0 | 0.043 | 1143 | 37.8 | -0.004 |
| m2022 | 384 | 40.9 | 0.08 | 270 | 41.5 | 0.064 |
| ma_cross | 1596 | 38.8 | 0.016 | 1143 | 39.1 | 0.014 |
| macd_div | 235 | 37.0 | -0.001 | 1183 | 36.2 | -0.053 |
| msb_ob | 948 | 38.7 | 0.005 | 907 | 35.0 | -0.075 |
| ob | 823 | 38.0 | 0.004 | 689 | 36.1 | -0.053 |
| ohl_break | 420 | 41.0 | 0.037 | 310 | 35.2 | -0.091 |
| ohl_open | 1701 | 40.0 | 0.035 | 1442 | 38.8 | 0.011 |
| orb | 104 | 29.8 | -0.255 | 68 | 33.8 | -0.154 |
| ote | 363 | 41.6 | 0.076 | 437 | 37.1 | -0.028 |
| pa_engulf | 125 | 44.0 | 0.134 | 167 | 37.1 | -0.03 |
| pa_inside | 211 | 38.4 | -0.024 | 120 | 32.5 | -0.157 |
| pa_pin | 102 | 37.3 | -0.023 | 143 | 32.9 | -0.121 |
| pa_star | 18 | 38.9 | -0.028 | 33 | 39.4 | -0.015 |
| po3 | 60 | 45.0 | 0.234 | 73 | 31.5 | -0.122 |
| rect | 32 | 40.6 | 0.052 | 6 | 0.0 | -1.0 |
| rsi_div | 276 | 40.9 | 0.076 | 899 | 35.2 | -0.07 |
| sess_amd | 254 | 38.2 | -0.025 | 346 | 37.0 | -0.048 |
| sma1040 | 18 | 55.6 | 0.466 | 34 | 64.7 | 0.768 |
| smt | 870 | 33.1 | -0.117 | 869 | 35.8 | -0.072 |
| sweep | 1616 | 37.4 | -0.011 | 2093 | 36.0 | -0.053 |
| tlbreak | 1070 | 39.6 | 0.026 | 1161 | 39.1 | 0.031 |
| turtle55 | 67 | 41.8 | 0.202 | 22 | 54.5 | 0.45 |
| unicorn | 214 | 37.9 | 0.012 | 197 | 31.0 | -0.153 |
| vwap | 6026 | 39.0 | 0.022 | 1373 | 40.2 | 0.035 |
| wavec | 51 | 45.1 | 0.263 | 125 | 45.6 | 0.206 |
| wyck | 68 | 36.8 | -0.024 | 106 | 43.4 | 0.13 |
| zombie | 486 | 41.6 | 0.085 | 401 | 37.7 | -0.032 |

## Time of day (UTC session, intraday bars) and weekday - every detector pooled

| when | n | win % | avg R |
|---|---|---|---|
| Fri | 17431 | 38.3 | 0.034 |
| Mon | 7862 | 39.3 | 0.001 |
| Sat | 6515 | 35.2 | -0.079 |
| Sun | 7058 | 36.6 | -0.059 |
| Thu | 10382 | 39.3 | 0.029 |
| Tue | 7669 | 40.1 | 0.026 |
| Wed | 7620 | 40.2 | 0.041 |
| Asia 00-07 | 19299 | 39.6 | 0.017 |
| Late 20-24 | 7951 | 37.8 | -0.007 |
| London 07-12 | 15219 | 40.3 | 0.037 |
| New York 12-20 | 18240 | 36.8 | -0.03 |

## Chain grades (docs/PIPELINE.md): every detector signal tagged with 5 context layers - htf trend, location (discount/premium), volume, volatility regime, session

Gate for a grade to count: n >= 100, t > 3 vs random direction, avg R > 0 in BOTH halves (first half = in-sample, second half = out-of-sample).

| group | n | win % | avg R | random avg R | t | 1st half n | 1st half avg R | 2nd half n | 2nd half avg R | passes gate |
|---|---|---|---|---|---|---|---|---|---|---|
| all signals | 64537 | 38.5 | 0.008 | 0.004 | +0.51 | 27684 | 0.008 | 36853 | 0.007 |  |
| grade A+++ | 484 | 37.6 | -0.021 | 0.196 | -3.24 | 177 | -0.005 | 307 | -0.031 |  |
| grade A+ | 9005 | 37.7 | 0.005 | -0.032 | +2.27 | 3270 | 0.056 | 5735 | -0.025 |  |
| grade A | 21452 | 38.3 | 0.014 | 0.012 | +0.26 | 8457 | -0.014 | 12995 | 0.033 |  |
| grade B | 21986 | 38.5 | 0.001 | 0.0 | +0.07 | 10200 | -0.013 | 11786 | 0.014 |  |
| grade C | 11610 | 39.7 | 0.011 | 0.019 | -0.56 | 5580 | 0.055 | 6030 | -0.029 |  |
| layer htf | 37954 | 39.1 | 0.023 | 0.0 | +2.80 | 16412 | 0.024 | 21542 | 0.022 |  |
| layer loc | 14718 | 35.9 | -0.056 | 0.021 | -5.87 | 6368 | -0.097 | 8350 | -0.024 |  |
| layer vol | 19897 | 39.6 | 0.027 | -0.011 | +3.41 | 8286 | 0.017 | 11611 | 0.034 | YES |
| layer reg | 47073 | 38.0 | 0.009 | 0.005 | +0.47 | 19549 | 0.012 | 27524 | 0.007 |  |
| layer time | 37287 | 38.1 | 0.006 | -0.005 | +1.35 | 13998 | 0.02 | 23289 | -0.002 |  |
| no htf | 26583 | 37.7 | -0.014 | 0.01 | -2.48 | 11272 | -0.014 | 15311 | -0.014 |  |
| no loc | 49819 | 39.3 | 0.026 | -0.0 | +3.80 | 21316 | 0.04 | 28503 | 0.016 | YES |
| no vol | 44640 | 38.1 | -0.001 | 0.011 | -1.66 | 19398 | 0.005 | 25242 | -0.005 |  |
| no reg | 17464 | 40.0 | 0.004 | 0.002 | +0.21 | 8135 | 0.0 | 9329 | 0.008 |  |
| no time | 27250 | 39.1 | 0.01 | 0.017 | -0.80 | 13686 | -0.004 | 13564 | 0.023 |  |
| no loc / sma1040 | 47 | 63.8 | 0.722 | 0.031 | +3.29 | 15 | 1.0 | 32 | 0.592 |  |
| grade A+ / ew_r2_d2 | 51 | 45.1 | 0.333 | 0.158 | +1.05 | 18 | 0.581 | 33 | 0.197 |  |
| no loc / wavec | 123 | 49.6 | 0.326 | 0.097 | +1.66 | 46 | 0.416 | 77 | 0.273 |  |
| grade B / wavec | 66 | 50.0 | 0.306 | 0.078 | +1.22 | 27 | 0.115 | 39 | 0.439 |  |
| grade A+ / m2022 | 168 | 49.4 | 0.302 | -0.027 | +2.77 | 69 | 0.387 | 99 | 0.242 |  |
| no loc / harm_abcd | 49 | 51.0 | 0.276 | -0.144 | +1.53 | 14 | -0.107 | 35 | 0.429 |  |
| grade C / dbl | 115 | 49.6 | 0.267 | 0.08 | +1.39 | 52 | 0.01 | 63 | 0.479 |  |
| no loc / turtle55 | 89 | 44.9 | 0.263 | 0.216 | +0.30 | 32 | 0.192 | 57 | 0.303 |  |
| grade B / harm_vol_abcd | 38 | 47.4 | 0.225 | 0.159 | +0.23 | 14 | -0.174 | 24 | 0.458 |  |
| grade C / pa_engulf | 45 | 48.9 | 0.222 | 0.222 | +0.00 | 21 | 0.071 | 24 | 0.354 |  |
| grade A / turtle55 | 39 | 46.2 | 0.219 | 0.545 | -1.38 | 15 | 0.385 | 24 | 0.115 |  |
| no loc / harm_vol_abcd | 36 | 47.2 | 0.206 | -0.087 | +1.01 | 8 | -0.884 | 28 | 0.518 |  |
| no loc / ew_r2_d2 | 189 | 41.8 | 0.199 | 0.116 | +0.80 | 69 | 0.314 | 120 | 0.132 |  |
| grade C / wavec | 52 | 46.2 | 0.192 | 0.106 | +0.36 | 21 | 0.19 | 31 | 0.193 |  |
| grade B / abc | 39 | 43.6 | 0.188 | 0.102 | +0.34 | 13 | -0.038 | 26 | 0.301 |  |

## Conflicts (pointing opposite ways on the same bar)

| a | b | together | opposite | % |
|---|---|---|---|---|
| sweep | vwap | 6576 | 4032 | 61.3 |
| level | vwap | 7985 | 3973 | 49.8 |
| ema_stack | sweep | 3444 | 2547 | 74.0 |
| ema_stack | level | 3919 | 2185 | 55.8 |
| macd_div | vwap | 2127 | 1742 | 81.9 |
| fvg | vwap | 4504 | 1711 | 38.0 |
| ohl_open | vwap | 4061 | 1691 | 41.6 |
| level | sweep | 3587 | 1502 | 41.9 |
| msb_ob | vwap | 2706 | 1457 | 53.8 |
| fib | vwap | 2893 | 1437 | 49.7 |
| judas | level | 2633 | 1430 | 54.3 |
| rsi_div | vwap | 1788 | 1422 | 79.5 |
| tlbreak | vwap | 2635 | 1328 | 50.4 |
| fvg | level | 3044 | 1320 | 43.4 |
| smt | vwap | 2789 | 1304 | 46.8 |
| liqline | vwap | 3531 | 1289 | 36.5 |
| ma_cross | vwap | 4093 | 1272 | 31.1 |
| ma_cross | sweep | 1982 | 1270 | 64.1 |
| ob | vwap | 2376 | 1268 | 53.4 |
| level | ma_cross | 2423 | 1264 | 52.2 |
| judas | sweep | 1902 | 1179 | 62.0 |
| level | ohl_open | 2214 | 1155 | 52.2 |
| judas | vwap | 4285 | 1095 | 25.6 |
| cisd | vwap | 1371 | 990 | 72.2 |
| fvg | sweep | 1683 | 990 | 58.8 |

## Confluence: more agreeing families = better?

| agreeing families | n | win % | avg R |
|---|---|---|---|
| 1 families | 34 | 41.2 | 0.101 |
| 2 families | 441 | 34.0 | -0.076 |
| 2 families (with opposition) | 1400 | 37.7 | -0.001 |
| 3 families | 1152 | 38.1 | -0.004 |
| 3 families (with opposition) | 4685 | 39.0 | 0.016 |
| 4+ families | 965 | 39.1 | 0.001 |
| 4+ families (with opposition) | 4299 | 40.3 | 0.054 |

## Gann time cycles: another swing pivot within +-2 bars of pivot + 30/45/60/90/120/144/180 bars vs ordinary offsets

| tf | Gann hit % | Gann tries | ordinary hit % | ordinary tries | difference (sigma) |
|---|---|---|---|---|---|
| 1m | 82.2 | 26379 | 82.1 | 363497 | +0.5 |
| 1m shapes 120/180/240/360 deg | 79.3 | 11645 | 79.2 | 11641 | +0.2 |
| 15m | 65.9 | 20678 | 65.2 | 286753 | +1.9 |
| 15m shapes 120/180/240/360 deg | 63.6 | 10593 | 63.6 | 10527 | +0.1 |
| 1h | 57.4 | 15954 | 57.4 | 220751 | +0.0 |
| 1h shapes 120/180/240/360 deg | 56.1 | 8768 | 56.6 | 8760 | -1.0 |
| 4h | 56.1 | 12086 | 57.4 | 166981 | -2.7 |
| 4h shapes 120/180/240/360 deg | 56.8 | 6823 | 56.4 | 6831 | +0.6 |
| 1d | 55.2 | 3291 | 55.5 | 44305 | -0.3 |
| 1d shapes 120/180/240/360 deg | 57.1 | 2082 | 56.4 | 2091 | +0.6 |

Rough sigma (overlapping tries). Above +3 on several timeframes would be evidence for Gann timing; around 0 = ordinary offsets. Random-walk self-tests: fixed counts -1.2; shapes (control = same points with the cycle length of another swing) +0.4 to +2.5 over 4 seeds, so only > +3 on several timeframes counts.

## Gann zone trades OUT OF SAMPLE (walk-forward: grid refitted on everything before each 10 % slice of the last half, traded only in that slice; Workspace rule incl. time stop)

| tf | trades | win % | avg R | random-direction avg R | difference (t) |
|---|---|---|---|---|---|
| 15m | 94 | 20.2 | -0.052 | +0.132 | -0.76 |
| 1d | 54 | 37.0 | -0.034 | -0.007 | -0.11 |
| 1h | 101 | 24.8 | -0.003 | +0.063 | -0.33 |
| 4h | 102 | 34.3 | +0.123 | +0.217 | -0.44 |

Random-walk self-test (walk-forward, 6 x 5000 bars): +0.07R vs random -0.02R, t +0.65 (198 trades) - so only t > +3 with n >= 100 on several timeframes counts as evidence. No costs.

## Gann astro: lunar phase (daily bars, all symbols pooled; Dichev & Janes 2001 found new-moon days about twice the full-moon days)

| window | days | mean daily return % |
|---|---|---|
| 15 days around new moon | 2380 | -0.114 |
| 15 days around full moon | 2448 | 0.026 |

Difference t = -1.76 (|t| > 2 would be a hint, > 3 evidence; overlapping symbols are correlated, so this is generous).

## Exit variants on the SAME entries (RR and break-even stop)

Which target / exit gives the best expectancy. Break-even break = win rate needed = 1/(1+RR). t = mean R vs 0 (paired across the same entries, roughly). Only the totals below are for the whole pool; per-detector rows are in the JSON.

Costs: 0.1R per trade assumed (net column = avg R - costs). Costs are a planning estimate, not measured.

| exit | n | win % | avg R | net avg R (after costs) | total R | t |
|---|---|---|---|---|---|---|
| rr1.0 | 64537 | 49.3 | -0.013 | -0.113 | -808.5 | -3.21 |
| rr1.5 | 64537 | 40.8 | 0.008 | -0.092 | 489.2 | +1.60 |
| rr2.0 | 64537 | 35.6 | 0.025 | -0.075 | 1626.6 | +4.63 |
| rr3.0 | 64537 | 30.1 | 0.052 | -0.048 | 3367.0 | +7.98 |
| rr1.5_be | 64537 | 34.8 | 0.006 | -0.094 | 405.0 | +1.42 |
| rr2.0_be | 64537 | 27.8 | 0.025 | -0.075 | 1612.2 | +5.13 |
| rr1.5_h16 | 64537 | 42.3 | 0.007 | -0.093 | 453.1 | +1.58 |
| rr2.0_h16 | 64537 | 39.1 | 0.022 | -0.078 | 1451.1 | +4.52 |
| pt_1.5_3 | 64537 | 49.3 | 0.038 | -0.062 | 2471.1 | +8.32 |
| pt_1.0_3 | 64537 | 49.3 | 0.027 | -0.073 | 1728.3 | +6.22 |
| pt_1.5_5 | 64537 | 49.3 | 0.052 | -0.048 | 3332.2 | +10.87 |
| trail_only | 64537 | 49.3 | 0.093 | -0.007 | 5983.4 | +16.94 |

## Exit variant x timeframe x trend (is the htf sign flip caused by the exit? docs/PREREG_2026-11-01.md)

Same entries, every detector pooled. If 'with' stays below 'against' on 1h / 1m under every exit, the exit is not the cause.

| tf | exit | with n | with avg R | with t | against n | against avg R | against t |
|---|---|---|---|---|---|---|---|
| 15m | rr1.0 | 10509 | -0.007 | -0.68 | 7211 | -0.029 | -2.47 |
| 15m | rr1.5 | 10509 | 0.013 | +1.07 | 7211 | -0.007 | -0.51 |
| 15m | rr2.0 | 10509 | 0.03 | +2.21 | 7211 | -0.01 | -0.61 |
| 15m | rr3.0 | 10509 | 0.074 | +4.45 | 7211 | 0.017 | +0.88 |
| 15m | rr1.5_be | 10509 | 0.01 | +0.89 | 7211 | -0.001 | -0.06 |
| 15m | rr2.0_be | 10509 | 0.019 | +1.61 | 7211 | 0.011 | +0.75 |
| 15m | rr1.5_h16 | 10509 | -0.005 | -0.46 | 7211 | -0.002 | -0.14 |
| 15m | rr2.0_h16 | 10509 | 0.006 | +0.53 | 7211 | -0.003 | -0.22 |
| 15m | pt_1.5_3 | 10509 | 0.031 | +2.75 | 7211 | 0.024 | +1.74 |
| 15m | pt_1.0_3 | 10509 | 0.022 | +2.07 | 7211 | 0.01 | +0.76 |
| 15m | pt_1.5_5 | 10509 | 0.039 | +3.36 | 7211 | 0.04 | +2.79 |
| 15m | trail_only | 10509 | 0.065 | +5.00 | 7211 | 0.08 | +4.84 |
| 1d | rr1.0 | 2256 | -0.036 | -1.74 | 1572 | 0.12 | +4.93 |
| 1d | rr1.5 | 2256 | -0.03 | -1.27 | 1572 | 0.172 | +5.80 |
| 1d | rr2.0 | 2256 | -0.039 | -1.48 | 1572 | 0.228 | +6.80 |
| 1d | rr3.0 | 2256 | 0.003 | +0.08 | 1572 | 0.329 | +8.23 |
| 1d | rr1.5_be | 2256 | -0.056 | -2.49 | 1572 | 0.138 | +5.00 |
| 1d | rr2.0_be | 2256 | -0.054 | -2.23 | 1572 | 0.198 | +6.39 |
| 1d | rr1.5_h16 | 2256 | -0.016 | -0.67 | 1572 | 0.167 | +5.75 |
| 1d | rr2.0_h16 | 2256 | -0.004 | -0.14 | 1572 | 0.216 | +6.65 |
| 1d | pt_1.5_3 | 2256 | -0.039 | -1.72 | 1572 | 0.187 | +6.37 |
| 1d | pt_1.0_3 | 2256 | -0.031 | -1.43 | 1572 | 0.175 | +6.39 |
| 1d | pt_1.5_5 | 2256 | -0.041 | -1.77 | 1572 | 0.199 | +6.61 |
| 1d | trail_only | 2256 | -0.029 | -1.17 | 1572 | 0.253 | +7.23 |
| 1h | rr1.0 | 9937 | -0.011 | -1.14 | 7291 | -0.026 | -2.24 |
| 1h | rr1.5 | 9937 | 0.001 | +0.10 | 7291 | -0.008 | -0.59 |
| 1h | rr2.0 | 9937 | 0.015 | +1.06 | 7291 | 0.014 | +0.84 |
| 1h | rr3.0 | 9937 | 0.016 | +0.96 | 7291 | 0.004 | +0.21 |
| 1h | rr1.5_be | 9937 | -0.003 | -0.31 | 7291 | -0.015 | -1.19 |
| 1h | rr2.0_be | 9937 | 0.017 | +1.36 | 7291 | 0.006 | +0.43 |
| 1h | rr1.5_h16 | 9937 | 0.002 | +0.17 | 7291 | 0.002 | +0.14 |
| 1h | rr2.0_h16 | 9937 | 0.022 | +1.77 | 7291 | 0.004 | +0.27 |
| 1h | pt_1.5_3 | 9937 | 0.02 | +1.71 | 7291 | 0.006 | +0.49 |
| 1h | pt_1.0_3 | 9937 | 0.014 | +1.34 | 7291 | 0.001 | +0.06 |
| 1h | pt_1.5_5 | 9937 | 0.029 | +2.45 | 7291 | 0.013 | +0.93 |
| 1h | trail_only | 9937 | 0.059 | +4.39 | 7291 | 0.04 | +2.60 |
| 1m | rr1.0 | 7580 | 0.021 | +1.83 | 4798 | -0.049 | -3.41 |
| 1m | rr1.5 | 7580 | 0.06 | +4.26 | 4798 | -0.034 | -1.94 |
| 1m | rr2.0 | 7580 | 0.131 | +7.89 | 4798 | -0.025 | -1.25 |
| 1m | rr3.0 | 7580 | 0.199 | +9.64 | 4798 | -0.009 | -0.38 |
| 1m | rr1.5_be | 7580 | 0.078 | +5.93 | 4798 | -0.016 | -1.00 |
| 1m | rr2.0_be | 7580 | 0.126 | +8.44 | 4798 | 0.003 | +0.17 |
| 1m | rr1.5_h16 | 7580 | 0.04 | +3.01 | 4798 | -0.013 | -0.79 |
| 1m | rr2.0_h16 | 7580 | 0.096 | +6.24 | 4798 | -0.0 | -0.00 |
| 1m | pt_1.5_3 | 7580 | 0.144 | +10.06 | 4798 | 0.048 | +2.73 |
| 1m | pt_1.0_3 | 7580 | 0.111 | +8.41 | 4798 | 0.027 | +1.63 |
| 1m | pt_1.5_5 | 7580 | 0.186 | +12.14 | 4798 | 0.077 | +4.13 |
| 1m | trail_only | 7580 | 0.287 | +15.23 | 4798 | 0.16 | +7.12 |
| 4h | rr1.0 | 7672 | -0.007 | -0.58 | 5455 | -0.039 | -2.88 |
| 4h | rr1.5 | 7672 | 0.043 | +3.13 | 5455 | -0.069 | -4.33 |
| 4h | rr2.0 | 7672 | 0.071 | +4.51 | 5455 | -0.103 | -5.81 |
| 4h | rr3.0 | 7672 | 0.125 | +6.77 | 5455 | -0.129 | -6.43 |
| 4h | rr1.5_be | 7672 | 0.02 | +1.54 | 5455 | -0.06 | -4.04 |
| 4h | rr2.0_be | 7672 | 0.045 | +3.14 | 5455 | -0.078 | -4.95 |
| 4h | rr1.5_h16 | 7672 | 0.039 | +3.01 | 5455 | -0.053 | -3.53 |
| 4h | rr2.0_h16 | 7672 | 0.054 | +3.74 | 5455 | -0.06 | -3.67 |
| 4h | pt_1.5_3 | 7672 | 0.056 | +4.17 | 5455 | -0.053 | -3.57 |
| 4h | pt_1.0_3 | 7672 | 0.04 | +3.18 | 5455 | -0.046 | -3.25 |
| 4h | pt_1.5_5 | 7672 | 0.059 | +4.31 | 5455 | -0.05 | -3.31 |
| 4h | trail_only | 7672 | 0.092 | +5.96 | 5455 | -0.046 | -2.82 |
