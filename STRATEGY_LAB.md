# Strategy lab - real candles (2026-11-29)

Symbols: HL:xyz:GOLD, HL:xyz:SILVER, HL:xyz:CL, HL:xyz:BRENTOIL, HL:xyz:EUR, HL:xyz:JPY, HL:xyz:GBP, HL:xyz:SP500, HL:xyz:XYZ100, BTC-USDT, ETH-USDT, SOL-USDT · timeframes: 1m, 15m, 1h, 4h, 1d · stop 1.5 ATR, target 1.5R, break-even win rate 40% · avg R has no costs; the net column takes 0.1R per trade off (planning estimate) · n < 30 = not evidence.

## Every detector on its own (all timeframes)

| rank | key | school | n | win % | avg R | net avg R | random win % | random avg R | edge |
|---|---|---|---|---|---|---|---|---|---|
| 1 | sma1040 | Trend (hedge fund) | 66 | 50.0 | 0.333 | 0.233 | 43.9 | 0.237 |  |
| 2 | turtle55 | Trend (hedge fund) | 81 | 46.9 | 0.279 | 0.179 | 39.5 | 0.139 |  |
| 3 | abc | Elliott wave | 107 | 41.1 | 0.136 | 0.036 | 34.6 | -0.042 |  |
| 4 | ote | Fibonacci | 811 | 42.8 | 0.127 | 0.027 | 37.4 | -0.013 |  |
| 5 | rect | Chart patterns (range) | 33 | 42.4 | 0.125 | 0.025 | 45.5 | 0.303 |  |
| 6 | wavec | Elliott wave | 153 | 41.2 | 0.104 | 0.004 | 37.9 | -0.01 |  |
| 7 | ew_r3_d2 | Elliott wave | 148 | 37.8 | 0.084 | -0.016 | 34.5 | -0.01 |  |
| 8 | ew_r2_d2 | Elliott wave | 315 | 39.4 | 0.074 | -0.026 | 38.1 | 0.038 |  |
| 9 | m2022 | SMC / ICT | 664 | 40.2 | 0.069 | -0.031 | 40.1 | 0.063 |  |
| 10 | fib | Fibonacci | 2328 | 39.9 | 0.059 | -0.041 | 36.0 | -0.042 | YES |
| 11 | sess_amd | Time (sessions) | 490 | 40.4 | 0.057 | -0.043 | 39.2 | 0.028 |  |
| 12 | judas | Time (sessions) | 2270 | 41.1 | 0.056 | -0.044 | 38.2 | -0.009 |  |
| 13 | donch | Trend (hedge fund) | 2616 | 40.3 | 0.048 | -0.052 | 38.0 | -0.001 |  |
| 14 | ew_r3_d1 | Elliott wave | 262 | 37.4 | 0.037 | -0.063 | 37.8 | 0.047 |  |
| 15 | pa_engulf | Price action | 283 | 39.2 | 0.035 | -0.065 | 36.4 | -0.021 |  |
| 16 | ob | SMC / ICT | 1591 | 39.2 | 0.034 | -0.066 | 39.0 | 0.025 |  |
| 17 | ma_cross | Trend (MA) | 2780 | 39.4 | 0.034 | -0.066 | 38.8 | 0.029 |  |
| 18 | msb_ob | SMC / ICT | 1929 | 39.0 | 0.023 | -0.077 | 37.6 | -0.013 |  |
| 19 | ohl_open | Levels / breakouts | 3075 | 38.7 | 0.017 | -0.083 | 35.9 | -0.053 |  |
| 20 | fvg | SMC / ICT | 3046 | 38.5 | 0.016 | -0.084 | 36.4 | -0.041 |  |
| 21 | zombie | Liquidity | 846 | 39.2 | 0.016 | -0.084 | 38.4 | 0.01 |  |
| 22 | ew5 | Elliott wave | 210 | 37.1 | 0.016 | -0.084 | 33.3 | -0.057 |  |
| 23 | ew_r3_v | Elliott wave | 351 | 37.3 | 0.015 | -0.085 | 35.9 | -0.036 |  |
| 24 | vwap | Trend (MA) | 7339 | 38.6 | 0.012 | -0.088 | 38.0 | 0.005 |  |
| 25 | breakout | Levels / breakouts | 1025 | 39.1 | 0.011 | -0.089 | 38.0 | -0.001 |  |
| 26 | liqline | Liquidity | 2593 | 38.8 | 0.01 | -0.09 | 38.6 | 0.01 |  |
| 27 | tlbreak | Levels / breakouts | 2204 | 38.4 | 0.009 | -0.091 | 37.2 | -0.02 |  |
| 28 | ema_stack | Trend (MA) | 4869 | 38.5 | 0.008 | -0.092 | 38.2 | 0.007 |  |
| 29 | wyck | Wyckoff | 151 | 35.1 | 0.008 | -0.092 | 35.8 | 0.01 |  |
| 30 | ew_r2_d1 | Elliott wave | 550 | 37.5 | 0.001 | -0.099 | 36.0 | -0.009 |  |
| 31 | po3 | Time (sessions) | 120 | 37.5 | -0.014 | -0.114 | 40.8 | 0.08 |  |
| 32 | ew3 | Elliott wave | 998 | 38.4 | -0.024 | -0.124 | 39.8 | 0.017 |  |
| 33 | rsi_div | Momentum / divergence | 1153 | 36.5 | -0.024 | -0.124 | 38.1 | 0.025 |  |
| 34 | level | Levels / breakouts | 4972 | 37.2 | -0.029 | -0.129 | 38.0 | -0.007 |  |
| 35 | ew_r2_v | Elliott wave | 841 | 36.1 | -0.03 | -0.13 | 36.3 | -0.017 |  |
| 36 | cisd | SMC / ICT | 975 | 36.4 | -0.036 | -0.136 | 39.4 | 0.035 |  |
| 37 | pa_pin | Price action | 299 | 34.8 | -0.038 | -0.138 | 33.8 | -0.066 |  |
| 38 | macd_div | Momentum / divergence | 1368 | 35.8 | -0.045 | -0.145 | 34.2 | -0.091 |  |
| 39 | kzs | Time (sessions) | 42 | 38.1 | -0.048 | -0.148 | 35.7 | -0.067 |  |
| 40 | sweep | Liquidity | 3558 | 35.6 | -0.049 | -0.149 | 36.8 | -0.021 |  |
| 41 | pa_inside | Price action | 363 | 35.0 | -0.064 | -0.164 | 35.5 | -0.054 |  |
| 42 | dbl | Chart patterns (range) | 612 | 36.6 | -0.069 | -0.169 | 35.6 | -0.086 |  |
| 43 | crt | Liquidity | 934 | 34.4 | -0.07 | -0.17 | 35.8 | -0.039 |  |
| 44 | smt | Intermarket (SMT) | 1635 | 35.8 | -0.07 | -0.17 | 35.2 | -0.071 |  |
| 45 | ohl_break | Levels / breakouts | 770 | 35.5 | -0.086 | -0.186 | 42.7 | 0.101 |  |
| 46 | unicorn | SMC / ICT | 403 | 33.7 | -0.093 | -0.193 | 37.0 | -0.019 |  |
| 47 | breaker | SMC / ICT | 373 | 33.2 | -0.108 | -0.208 | 35.7 | -0.047 |  |
| 48 | orb | Time (sessions) | 161 | 34.8 | -0.13 | -0.23 | 42.2 | 0.065 |  |
| 49 | pa_star | Price action | 37 | 24.3 | -0.392 | -0.492 | 40.5 | 0.014 |  |
| 50 | harm_crab_tight | Harmonic: Crab | 1 | 100.0 | 1.5 | 1.4 | 100.0 | 1.5 |  |
| 51 | harm_gartley_tight | Harmonic: Gartley | 1 | 100.0 | 1.5 | 1.4 | 0.0 | -1.0 |  |
| 52 | harm_vol_gartley | Harmonic: Gartley (vol swings) | 3 | 100.0 | 1.5 | 1.4 | 33.3 | -0.167 |  |
| 53 | harm_vol_bat_tight | Harmonic: Bat (vol swings) | 1 | 100.0 | 1.5 | 1.4 | 0.0 | -1.0 |  |
| 54 | harm_butterfly_tight | Harmonic: Butterfly | 3 | 100.0 | 1.5 | 1.4 | 33.3 | -0.167 |  |
| 55 | harm_bat_tight | Harmonic: Bat | 2 | 100.0 | 1.5 | 1.4 | 50.0 | 0.25 |  |
| 56 | harm_cypher_tight | Harmonic: Cypher | 5 | 80.0 | 1.0 | 0.9 | 40.0 | 0.0 |  |
| 57 | harm_crab | Harmonic: Crab | 4 | 75.0 | 0.875 | 0.775 | 50.0 | 0.25 |  |
| 58 | harm_vol_cypher | Harmonic: Cypher (vol swings) | 11 | 63.6 | 0.712 | 0.612 | 72.7 | 0.879 |  |
| 59 | harm_vol_butterfly_tight | Harmonic: Butterfly (vol swings) | 3 | 66.7 | 0.667 | 0.567 | 33.3 | 0.324 |  |
| 60 | harm_vol_cypher_tight | Harmonic: Cypher (vol swings) | 3 | 66.7 | 0.667 | 0.567 | 100.0 | 1.5 |  |
| 61 | harm_gartley | Harmonic: Gartley | 8 | 62.5 | 0.562 | 0.462 | 25.0 | -0.375 |  |
| 62 | harm_vol_butterfly | Harmonic: Butterfly (vol swings) | 10 | 50.0 | 0.304 | 0.204 | 30.0 | -0.049 |  |
| 63 | harm_cypher | Harmonic: Cypher | 12 | 50.0 | 0.25 | 0.15 | 58.3 | 0.458 |  |
| 64 | harm_bat | Harmonic: Bat | 4 | 50.0 | 0.25 | 0.15 | 50.0 | 0.25 |  |
| 65 | harm_butterfly | Harmonic: Butterfly | 16 | 43.8 | 0.127 | 0.027 | 43.8 | 0.219 |  |
| 66 | harm_vol_bat | Harmonic: Bat (vol swings) | 5 | 40.0 | 0.0 | -0.1 | 20.0 | -0.113 |  |
| 67 | harm_vol_crab | Harmonic: Crab (vol swings) | 3 | 33.3 | -0.167 | -0.267 | 66.7 | 0.667 |  |

## Stop study: where should the stop sit? (same entries, target fixed at 2.25 ATR, results in ATR, cost 0.15 ATR)

| group | stop | n | target hit % | stopped % | avg ATR | net ATR | mirror avg ATR | t (net vs 0) |
|---|---|---|---|---|---|---|---|---|
| all | 1.0 ATR | 62895 | 31.0 | 66.8 | 0.041 | -0.109 | 0.053 | -18.13 |
| all | 1.5 ATR | 62895 | 38.3 | 57.5 | 0.009 | -0.141 | 0.024 | -19.65 |
| all | 2.0 ATR | 62895 | 43.7 | 49.7 | -0.006 | -0.156 | 0.005 | -19.01 |
| all | 2.5 ATR | 62895 | 47.4 | 43.3 | -0.029 | -0.179 | -0.019 | -19.73 |
| all | 3.0 ATR | 62895 | 50.0 | 38.3 | -0.062 | -0.212 | -0.037 | -21.51 |
| 1m | 1.0 ATR | 10782 | 34.5 | 64.0 | 0.144 | -0.006 | 0.208 | -0.42 |
| 1m | 1.5 ATR | 10782 | 40.5 | 57.2 | 0.061 | -0.089 | 0.146 | -5.05 |
| 1m | 2.0 ATR | 10782 | 44.8 | 51.8 | -0.025 | -0.175 | 0.07 | -8.70 |
| 1m | 2.5 ATR | 10782 | 48.2 | 46.9 | -0.099 | -0.249 | -0.006 | -11.08 |
| 1m | 3.0 ATR | 10782 | 50.9 | 42.9 | -0.165 | -0.315 | -0.06 | -12.81 |
| 15m | 1.0 ATR | 17771 | 31.6 | 67.4 | 0.043 | -0.107 | 0.053 | -9.42 |
| 15m | 1.5 ATR | 17771 | 38.8 | 59.4 | -0.01 | -0.16 | 0.027 | -11.71 |
| 15m | 2.0 ATR | 17771 | 45.6 | 51.3 | 0.005 | -0.145 | 0.012 | -9.25 |
| 15m | 2.5 ATR | 17771 | 49.4 | 46.1 | -0.048 | -0.198 | -0.021 | -11.33 |
| 15m | 3.0 ATR | 17771 | 52.6 | 41.6 | -0.085 | -0.235 | -0.036 | -12.30 |
| 1h | 1.0 ATR | 17412 | 30.0 | 67.4 | 0.014 | -0.136 | 0.028 | -12.07 |
| 1h | 1.5 ATR | 17412 | 37.7 | 57.5 | -0.005 | -0.155 | -0.003 | -11.38 |
| 1h | 2.0 ATR | 17412 | 43.4 | 49.6 | -0.013 | -0.163 | 0.007 | -10.45 |
| 1h | 2.5 ATR | 17412 | 47.5 | 43.3 | -0.027 | -0.177 | -0.002 | -10.28 |
| 1h | 3.0 ATR | 17412 | 50.2 | 39.1 | -0.073 | -0.223 | -0.009 | -11.85 |
| 4h | 1.0 ATR | 13168 | 29.2 | 68.3 | -0.013 | -0.163 | -0.024 | -12.65 |
| 4h | 1.5 ATR | 13168 | 36.9 | 57.3 | -0.014 | -0.164 | -0.033 | -10.50 |
| 4h | 2.0 ATR | 13168 | 41.7 | 48.2 | -0.016 | -0.166 | -0.04 | -9.38 |
| 4h | 2.5 ATR | 13168 | 45.7 | 39.3 | 0.025 | -0.125 | -0.019 | -6.50 |
| 4h | 3.0 ATR | 13168 | 47.9 | 32.5 | 0.04 | -0.11 | -0.022 | -5.35 |
| 1d | 1.0 ATR | 3762 | 29.9 | 64.5 | 0.057 | -0.093 | -0.005 | -3.87 |
| 1d | 1.5 ATR | 3762 | 36.5 | 50.9 | 0.086 | -0.064 | -0.013 | -2.25 |
| 1d | 2.0 ATR | 3762 | 39.3 | 41.8 | 0.061 | -0.089 | -0.058 | -2.80 |
| 1d | 2.5 ATR | 3762 | 41.4 | 33.1 | 0.062 | -0.088 | -0.121 | -2.58 |
| 1d | 3.0 ATR | 3762 | 42.2 | 27.1 | 0.032 | -0.118 | -0.159 | -3.26 |

| group | question | n | value |
|---|---|---|---|
| all | stopped at 1.5 ATR, target reached later | 46064 | 30.5 % reached it later (mirror direction 31.8 %); 73.2 % of all trades were stopped |
| all | MAE of trades that reached the target (ATR) | 38553 | p50 0.98 · p75 2.29 · p90 4.67 |
| 1m | stopped at 1.5 ATR, target reached later | 8173 | 33.7 % reached it later (mirror direction 32.1 %); 75.8 % of all trades were stopped |
| 1m | MAE of trades that reached the target (ATR) | 7212 | p50 0.91 · p75 2.87 · p90 5.9 |
| 15m | stopped at 1.5 ATR, target reached later | 13903 | 34.7 % reached it later (mirror direction 37.1 %); 78.2 % of all trades were stopped |
| 15m | MAE of trades that reached the target (ATR) | 11838 | p50 1.12 · p75 2.59 · p90 5.32 |
| 1h | stopped at 1.5 ATR, target reached later | 13008 | 32.1 % reached it later (mirror direction 35.1 %); 74.7 % of all trades were stopped |
| 1h | MAE of trades that reached the target (ATR) | 10860 | p50 1.06 · p75 2.4 · p90 4.56 |
| 4h | stopped at 1.5 ATR, target reached later | 8895 | 22.8 % reached it later (mirror direction 23.4 %); 67.6 % of all trades were stopped |
| 4h | MAE of trades that reached the target (ATR) | 6977 | p50 0.85 · p75 1.77 · p90 2.94 |
| 1d | stopped at 1.5 ATR, target reached later | 2085 | 13.1 % reached it later (mirror direction 12.2 %); 55.4 % of all trades were stopped |
| 1d | MAE of trades that reached the target (ATR) | 1666 | p50 0.68 · p75 1.18 · p90 2.1 |

Reading: a stop that is never reached only helps if the AVERAGE (net ATR) goes up, not just the target-hit share; compare with the mirror column (the opposite direction on the same bars).


## Pre-registered tests (signals after the freeze date only; docs/PREREG_2026-11-01.md)

| hypothesis | n | win % | avg R | net avg R | t vs random | net 1st half (n) | net 2nd half (n) | PASS |
|---|---|---|---|---|---|---|---|---|
| H1 sess_amd + loc | 138 | 42.0 | 0.081 | -0.019 | -0.13 | -0.133 (69) | 0.096 (69) |  |
| H2 ohl_open + Late 20-24 | 312 | 36.5 | -0.07 | -0.17 | -1.53 | -0.176 (156) | -0.164 (156) |  |

Gate: n >= 100, t > 3.0, net > 0 overall and in both time halves. Under n = 100 it is not evidence, whatever the numbers say.


## Schools of analysis (all their detectors pooled)

| rank | school | n | avg R |
|---|---|---|---|
| 1 | Harmonic: Gartley (vol swings) | 3 | 1.5 |
| 2 | Harmonic: Crab | 5 | 1.0 |
| 3 | Harmonic: Cypher (vol swings) | 14 | 0.702 |
| 4 | Harmonic: Bat | 6 | 0.667 |
| 5 | Harmonic: Gartley | 9 | 0.666 |
| 6 | Harmonic: Cypher | 17 | 0.471 |
| 7 | Harmonic: Butterfly (vol swings) | 13 | 0.388 |
| 8 | Harmonic: Butterfly | 19 | 0.344 |
| 9 | Harmonic: Bat (vol swings) | 6 | 0.25 |
| 10 | Fibonacci | 3139 | 0.077 |
| 11 | Trend (hedge fund) | 2763 | 0.062 |
| 12 | Time (sessions) | 3083 | 0.042 |
| 13 | Trend (MA) | 14988 | 0.015 |
| 14 | Elliott wave | 3935 | 0.009 |
| 15 | SMC / ICT | 8981 | 0.009 |
| 16 | Wyckoff | 151 | 0.008 |
| 17 | Levels / breakouts | 12046 | -0.011 |
| 18 | Liquidity | 7931 | -0.025 |
| 19 | Momentum / divergence | 2521 | -0.035 |
| 20 | Price action | 982 | -0.04 |
| 21 | Chart patterns (range) | 645 | -0.059 |
| 22 | Intermarket (SMT) | 1635 | -0.07 |
| 23 | Harmonic: Crab (vol swings) | 3 | -0.167 |

## Best timeframe per detector (n >= 30)

| key | tf | n | win % | avg R | net avg R |
|---|---|---|---|---|---|
| breaker | 1m | 41 | 46.3 | 0.159 | 0.059 |
| breakout | 1m | 160 | 43.8 | 0.094 | -0.006 |
| cisd | 4h | 204 | 43.1 | 0.181 | 0.081 |
| crt | 1m | 80 | 42.5 | 0.09 | -0.01 |
| dbl | 1h | 152 | 44.7 | 0.134 | 0.034 |
| donch | 1d | 158 | 41.1 | 0.123 | 0.023 |
| ema_stack | 1d | 290 | 39.7 | 0.179 | 0.079 |
| ew3 | 1d | 62 | 38.7 | 0.053 | -0.047 |
| ew5 | 15m | 56 | 44.6 | 0.16 | 0.06 |
| ew_r2_d1 | 1h | 179 | 46.9 | 0.221 | 0.121 |
| ew_r2_d2 | 1h | 73 | 50.7 | 0.301 | 0.201 |
| ew_r2_v | 1m | 85 | 49.4 | 0.235 | 0.135 |
| ew_r3_d1 | 1d | 36 | 47.2 | 0.444 | 0.344 |
| ew_r3_d2 | 1d | 31 | 54.8 | 0.574 | 0.474 |
| ew_r3_v | 1d | 33 | 51.5 | 0.515 | 0.415 |
| fib | 1m | 399 | 46.1 | 0.19 | 0.09 |
| fvg | 1m | 899 | 41.0 | 0.062 | -0.038 |
| judas | 15m | 895 | 42.3 | 0.078 | -0.022 |
| level | 1m | 1257 | 41.8 | 0.073 | -0.027 |
| liqline | 1d | 147 | 39.5 | 0.145 | 0.045 |
| m2022 | 1d | 91 | 47.3 | 0.36 | 0.26 |
| ma_cross | 1d | 138 | 42.0 | 0.216 | 0.116 |
| macd_div | 1d | 75 | 44.0 | 0.268 | 0.168 |
| msb_ob | 1m | 323 | 47.7 | 0.216 | 0.116 |
| ob | 1m | 294 | 42.2 | 0.093 | -0.007 |
| ohl_break | 1d | 57 | 43.9 | 0.18 | 0.08 |
| ohl_open | 1h | 852 | 39.7 | 0.046 | -0.054 |
| orb | 15m | 158 | 34.8 | -0.13 | -0.23 |
| ote | 1m | 156 | 50.0 | 0.3 | 0.2 |
| pa_engulf | 15m | 81 | 43.2 | 0.125 | 0.025 |
| pa_inside | 1m | 59 | 44.1 | 0.152 | 0.052 |
| pa_pin | 1h | 99 | 37.4 | 0.067 | -0.033 |
| po3 | 15m | 56 | 41.1 | 0.055 | -0.045 |
| rsi_div | 1m | 169 | 40.8 | 0.081 | -0.019 |
| sess_amd | 1m | 47 | 48.9 | 0.352 | 0.252 |
| sma1040 | 1d | 66 | 50.0 | 0.333 | 0.233 |
| smt | 1m | 252 | 41.7 | 0.057 | -0.043 |
| sweep | 1m | 423 | 39.7 | 0.022 | -0.078 |
| tlbreak | 1d | 151 | 43.0 | 0.163 | 0.063 |
| turtle55 | 1d | 81 | 46.9 | 0.279 | 0.179 |
| unicorn | 15m | 101 | 42.6 | 0.109 | 0.009 |
| vwap | 1d | 433 | 35.8 | 0.065 | -0.035 |
| wavec | 1h | 49 | 53.1 | 0.345 | 0.245 |
| wyck | 15m | 43 | 34.9 | -0.016 | -0.116 |
| zombie | 1d | 48 | 41.7 | 0.153 | 0.053 |

## Long vs short

| key | long n | long avg R | short n | short avg R |
|---|---|---|---|---|
| *ALL* | 0 | None | 0 | None |
| abc | 64 | 0.062 | 43 | 0.244 |
| breaker | 180 | -0.251 | 193 | 0.025 |
| breakout | 474 | -0.043 | 551 | 0.057 |
| cisd | 514 | -0.074 | 461 | 0.007 |
| crt | 489 | -0.119 | 445 | -0.016 |
| dbl | 267 | -0.081 | 345 | -0.06 |
| donch | 1086 | -0.06 | 1530 | 0.125 |
| ema_stack | 2242 | -0.087 | 2627 | 0.089 |
| ew3 | 494 | -0.073 | 504 | 0.025 |
| ew5 | 85 | -0.19 | 125 | 0.156 |
| ew_r2_d1 | 205 | -0.142 | 345 | 0.085 |
| ew_r2_d2 | 130 | -0.113 | 185 | 0.205 |
| ew_r2_v | 370 | -0.105 | 471 | 0.03 |
| ew_r3_d1 | 107 | -0.116 | 155 | 0.143 |
| ew_r3_d2 | 47 | -0.186 | 101 | 0.21 |
| ew_r3_v | 155 | -0.162 | 196 | 0.155 |
| fib | 1153 | -0.018 | 1175 | 0.135 |
| fvg | 1613 | -0.032 | 1433 | 0.071 |
| harm_bat | 3 | -0.167 | 1 | 1.5 |
| harm_bat_tight | 1 | 1.5 | 1 | 1.5 |
| harm_butterfly | 10 | -0.196 | 6 | 0.667 |
| harm_butterfly_tight | 1 | 1.5 | 2 | 1.5 |
| harm_crab | 4 | 0.875 | 0 | None |
| harm_crab_tight | 1 | 1.5 | 0 | None |
| harm_cypher | 4 | -1.0 | 8 | 0.875 |
| harm_cypher_tight | 1 | -1.0 | 4 | 1.5 |
| harm_gartley | 4 | 0.25 | 4 | 0.875 |
| harm_gartley_tight | 0 | None | 1 | 1.5 |
| harm_vol_bat | 2 | -1.0 | 3 | 0.667 |
| harm_vol_bat_tight | 0 | None | 1 | 1.5 |
| harm_vol_butterfly | 8 | 0.317 | 2 | 0.25 |
| harm_vol_butterfly_tight | 2 | 1.5 | 1 | -1.0 |
| harm_vol_crab | 2 | -1.0 | 1 | 1.5 |
| harm_vol_cypher | 3 | -1.0 | 8 | 1.354 |
| harm_vol_cypher_tight | 1 | -1.0 | 2 | 1.5 |
| harm_vol_gartley | 1 | 1.5 | 2 | 1.5 |
| judas | 1248 | 0.027 | 1022 | 0.091 |
| kzs | 21 | 0.071 | 21 | -0.167 |
| level | 3266 | -0.061 | 1706 | 0.032 |
| liqline | 1244 | -0.067 | 1349 | 0.08 |
| m2022 | 301 | -0.024 | 363 | 0.147 |
| ma_cross | 1432 | -0.006 | 1348 | 0.077 |
| macd_div | 776 | -0.091 | 592 | 0.015 |
| msb_ob | 1004 | -0.067 | 925 | 0.119 |
| ob | 718 | -0.11 | 873 | 0.152 |
| ohl_break | 370 | -0.099 | 400 | -0.073 |
| ohl_open | 1505 | -0.06 | 1570 | 0.09 |
| orb | 78 | -0.167 | 83 | -0.096 |
| ote | 415 | 0.021 | 396 | 0.238 |
| pa_engulf | 150 | -0.15 | 133 | 0.243 |
| pa_inside | 182 | -0.09 | 181 | -0.038 |
| pa_pin | 163 | -0.158 | 136 | 0.106 |
| pa_star | 21 | -0.643 | 16 | -0.062 |
| po3 | 67 | 0.091 | 53 | -0.147 |
| rect | 10 | 0.0 | 23 | 0.18 |
| rsi_div | 598 | -0.101 | 555 | 0.059 |
| sess_amd | 258 | -0.104 | 232 | 0.236 |
| sma1040 | 34 | 0.396 | 32 | 0.265 |
| smt | 829 | -0.138 | 806 | -0.0 |
| sweep | 1992 | -0.113 | 1566 | 0.031 |
| tlbreak | 1111 | -0.087 | 1093 | 0.106 |
| turtle55 | 39 | 0.192 | 42 | 0.36 |
| unicorn | 209 | -0.293 | 194 | 0.123 |
| vwap | 3399 | -0.067 | 3940 | 0.081 |
| wavec | 74 | -0.163 | 79 | 0.354 |
| wyck | 90 | -0.011 | 61 | 0.037 |
| zombie | 439 | -0.042 | 407 | 0.08 |

## Trend filter: signal WITH vs AGAINST the 100-bar trend (time-series momentum)

| key | with n | with win % | with avg R | against n | against win % | against avg R |
|---|---|---|---|---|---|---|
| *ALL* | 37126 | 38.5 | 0.012 | 25369 | 37.9 | -0.002 |
| abc | 31 | 48.4 | 0.36 | 74 | 39.2 | 0.072 |
| breaker | 203 | 37.4 | -0.016 | 169 | 27.8 | -0.228 |
| breakout | 702 | 38.3 | -0.013 | 323 | 40.9 | 0.063 |
| cisd | 351 | 35.6 | -0.065 | 622 | 37.0 | -0.016 |
| crt | 353 | 34.6 | -0.072 | 579 | 34.2 | -0.069 |
| dbl | 385 | 36.1 | -0.085 | 226 | 37.6 | -0.038 |
| donch | 2285 | 40.7 | 0.062 | 325 | 37.2 | -0.041 |
| ema_stack | 3944 | 38.6 | 0.014 | 885 | 38.6 | 0.005 |
| ew3 | 625 | 39.5 | 0.006 | 367 | 36.5 | -0.071 |
| ew5 | 171 | 39.2 | 0.074 | 39 | 28.2 | -0.242 |
| ew_r2_d1 | 340 | 38.8 | 0.018 | 210 | 35.2 | -0.027 |
| ew_r2_d2 | 180 | 39.4 | 0.075 | 135 | 39.3 | 0.071 |
| ew_r2_v | 501 | 36.1 | -0.051 | 338 | 36.4 | 0.008 |
| ew_r3_d1 | 223 | 37.2 | 0.03 | 39 | 38.5 | 0.076 |
| ew_r3_d2 | 129 | 36.4 | 0.061 | 19 | 47.4 | 0.238 |
| ew_r3_v | 299 | 36.1 | -0.009 | 52 | 44.2 | 0.152 |
| fib | 1169 | 39.9 | 0.064 | 1139 | 39.9 | 0.05 |
| fvg | 1779 | 37.4 | -0.015 | 1215 | 40.1 | 0.061 |
| harm_bat | 0 | None | None | 4 | 50.0 | 0.25 |
| harm_bat_tight | 0 | None | None | 2 | 100.0 | 1.5 |
| harm_butterfly | 8 | 62.5 | 0.562 | 8 | 25.0 | -0.308 |
| harm_butterfly_tight | 2 | 100.0 | 1.5 | 1 | 100.0 | 1.5 |
| harm_crab | 0 | None | None | 4 | 75.0 | 0.875 |
| harm_crab_tight | 0 | None | None | 1 | 100.0 | 1.5 |
| harm_cypher | 2 | 0.0 | -1.0 | 10 | 60.0 | 0.5 |
| harm_cypher_tight | 1 | 0.0 | -1.0 | 4 | 100.0 | 1.5 |
| harm_gartley | 3 | 100.0 | 1.5 | 5 | 40.0 | 0.0 |
| harm_gartley_tight | 0 | None | None | 1 | 100.0 | 1.5 |
| harm_vol_bat | 2 | 50.0 | 0.25 | 3 | 33.3 | -0.167 |
| harm_vol_bat_tight | 1 | 100.0 | 1.5 | 0 | None | None |
| harm_vol_butterfly | 3 | 33.3 | -0.167 | 7 | 57.1 | 0.506 |
| harm_vol_butterfly_tight | 1 | 0.0 | -1.0 | 2 | 100.0 | 1.5 |
| harm_vol_crab | 0 | None | None | 3 | 33.3 | -0.167 |
| harm_vol_cypher | 3 | 33.3 | 0.277 | 8 | 75.0 | 0.875 |
| harm_vol_cypher_tight | 1 | 0.0 | -1.0 | 2 | 100.0 | 1.5 |
| harm_vol_gartley | 1 | 100.0 | 1.5 | 2 | 100.0 | 1.5 |
| judas | 1514 | 41.7 | 0.066 | 740 | 40.3 | 0.041 |
| kzs | 11 | 45.5 | 0.136 | 31 | 35.5 | -0.113 |
| level | 2518 | 38.6 | 0.001 | 2401 | 35.8 | -0.061 |
| liqline | 1487 | 38.2 | -0.011 | 1088 | 39.9 | 0.045 |
| m2022 | 412 | 40.3 | 0.076 | 249 | 40.6 | 0.07 |
| ma_cross | 1648 | 38.6 | 0.021 | 1102 | 40.8 | 0.064 |
| macd_div | 255 | 36.1 | -0.035 | 1106 | 35.8 | -0.046 |
| msb_ob | 968 | 38.4 | 0.018 | 946 | 39.3 | 0.019 |
| ob | 896 | 37.1 | -0.017 | 681 | 41.7 | 0.089 |
| ohl_break | 454 | 34.6 | -0.109 | 308 | 37.7 | -0.027 |
| ohl_open | 1661 | 39.5 | 0.031 | 1404 | 37.7 | 0.001 |
| orb | 109 | 29.4 | -0.266 | 51 | 47.1 | 0.176 |
| ote | 353 | 39.7 | 0.05 | 444 | 44.8 | 0.172 |
| pa_engulf | 141 | 37.6 | -0.015 | 142 | 40.8 | 0.084 |
| pa_inside | 220 | 37.7 | 0.004 | 143 | 30.8 | -0.168 |
| pa_pin | 130 | 39.2 | 0.108 | 169 | 31.4 | -0.15 |
| pa_star | 16 | 37.5 | -0.062 | 21 | 14.3 | -0.643 |
| po3 | 48 | 31.2 | -0.137 | 71 | 40.8 | 0.048 |
| rect | 22 | 40.9 | 0.12 | 11 | 45.5 | 0.136 |
| rsi_div | 270 | 40.0 | 0.084 | 875 | 35.5 | -0.054 |
| sess_amd | 205 | 43.9 | 0.14 | 283 | 37.8 | -0.005 |
| sma1040 | 27 | 40.7 | 0.07 | 39 | 56.4 | 0.515 |
| smt | 846 | 33.1 | -0.124 | 788 | 38.8 | -0.011 |
| sweep | 1517 | 36.3 | -0.03 | 2032 | 35.1 | -0.063 |
| tlbreak | 1023 | 38.7 | 0.005 | 1175 | 38.3 | 0.014 |
| turtle55 | 61 | 45.9 | 0.245 | 20 | 50.0 | 0.383 |
| unicorn | 208 | 39.9 | 0.059 | 194 | 26.8 | -0.265 |
| vwap | 5856 | 38.8 | 0.022 | 1436 | 38.0 | -0.016 |
| wavec | 45 | 46.7 | 0.346 | 108 | 38.9 | 0.003 |
| wyck | 61 | 34.4 | 0.012 | 90 | 35.6 | 0.006 |
| zombie | 446 | 39.7 | 0.024 | 398 | 38.9 | 0.012 |

## Time of day (UTC session, intraday bars) and weekday - every detector pooled

| when | n | win % | avg R |
|---|---|---|---|
| Fri | 7425 | 33.5 | -0.002 |
| Mon | 7623 | 40.7 | 0.04 |
| Sat | 10046 | 36.7 | -0.045 |
| Sun | 14763 | 39.2 | 0.012 |
| Thu | 7744 | 37.4 | -0.001 |
| Tue | 7751 | 39.9 | 0.016 |
| Wed | 7543 | 39.8 | 0.024 |
| Asia 00-07 | 16408 | 39.2 | 0.013 |
| Late 20-24 | 8566 | 37.2 | -0.036 |
| London 07-12 | 16218 | 40.2 | 0.037 |
| New York 12-20 | 17941 | 36.5 | -0.023 |

## Chain grades (docs/PIPELINE.md): every detector signal tagged with 5 context layers - htf trend, location (discount/premium), volume, volatility regime, session

Gate for a grade to count: n >= 100, t > 3 vs random direction, avg R > 0 in BOTH halves (first half = in-sample, second half = out-of-sample).

| group | n | win % | avg R | random avg R | t | 1st half n | 1st half avg R | 2nd half n | 2nd half avg R | passes gate |
|---|---|---|---|---|---|---|---|---|---|---|
| all signals | 62895 | 38.2 | 0.005 | -0.008 | +2.13 | 27355 | -0.021 | 35540 | 0.025 |  |
| grade A+++ | 469 | 39.7 | 0.1 | -0.098 | +3.46 | 201 | 0.123 | 268 | 0.083 | YES |
| grade A+ | 8829 | 38.2 | 0.02 | 0.05 | -1.84 | 3887 | 0.023 | 4942 | 0.017 |  |
| grade A | 21324 | 37.9 | 0.007 | -0.022 | +2.79 | 8702 | -0.042 | 12622 | 0.042 |  |
| grade B | 21516 | 38.3 | -0.0 | -0.025 | +2.28 | 9551 | -0.047 | 11965 | 0.037 |  |
| grade C | 10757 | 38.8 | -0.005 | 0.009 | -0.96 | 5014 | 0.027 | 5743 | -0.033 |  |
| layer htf | 37126 | 38.5 | 0.012 | 0.0 | +1.40 | 16016 | -0.037 | 21110 | 0.048 |  |
| layer loc | 13591 | 36.9 | -0.018 | -0.031 | +1.01 | 5703 | -0.024 | 7888 | -0.013 |  |
| layer vol | 19481 | 39.0 | 0.013 | 0.002 | +0.97 | 8616 | -0.017 | 10865 | 0.037 |  |
| layer reg | 45910 | 37.9 | 0.009 | -0.003 | +1.61 | 20035 | -0.015 | 25875 | 0.028 |  |
| layer time | 37921 | 38.1 | 0.011 | -0.008 | +2.30 | 15760 | -0.016 | 22161 | 0.03 |  |
| no htf | 25769 | 37.9 | -0.004 | -0.02 | +1.64 | 11339 | 0.002 | 14430 | -0.009 |  |
| no loc | 49304 | 38.6 | 0.011 | -0.002 | +1.87 | 21652 | -0.02 | 27652 | 0.036 |  |
| no vol | 43414 | 37.9 | 0.002 | -0.013 | +1.91 | 18739 | -0.022 | 24675 | 0.02 |  |
| no reg | 16985 | 39.2 | -0.005 | -0.023 | +1.45 | 7320 | -0.035 | 9665 | 0.017 |  |
| no time | 24974 | 38.5 | -0.004 | -0.009 | +0.55 | 11595 | -0.028 | 13379 | 0.017 |  |
| grade A / turtle55 | 33 | 57.6 | 0.565 | 0.268 | +1.02 | 13 | 0.607 | 20 | 0.538 |  |
| grade A+++ / vwap | 51 | 54.9 | 0.465 | 0.21 | +1.21 | 18 | 0.638 | 33 | 0.371 |  |
| no loc / sma1040 | 63 | 52.4 | 0.388 | 0.288 | +0.49 | 17 | 0.324 | 46 | 0.412 |  |
| grade C / ote | 112 | 51.8 | 0.344 | 0.13 | +1.43 | 53 | 0.516 | 59 | 0.19 |  |
| grade A / ew5 | 86 | 46.5 | 0.298 | 0.015 | +2.04 | 29 | 0.298 | 57 | 0.298 |  |
| no loc / turtle55 | 81 | 46.9 | 0.279 | 0.139 | +0.86 | 30 | 0.393 | 51 | 0.212 |  |
| grade B / abc | 33 | 45.5 | 0.255 | 0.036 | +0.80 | 14 | 0.25 | 19 | 0.258 |  |
| grade B / pa_inside | 103 | 47.6 | 0.231 | -0.027 | +1.51 | 53 | 0.038 | 50 | 0.436 |  |
| grade C / ew_r2_d1 | 53 | 47.2 | 0.23 | -0.131 | +1.93 | 18 | 0.218 | 35 | 0.235 |  |
| grade C / ew_r2_v | 99 | 47.5 | 0.214 | 0.053 | +1.07 | 43 | 0.324 | 56 | 0.129 |  |
| loc / ote | 383 | 46.0 | 0.2 | -0.1 | +3.85 | 164 | 0.184 | 219 | 0.212 | YES |
| grade A / wavec | 41 | 41.5 | 0.199 | 0.084 | +0.44 | 17 | 0.095 | 24 | 0.272 |  |
| no loc / abc | 69 | 42.0 | 0.192 | 0.033 | +0.84 | 29 | 0.102 | 40 | 0.258 |  |
| grade C / zombie | 163 | 46.0 | 0.184 | 0.27 | -0.70 | 80 | 0.302 | 83 | 0.071 |  |
| grade A+ / ew3 | 135 | 45.9 | 0.182 | 0.122 | +0.44 | 56 | 0.222 | 79 | 0.153 |  |

## Conflicts (pointing opposite ways on the same bar)

| a | b | together | opposite | % |
|---|---|---|---|---|
| level | vwap | 8379 | 3949 | 47.1 |
| sweep | vwap | 6294 | 3880 | 61.6 |
| ema_stack | sweep | 3258 | 2445 | 75.0 |
| ema_stack | level | 4135 | 2012 | 48.7 |
| fvg | vwap | 4553 | 1727 | 37.9 |
| ohl_open | vwap | 3990 | 1679 | 42.1 |
| macd_div | vwap | 2081 | 1652 | 79.4 |
| level | sweep | 3545 | 1559 | 44.0 |
| msb_ob | vwap | 2825 | 1532 | 54.2 |
| fib | vwap | 2997 | 1488 | 49.6 |
| rsi_div | vwap | 1767 | 1384 | 78.3 |
| fvg | level | 3241 | 1331 | 41.1 |
| ob | vwap | 2547 | 1300 | 51.0 |
| level | ma_cross | 2557 | 1287 | 50.3 |
| tlbreak | vwap | 2593 | 1274 | 49.1 |
| ma_cross | sweep | 1974 | 1260 | 63.8 |
| liqline | vwap | 3386 | 1230 | 36.3 |
| ma_cross | vwap | 4152 | 1230 | 29.6 |
| smt | vwap | 2621 | 1208 | 46.1 |
| level | ohl_open | 2296 | 1191 | 51.9 |
| judas | level | 2548 | 1176 | 46.2 |
| judas | sweep | 1644 | 1060 | 64.5 |
| judas | vwap | 3828 | 993 | 25.9 |
| liqline | sweep | 1758 | 943 | 53.6 |
| cisd | vwap | 1321 | 934 | 70.7 |

## Confluence: more agreeing families = better?

| agreeing families | n | win % | avg R |
|---|---|---|---|
| 1 families | 26 | 42.3 | 0.272 |
| 2 families | 390 | 42.3 | 0.127 |
| 2 families (with opposition) | 1317 | 38.4 | 0.017 |
| 3 families | 1172 | 38.3 | 0.026 |
| 3 families (with opposition) | 4539 | 38.2 | 0.006 |
| 4+ families | 1037 | 35.9 | -0.07 |
| 4+ families (with opposition) | 4146 | 38.9 | 0.015 |

## Gann time cycles: another swing pivot within +-2 bars of pivot + 30/45/60/90/120/144/180 bars vs ordinary offsets

| tf | Gann hit % | Gann tries | ordinary hit % | ordinary tries | difference (sigma) |
|---|---|---|---|---|---|
| 1m | 87.3 | 38432 | 87.0 | 531131 | +1.4 |
| 1m shapes 120/180/240/360 deg | 85.1 | 16117 | 85.1 | 15945 | -0.3 |
| 15m | 66.5 | 20120 | 66.3 | 277149 | +0.6 |
| 15m shapes 120/180/240/360 deg | 64.2 | 10155 | 64.2 | 10274 | -0.1 |
| 1h | 57.5 | 15881 | 57.4 | 219901 | +0.4 |
| 1h shapes 120/180/240/360 deg | 56.4 | 8759 | 56.3 | 8747 | +0.1 |
| 4h | 56.5 | 12056 | 57.5 | 166540 | -2.2 |
| 4h shapes 120/180/240/360 deg | 56.9 | 6786 | 57.0 | 6799 | -0.1 |
| 1d | 54.8 | 3263 | 55.5 | 43967 | -0.8 |
| 1d shapes 120/180/240/360 deg | 56.9 | 2070 | 56.3 | 2078 | +0.6 |

Rough sigma (overlapping tries). Above +3 on several timeframes would be evidence for Gann timing; around 0 = ordinary offsets. Random-walk self-tests: fixed counts -1.2; shapes (control = same points with the cycle length of another swing) +0.4 to +2.5 over 4 seeds, so only > +3 on several timeframes counts.

## Gann zone trades OUT OF SAMPLE (walk-forward: grid refitted on everything before each 10 % slice of the last half, traded only in that slice; Workspace rule incl. time stop)

| tf | trades | win % | avg R | random-direction avg R | difference (t) |
|---|---|---|---|---|---|
| 15m | 71 | 26.8 | +0.550 | +0.621 | -0.20 |
| 1d | 49 | 36.7 | -0.077 | +0.166 | -0.79 |
| 1h | 126 | 26.2 | -0.043 | -0.088 | +0.29 |
| 4h | 113 | 33.6 | +0.147 | -0.144 | +1.58 |

Random-walk self-test (walk-forward, 6 x 5000 bars): +0.07R vs random -0.02R, t +0.65 (198 trades) - so only t > +3 with n >= 100 on several timeframes counts as evidence. No costs.

## Gann astro: lunar phase (daily bars, all symbols pooled; Dichev & Janes 2001 found new-moon days about twice the full-moon days)

| window | days | mean daily return % |
|---|---|---|
| 15 days around new moon | 2365 | -0.101 |
| 15 days around full moon | 2433 | 0.017 |

Difference t = -1.48 (|t| > 2 would be a hint, > 3 evidence; overlapping symbols are correlated, so this is generous).

## Exit variants on the SAME entries (RR and break-even stop)

Which target / exit gives the best expectancy. Break-even break = win rate needed = 1/(1+RR). t = mean R vs 0 (paired across the same entries, roughly). Only the totals below are for the whole pool; per-detector rows are in the JSON.

Costs: 0.1R per trade assumed (net column = avg R - costs). Costs are a planning estimate, not measured.

| exit | n | win % | avg R | net avg R (after costs) | total R | t |
|---|---|---|---|---|---|---|
| rr1.0 | 62895 | 49.1 | -0.017 | -0.117 | -1058.2 | -4.26 |
| rr1.5 | 62895 | 40.7 | 0.005 | -0.095 | 322.8 | +1.07 |
| rr2.0 | 62895 | 35.5 | 0.024 | -0.076 | 1511.3 | +4.36 |
| rr3.0 | 62895 | 30.3 | 0.062 | -0.038 | 3886.6 | +9.32 |
| rr1.5_be | 62895 | 35.0 | 0.007 | -0.093 | 445.3 | +1.58 |
| rr2.0_be | 62895 | 27.9 | 0.024 | -0.076 | 1492.8 | +4.81 |
| rr1.5_h16 | 62895 | 42.3 | 0.009 | -0.091 | 577.2 | +2.04 |
| rr2.0_h16 | 62895 | 39.0 | 0.021 | -0.079 | 1345.1 | +4.27 |
| pt_1.5_3 | 62895 | 49.0 | 0.042 | -0.058 | 2625.7 | +8.92 |
| pt_1.0_3 | 62895 | 49.1 | 0.027 | -0.073 | 1711.4 | +6.22 |
| pt_1.5_5 | 62895 | 49.0 | 0.059 | -0.041 | 3738.3 | +12.21 |
| trail_only | 62895 | 49.0 | 0.107 | 0.007 | 6699.5 | +18.80 |

## Exit variant x timeframe x trend (is the htf sign flip caused by the exit? docs/PREREG_2026-11-01.md)

Same entries, every detector pooled. If 'with' stays below 'against' on 1h / 1m under every exit, the exit is not the cause.

| tf | exit | with n | with avg R | with t | against n | against avg R | against t |
|---|---|---|---|---|---|---|---|
| 15m | rr1.0 | 10401 | -0.027 | -2.71 | 7290 | -0.021 | -1.77 |
| 15m | rr1.5 | 10401 | 0.006 | +0.51 | 7290 | -0.03 | -2.11 |
| 15m | rr2.0 | 10401 | 0.024 | +1.71 | 7290 | -0.015 | -0.91 |
| 15m | rr3.0 | 10401 | 0.074 | +4.39 | 7290 | -0.025 | -1.29 |
| 15m | rr1.5_be | 10401 | -0.008 | -0.74 | 7290 | -0.009 | -0.68 |
| 15m | rr2.0_be | 10401 | -0.007 | -0.61 | 7290 | 0.005 | +0.38 |
| 15m | rr1.5_h16 | 10401 | -0.001 | -0.12 | 7290 | -0.01 | -0.77 |
| 15m | rr2.0_h16 | 10401 | -0.003 | -0.26 | 7290 | 0.006 | +0.44 |
| 15m | pt_1.5_3 | 10401 | 0.004 | +0.33 | 7290 | 0.02 | +1.48 |
| 15m | pt_1.0_3 | 10401 | -0.006 | -0.55 | 7290 | 0.013 | +1.00 |
| 15m | pt_1.5_5 | 10401 | 0.014 | +1.25 | 7290 | 0.033 | +2.34 |
| 15m | trail_only | 10401 | 0.036 | +2.77 | 7290 | 0.071 | +4.41 |
| 1d | rr1.0 | 2223 | -0.045 | -2.17 | 1539 | 0.091 | +3.68 |
| 1d | rr1.5 | 2223 | -0.024 | -1.01 | 1539 | 0.175 | +5.81 |
| 1d | rr2.0 | 2223 | 0.007 | +0.25 | 1539 | 0.258 | +7.50 |
| 1d | rr3.0 | 2223 | 0.045 | +1.45 | 1539 | 0.35 | +8.50 |
| 1d | rr1.5_be | 2223 | -0.037 | -1.61 | 1539 | 0.151 | +5.26 |
| 1d | rr2.0_be | 2223 | -0.007 | -0.28 | 1539 | 0.213 | +6.60 |
| 1d | rr1.5_h16 | 2223 | -0.018 | -0.74 | 1539 | 0.143 | +4.86 |
| 1d | rr2.0_h16 | 2223 | 0.02 | +0.76 | 1539 | 0.203 | +6.12 |
| 1d | pt_1.5_3 | 2223 | -0.008 | -0.35 | 1539 | 0.194 | +6.36 |
| 1d | pt_1.0_3 | 2223 | -0.016 | -0.74 | 1539 | 0.164 | +5.81 |
| 1d | pt_1.5_5 | 2223 | -0.012 | -0.51 | 1539 | 0.21 | +6.66 |
| 1d | trail_only | 2223 | 0.005 | +0.18 | 1539 | 0.268 | +7.28 |
| 1h | rr1.0 | 10030 | -0.004 | -0.37 | 7360 | -0.018 | -1.55 |
| 1h | rr1.5 | 10030 | -0.003 | -0.25 | 7360 | -0.002 | -0.13 |
| 1h | rr2.0 | 10030 | -0.0 | -0.00 | 7360 | 0.019 | +1.16 |
| 1h | rr3.0 | 10030 | 0.021 | +1.28 | 7360 | 0.022 | +1.15 |
| 1h | rr1.5_be | 10030 | -0.004 | -0.39 | 7360 | -0.004 | -0.28 |
| 1h | rr2.0_be | 10030 | 0.001 | +0.07 | 7360 | 0.02 | +1.37 |
| 1h | rr1.5_h16 | 10030 | 0.012 | +1.04 | 7360 | -0.001 | -0.11 |
| 1h | rr2.0_h16 | 10030 | 0.003 | +0.21 | 7360 | 0.016 | +1.09 |
| 1h | pt_1.5_3 | 10030 | 0.02 | +1.73 | 7360 | 0.023 | +1.67 |
| 1h | pt_1.0_3 | 10030 | 0.018 | +1.70 | 7360 | 0.015 | +1.16 |
| 1h | pt_1.5_5 | 10030 | 0.029 | +2.52 | 7360 | 0.029 | +2.11 |
| 1h | trail_only | 10030 | 0.06 | +4.48 | 7360 | 0.06 | +3.85 |
| 1m | rr1.0 | 6717 | -0.044 | -3.64 | 3770 | -0.004 | -0.24 |
| 1m | rr1.5 | 6717 | 0.039 | +2.62 | 3770 | 0.058 | +2.91 |
| 1m | rr2.0 | 6717 | 0.106 | +6.05 | 3770 | 0.103 | +4.44 |
| 1m | rr3.0 | 6717 | 0.231 | +10.50 | 3770 | 0.18 | +6.23 |
| 1m | rr1.5_be | 6717 | 0.036 | +2.51 | 3770 | 0.065 | +3.43 |
| 1m | rr2.0_be | 6717 | 0.094 | +5.89 | 3770 | 0.112 | +5.28 |
| 1m | rr1.5_h16 | 6717 | 0.036 | +2.56 | 3770 | 0.055 | +2.92 |
| 1m | rr2.0_h16 | 6717 | 0.094 | +5.88 | 3770 | 0.101 | +4.70 |
| 1m | pt_1.5_3 | 6717 | 0.14 | +8.78 | 3770 | 0.138 | +6.74 |
| 1m | pt_1.0_3 | 6717 | 0.094 | +6.41 | 3770 | 0.099 | +5.22 |
| 1m | pt_1.5_5 | 6717 | 0.206 | +11.79 | 3770 | 0.186 | +8.40 |
| 1m | trail_only | 6717 | 0.366 | +16.45 | 3770 | 0.297 | +10.85 |
| 4h | rr1.0 | 7755 | 0.001 | +0.12 | 5410 | -0.018 | -1.38 |
| 4h | rr1.5 | 7755 | 0.024 | +1.77 | 5410 | -0.058 | -3.61 |
| 4h | rr2.0 | 7755 | 0.032 | +2.07 | 5410 | -0.092 | -5.17 |
| 4h | rr3.0 | 7755 | 0.08 | +4.42 | 5410 | -0.11 | -5.45 |
| 4h | rr1.5_be | 7755 | 0.026 | +2.05 | 5410 | -0.021 | -1.41 |
| 4h | rr2.0_be | 7755 | 0.026 | +1.89 | 5410 | -0.032 | -1.97 |
| 4h | rr1.5_h16 | 7755 | 0.021 | +1.62 | 5410 | -0.039 | -2.59 |
| 4h | rr2.0_h16 | 7755 | 0.016 | +1.14 | 5410 | -0.058 | -3.53 |
| 4h | pt_1.5_3 | 7755 | 0.056 | +4.22 | 5410 | -0.016 | -1.08 |
| 4h | pt_1.0_3 | 7755 | 0.038 | +3.06 | 5410 | -0.018 | -1.27 |
| 4h | pt_1.5_5 | 7755 | 0.063 | +4.66 | 5410 | -0.012 | -0.77 |
| 4h | trail_only | 7755 | 0.088 | +5.81 | 5410 | -0.009 | -0.51 |
