# Strategy lab - real candles (2026-12-04)

Symbols: HL:xyz:GOLD, HL:xyz:SILVER, HL:xyz:CL, HL:xyz:BRENTOIL, HL:xyz:EUR, HL:xyz:JPY, HL:xyz:GBP, HL:xyz:SP500, HL:xyz:XYZ100, BTC-USDT, ETH-USDT, SOL-USDT · timeframes: 1m, 15m, 1h, 4h, 1d · stop 1.5 ATR, target 1.5R, break-even win rate 40% · avg R has no costs; the net column takes 0.1R per trade off (planning estimate) · n < 30 = not evidence.

## Every detector on its own (all timeframes)

| rank | key | school | n | win % | avg R | net avg R | random win % | random avg R | edge |
|---|---|---|---|---|---|---|---|---|---|
| 1 | sma1040 | Trend (hedge fund) | 52 | 61.5 | 0.664 | 0.564 | 30.8 | -0.041 | YES |
| 2 | turtle55 | Trend (hedge fund) | 89 | 44.9 | 0.267 | 0.167 | 43.8 | 0.216 |  |
| 3 | wavec | Elliott wave | 179 | 44.1 | 0.173 | 0.073 | 31.8 | -0.157 |  |
| 4 | dbl | Chart patterns (range) | 675 | 42.5 | 0.097 | -0.003 | 37.5 | -0.015 |  |
| 5 | rect | Chart patterns (range) | 32 | 43.8 | 0.094 | -0.006 | 43.8 | 0.094 |  |
| 6 | donch | Trend (hedge fund) | 2804 | 41.7 | 0.088 | -0.012 | 39.6 | 0.036 |  |
| 7 | breakout | Levels / breakouts | 1078 | 42.1 | 0.083 | -0.017 | 40.2 | 0.041 |  |
| 8 | ma_cross | Trend (MA) | 2793 | 41.1 | 0.075 | -0.025 | 39.2 | 0.026 |  |
| 9 | m2022 | SMC / ICT | 723 | 40.4 | 0.068 | -0.032 | 36.0 | -0.035 |  |
| 10 | abc | Elliott wave | 147 | 38.1 | 0.052 | -0.048 | 38.1 | 0.008 |  |
| 11 | liqline | Liquidity | 2775 | 40.2 | 0.051 | -0.049 | 39.5 | 0.033 |  |
| 12 | ohl_break | Levels / breakouts | 844 | 40.5 | 0.047 | -0.053 | 42.4 | 0.099 |  |
| 13 | judas | Time (sessions) | 2696 | 40.7 | 0.046 | -0.054 | 39.8 | 0.034 |  |
| 14 | vwap | Trend (MA) | 7447 | 39.7 | 0.045 | -0.055 | 37.7 | -0.004 |  |
| 15 | ew_r2_d1 | Elliott wave | 590 | 38.6 | 0.045 | -0.055 | 40.7 | 0.095 |  |
| 16 | ew3 | Elliott wave | 1014 | 39.9 | 0.036 | -0.064 | 36.5 | -0.041 |  |
| 17 | ew_r2_d2 | Elliott wave | 334 | 38.0 | 0.036 | -0.064 | 36.2 | -0.01 |  |
| 18 | ema_stack | Trend (MA) | 4990 | 39.4 | 0.03 | -0.07 | 38.5 | 0.014 |  |
| 19 | fvg | SMC / ICT | 3098 | 39.2 | 0.028 | -0.072 | 37.8 | -0.008 |  |
| 20 | tlbreak | Levels / breakouts | 2280 | 38.9 | 0.021 | -0.079 | 37.8 | -0.006 |  |
| 21 | sess_amd | Time (sessions) | 470 | 39.1 | 0.017 | -0.083 | 32.3 | -0.171 |  |
| 22 | ote | Fibonacci | 838 | 38.9 | 0.013 | -0.087 | 38.2 | -0.006 |  |
| 23 | ohl_open | Levels / breakouts | 3203 | 38.4 | 0.009 | -0.091 | 38.2 | -0.001 |  |
| 24 | fib | Fibonacci | 2380 | 38.2 | 0.008 | -0.092 | 37.6 | -0.004 |  |
| 25 | ob | SMC / ICT | 1488 | 37.9 | 0.005 | -0.095 | 38.8 | 0.023 |  |
| 26 | pa_inside | Price action | 386 | 39.1 | 0.002 | -0.098 | 38.6 | -0.003 |  |
| 27 | unicorn | SMC / ICT | 437 | 37.5 | 0.001 | -0.099 | 37.8 | 0.012 |  |
| 28 | po3 | Time (sessions) | 125 | 36.8 | -0.003 | -0.103 | 33.6 | -0.09 |  |
| 29 | wyck | Wyckoff | 188 | 36.2 | -0.004 | -0.104 | 30.9 | -0.134 |  |
| 30 | macd_div | Momentum / divergence | 1378 | 37.2 | -0.013 | -0.113 | 38.0 | 0.0 |  |
| 31 | zombie | Liquidity | 871 | 38.1 | -0.014 | -0.114 | 38.6 | 0.006 |  |
| 32 | ew_r3_d2 | Elliott wave | 130 | 34.6 | -0.015 | -0.115 | 37.7 | 0.07 |  |
| 33 | pa_pin | Price action | 299 | 36.8 | -0.016 | -0.116 | 35.8 | -0.03 |  |
| 34 | ew_r3_d1 | Elliott wave | 281 | 34.2 | -0.017 | -0.117 | 38.1 | 0.101 |  |
| 35 | msb_ob | SMC / ICT | 1925 | 37.6 | -0.018 | -0.118 | 37.0 | -0.029 |  |
| 36 | smt | Intermarket (SMT) | 1692 | 37.6 | -0.02 | -0.12 | 39.4 | 0.039 |  |
| 37 | level | Levels / breakouts | 4880 | 37.7 | -0.021 | -0.121 | 37.9 | -0.014 |  |
| 38 | ew_r2_v | Elliott wave | 894 | 36.0 | -0.021 | -0.121 | 38.5 | 0.028 |  |
| 39 | rsi_div | Momentum / divergence | 1186 | 36.1 | -0.03 | -0.13 | 39.5 | 0.043 |  |
| 40 | ew5 | Elliott wave | 216 | 35.6 | -0.03 | -0.13 | 29.2 | -0.146 |  |
| 41 | crt | Liquidity | 1014 | 35.6 | -0.039 | -0.139 | 37.5 | 0.002 |  |
| 42 | sweep | Liquidity | 3731 | 35.4 | -0.055 | -0.155 | 36.9 | -0.021 |  |
| 43 | cisd | SMC / ICT | 1028 | 35.1 | -0.059 | -0.159 | 37.4 | -0.002 |  |
| 44 | breaker | SMC / ICT | 374 | 34.5 | -0.078 | -0.178 | 36.6 | -0.027 |  |
| 45 | ew_r3_v | Elliott wave | 380 | 33.2 | -0.081 | -0.181 | 40.0 | 0.089 |  |
| 46 | pa_engulf | Price action | 293 | 34.8 | -0.11 | -0.21 | 34.8 | -0.121 |  |
| 47 | orb | Time (sessions) | 181 | 34.8 | -0.121 | -0.221 | 30.4 | -0.231 |  |
| 48 | pa_star | Price action | 43 | 32.6 | -0.143 | -0.243 | 44.2 | 0.105 |  |
| 49 | kzs | Time (sessions) | 47 | 29.8 | -0.255 | -0.355 | 51.1 | 0.277 |  |
| 50 | harm_crab_tight | Harmonic: Crab | 1 | 100.0 | 1.5 | 1.4 | 100.0 | 1.5 |  |
| 51 | harm_cypher_tight | Harmonic: Cypher | 3 | 100.0 | 1.5 | 1.4 | 66.7 | 0.667 |  |
| 52 | harm_butterfly_tight | Harmonic: Butterfly | 2 | 100.0 | 1.5 | 1.4 | 0.0 | -1.0 |  |
| 53 | harm_vol_bat_tight | Harmonic: Bat (vol swings) | 3 | 66.7 | 0.667 | 0.567 | 66.7 | 0.667 |  |
| 54 | harm_vol_cypher_tight | Harmonic: Cypher (vol swings) | 5 | 60.0 | 0.5 | 0.4 | 60.0 | 0.5 |  |
| 55 | harm_cypher | Harmonic: Cypher | 12 | 58.3 | 0.458 | 0.358 | 66.7 | 0.667 |  |
| 56 | harm_vol_gartley | Harmonic: Gartley (vol swings) | 8 | 50.0 | 0.382 | 0.282 | 37.5 | 0.069 |  |
| 57 | harm_butterfly | Harmonic: Butterfly | 18 | 50.0 | 0.28 | 0.18 | 44.4 | 0.141 |  |
| 58 | harm_vol_crab | Harmonic: Crab (vol swings) | 4 | 50.0 | 0.25 | 0.15 | 50.0 | 0.25 |  |
| 59 | harm_bat_tight | Harmonic: Bat | 4 | 50.0 | 0.25 | 0.15 | 25.0 | -0.375 |  |
| 60 | harm_crab | Harmonic: Crab | 4 | 50.0 | 0.25 | 0.15 | 50.0 | 0.25 |  |
| 61 | harm_vol_cypher | Harmonic: Cypher (vol swings) | 19 | 47.4 | 0.184 | 0.084 | 47.4 | 0.184 |  |
| 62 | harm_vol_butterfly | Harmonic: Butterfly (vol swings) | 17 | 41.2 | 0.082 | -0.018 | 52.9 | 0.488 |  |
| 63 | harm_vol_bat | Harmonic: Bat (vol swings) | 7 | 42.9 | 0.071 | -0.029 | 57.1 | 0.429 |  |
| 64 | harm_threedrives | Harmonic: Three Drives | 8 | 37.5 | -0.062 | -0.162 | 0.0 | -0.759 |  |
| 65 | harm_vol_threedrives | Harmonic: Threedrives (vol swings) | 11 | 36.4 | -0.091 | -0.191 | 36.4 | 0.084 |  |
| 66 | harm_gartley | Harmonic: Gartley | 7 | 28.6 | -0.135 | -0.235 | 57.1 | 0.579 |  |
| 67 | harm_shark_tight | Harmonic: Shark | 6 | 33.3 | -0.167 | -0.267 | 16.7 | -0.583 |  |
| 68 | harm_threedrives_tight | Harmonic: Three Drives | 6 | 33.3 | -0.167 | -0.267 | 0.0 | -0.679 |  |
| 69 | harm_vol_deepcrab | Harmonic: Deepcrab (vol swings) | 13 | 23.1 | -0.191 | -0.291 | 30.8 | -0.072 |  |
| 70 | harm_deepcrab | Harmonic: Deep Crab | 7 | 28.6 | -0.286 | -0.386 | 28.6 | -0.286 |  |
| 71 | harm_vol_butterfly_tight | Harmonic: Butterfly (vol swings) | 4 | 25.0 | -0.375 | -0.475 | 50.0 | 0.25 |  |
| 72 | harm_vol_shark_tight | Harmonic: Shark (vol swings) | 12 | 25.0 | -0.375 | -0.475 | 50.0 | 0.25 |  |
| 73 | harm_shark | Harmonic: Shark | 12 | 25.0 | -0.375 | -0.475 | 16.7 | -0.583 |  |
| 74 | harm_vol_threedrives_tight | Harmonic: Threedrives (vol swings) | 8 | 25.0 | -0.375 | -0.475 | 25.0 | -0.134 |  |
| 75 | harm_bat | Harmonic: Bat | 9 | 22.2 | -0.444 | -0.544 | 44.4 | 0.111 |  |
| 76 | harm_vol_shark | Harmonic: Shark (vol swings) | 17 | 17.6 | -0.559 | -0.659 | 41.2 | 0.029 |  |
| 77 | harm_vol_crab_tight | Harmonic: Crab (vol swings) | 1 | 0.0 | -1.0 | -1.1 | 100.0 | 1.5 |  |
| 78 | harm_vol_altbat | Harmonic: Altbat (vol swings) | 2 | 0.0 | -1.0 | -1.1 | 0.0 | -1.0 |  |
| 79 | harm_altbat | Harmonic: Alternate Bat | 1 | 0.0 | -1.0 | -1.1 | 0.0 | -1.0 |  |

## Stop study: where should the stop sit? (same entries, target fixed at 2.25 ATR, results in ATR, cost 0.15 ATR)

| group | stop | n | target hit % | stopped % | avg ATR | net ATR | mirror avg ATR | t (net vs 0) |
|---|---|---|---|---|---|---|---|---|
| all | 1.0 ATR | 65229 | 31.0 | 66.9 | 0.04 | -0.11 | 0.039 | -18.79 |
| all | 1.5 ATR | 65229 | 38.7 | 57.2 | 0.026 | -0.124 | 0.005 | -17.53 |
| all | 2.0 ATR | 65229 | 44.3 | 49.3 | 0.019 | -0.131 | -0.016 | -16.22 |
| all | 2.5 ATR | 65229 | 48.2 | 43.0 | 0.0 | -0.15 | -0.032 | -16.74 |
| all | 3.0 ATR | 65229 | 50.9 | 37.9 | -0.024 | -0.174 | -0.058 | -17.91 |
| 1m | 1.0 ATR | 12450 | 34.7 | 64.6 | 0.137 | -0.013 | 0.13 | -0.96 |
| 1m | 1.5 ATR | 12450 | 41.9 | 56.9 | 0.092 | -0.058 | 0.06 | -3.53 |
| 1m | 2.0 ATR | 12450 | 47.2 | 50.6 | 0.051 | -0.099 | 0.005 | -5.26 |
| 1m | 2.5 ATR | 12450 | 51.6 | 45.6 | 0.019 | -0.131 | -0.054 | -6.26 |
| 1m | 3.0 ATR | 12450 | 54.5 | 41.4 | -0.03 | -0.18 | -0.123 | -7.85 |
| 15m | 1.0 ATR | 18027 | 31.3 | 67.4 | 0.038 | -0.112 | 0.087 | -10.03 |
| 15m | 1.5 ATR | 18027 | 39.0 | 58.5 | 0.01 | -0.14 | 0.046 | -10.33 |
| 15m | 2.0 ATR | 18027 | 44.8 | 51.3 | -0.013 | -0.163 | 0.015 | -10.51 |
| 15m | 2.5 ATR | 18027 | 49.0 | 45.7 | -0.042 | -0.192 | 0.008 | -11.11 |
| 15m | 3.0 ATR | 18027 | 52.4 | 40.8 | -0.063 | -0.213 | -0.023 | -11.31 |
| 1h | 1.0 ATR | 17429 | 29.9 | 67.2 | 0.016 | -0.134 | 0.003 | -11.90 |
| 1h | 1.5 ATR | 17429 | 37.7 | 57.2 | 0.002 | -0.148 | -0.014 | -10.86 |
| 1h | 2.0 ATR | 17429 | 43.7 | 49.2 | 0.006 | -0.144 | -0.009 | -9.25 |
| 1h | 2.5 ATR | 17429 | 47.7 | 43.1 | -0.014 | -0.164 | -0.015 | -9.50 |
| 1h | 3.0 ATR | 17429 | 50.3 | 38.6 | -0.058 | -0.208 | -0.044 | -11.07 |
| 4h | 1.0 ATR | 13534 | 29.0 | 68.8 | -0.02 | -0.17 | -0.033 | -13.40 |
| 4h | 1.5 ATR | 13534 | 37.6 | 57.4 | 0.001 | -0.149 | -0.053 | -9.63 |
| 4h | 2.0 ATR | 13534 | 43.4 | 48.1 | 0.029 | -0.121 | -0.058 | -6.91 |
| 4h | 2.5 ATR | 13534 | 46.5 | 39.8 | 0.036 | -0.114 | -0.061 | -5.97 |
| 4h | 3.0 ATR | 13534 | 48.9 | 32.7 | 0.06 | -0.09 | -0.034 | -4.38 |
| 1d | 1.0 ATR | 3789 | 29.1 | 64.0 | 0.051 | -0.099 | -0.061 | -4.13 |
| 1d | 1.5 ATR | 3789 | 35.5 | 50.5 | 0.082 | -0.068 | -0.067 | -2.42 |
| 1d | 2.0 ATR | 3789 | 38.8 | 40.0 | 0.092 | -0.058 | -0.117 | -1.86 |
| 1d | 2.5 ATR | 3789 | 41.0 | 32.5 | 0.083 | -0.067 | -0.12 | -1.97 |
| 1d | 3.0 ATR | 3789 | 42.0 | 27.0 | 0.045 | -0.105 | -0.15 | -2.91 |

| group | question | n | value |
|---|---|---|---|
| all | stopped at 1.5 ATR, target reached later | 47669 | 30.9 % reached it later (mirror direction 31.7 %); 73.1 % of all trades were stopped |
| all | MAE of trades that reached the target (ATR) | 40408 | p50 1.0 · p75 2.27 · p90 4.51 |
| 1m | stopped at 1.5 ATR, target reached later | 9351 | 33.2 % reached it later (mirror direction 33.2 %); 75.1 % of all trades were stopped |
| 1m | MAE of trades that reached the target (ATR) | 8386 | p50 0.95 · p75 2.38 · p90 4.74 |
| 15m | stopped at 1.5 ATR, target reached later | 14074 | 35.7 % reached it later (mirror direction 36.0 %); 78.1 % of all trades were stopped |
| 15m | MAE of trades that reached the target (ATR) | 12163 | p50 1.13 · p75 2.72 · p90 5.86 |
| 1h | stopped at 1.5 ATR, target reached later | 12944 | 32.4 % reached it later (mirror direction 34.8 %); 74.3 % of all trades were stopped |
| 1h | MAE of trades that reached the target (ATR) | 10876 | p50 1.06 · p75 2.39 · p90 4.48 |
| 4h | stopped at 1.5 ATR, target reached later | 9219 | 23.2 % reached it later (mirror direction 24.3 %); 68.1 % of all trades were stopped |
| 4h | MAE of trades that reached the target (ATR) | 7335 | p50 0.91 · p75 1.77 · p90 2.95 |
| 1d | stopped at 1.5 ATR, target reached later | 2081 | 13.6 % reached it later (mirror direction 12.0 %); 54.9 % of all trades were stopped |
| 1d | MAE of trades that reached the target (ATR) | 1648 | p50 0.71 · p75 1.24 · p90 2.01 |

Reading: a stop that is never reached only helps if the AVERAGE (net ATR) goes up, not just the target-hit share; compare with the mirror column (the opposite direction on the same bars).


## Pre-registered tests (signals after the freeze date only; docs/PREREG_2026-11-01.md)

| hypothesis | n | win % | avg R | net avg R | t vs random | net 1st half (n) | net 2nd half (n) | PASS |
|---|---|---|---|---|---|---|---|---|
| H1 sess_amd + loc | 145 | 37.2 | -0.04 | -0.14 | +0.67 | -0.243 (72) | -0.038 (73) |  |
| H2 ohl_open + Late 20-24 | 381 | 40.9 | 0.065 | -0.035 | +0.08 | -0.108 (190) | 0.038 (191) |  |

Gate: n >= 100, t > 3.0, net > 0 overall and in both time halves. Under n = 100 it is not evidence, whatever the numbers say.


## Schools of analysis (all their detectors pooled)

| rank | school | n | avg R |
|---|---|---|---|
| 1 | Harmonic: Cypher | 15 | 0.666 |
| 2 | Harmonic: Crab | 5 | 0.5 |
| 3 | Harmonic: Butterfly | 20 | 0.402 |
| 4 | Harmonic: Gartley (vol swings) | 8 | 0.382 |
| 5 | Harmonic: Cypher (vol swings) | 24 | 0.25 |
| 6 | Harmonic: Bat (vol swings) | 10 | 0.25 |
| 7 | Trend (hedge fund) | 2945 | 0.104 |
| 8 | Chart patterns (range) | 707 | 0.097 |
| 9 | Trend (MA) | 15230 | 0.046 |
| 10 | Time (sessions) | 3519 | 0.028 |
| 11 | Elliott wave | 4165 | 0.012 |
| 12 | Fibonacci | 3218 | 0.009 |
| 13 | Levels / breakouts | 12285 | 0.008 |
| 14 | SMC / ICT | 9073 | 0.002 |
| 15 | Harmonic: Crab (vol swings) | 5 | 0.0 |
| 16 | Wyckoff | 188 | -0.004 |
| 17 | Harmonic: Butterfly (vol swings) | 21 | -0.005 |
| 18 | Liquidity | 8391 | -0.014 |
| 19 | Intermarket (SMT) | 1692 | -0.02 |
| 20 | Momentum / divergence | 2564 | -0.021 |
| 21 | Price action | 1021 | -0.042 |
| 22 | Harmonic: Three Drives | 14 | -0.107 |
| 23 | Harmonic: Gartley | 7 | -0.135 |
| 24 | Harmonic: Deepcrab (vol swings) | 13 | -0.191 |
| 25 | Harmonic: Threedrives (vol swings) | 19 | -0.211 |
| 26 | Harmonic: Bat | 13 | -0.23 |
| 27 | Harmonic: Deep Crab | 7 | -0.286 |
| 28 | Harmonic: Shark | 18 | -0.306 |
| 29 | Harmonic: Shark (vol swings) | 29 | -0.483 |
| 30 | Harmonic: Altbat (vol swings) | 2 | -1.0 |
| 31 | Harmonic: Alternate Bat | 1 | -1.0 |

## Best timeframe per detector (n >= 30)

| key | tf | n | win % | avg R | net avg R |
|---|---|---|---|---|---|
| abc | 4h | 31 | 48.4 | 0.283 | 0.183 |
| breaker | 4h | 105 | 40.0 | 0.114 | 0.014 |
| breakout | 1d | 54 | 48.1 | 0.312 | 0.212 |
| cisd | 4h | 210 | 39.5 | 0.069 | -0.031 |
| crt | 15m | 379 | 39.3 | 0.028 | -0.072 |
| dbl | 1m | 119 | 48.7 | 0.228 | 0.128 |
| donch | 1m | 523 | 46.1 | 0.158 | 0.058 |
| ema_stack | 1m | 996 | 45.7 | 0.157 | 0.057 |
| ew3 | 1m | 217 | 43.3 | 0.123 | 0.023 |
| ew5 | 1m | 46 | 52.2 | 0.304 | 0.204 |
| ew_r2_d1 | 1h | 176 | 47.2 | 0.241 | 0.141 |
| ew_r2_d2 | 1h | 69 | 49.3 | 0.275 | 0.175 |
| ew_r2_v | 1m | 145 | 44.1 | 0.117 | 0.017 |
| ew_r3_d1 | 15m | 59 | 45.8 | 0.251 | 0.151 |
| ew_r3_d2 | 1d | 30 | 40.0 | 0.25 | 0.15 |
| ew_r3_v | 1d | 32 | 37.5 | 0.209 | 0.109 |
| fib | 1m | 467 | 40.3 | 0.03 | -0.07 |
| fvg | 1d | 125 | 39.2 | 0.134 | 0.034 |
| judas | 1m | 770 | 42.7 | 0.079 | -0.021 |
| level | 1m | 1197 | 41.0 | 0.037 | -0.063 |
| liqline | 1d | 159 | 39.6 | 0.218 | 0.118 |
| m2022 | 1d | 82 | 48.8 | 0.376 | 0.276 |
| ma_cross | 1d | 136 | 47.1 | 0.303 | 0.203 |
| macd_div | 1d | 75 | 48.0 | 0.318 | 0.218 |
| msb_ob | 1m | 358 | 43.0 | 0.087 | -0.013 |
| ob | 15m | 379 | 41.4 | 0.084 | -0.016 |
| ohl_break | 1d | 47 | 48.9 | 0.298 | 0.198 |
| ohl_open | 1h | 851 | 40.2 | 0.054 | -0.046 |
| orb | 15m | 166 | 33.1 | -0.162 | -0.262 |
| ote | 4h | 180 | 47.8 | 0.254 | 0.154 |
| pa_engulf | 15m | 67 | 37.3 | -0.055 | -0.155 |
| pa_inside | 15m | 110 | 43.6 | 0.103 | 0.003 |
| pa_pin | 4h | 63 | 42.9 | 0.125 | 0.025 |
| po3 | 1h | 61 | 36.1 | 0.008 | -0.092 |
| rsi_div | 15m | 340 | 40.9 | 0.064 | -0.036 |
| sess_amd | 1h | 246 | 43.5 | 0.153 | 0.053 |
| sma1040 | 1d | 52 | 61.5 | 0.664 | 0.564 |
| smt | 15m | 415 | 41.2 | 0.053 | -0.047 |
| sweep | 4h | 836 | 35.9 | -0.023 | -0.123 |
| tlbreak | 1d | 154 | 37.7 | 0.117 | 0.017 |
| turtle55 | 1d | 89 | 44.9 | 0.267 | 0.167 |
| unicorn | 4h | 121 | 41.3 | 0.123 | 0.023 |
| vwap | 1m | 1403 | 46.9 | 0.188 | 0.088 |
| wavec | 1h | 51 | 54.9 | 0.391 | 0.291 |
| wyck | 4h | 48 | 56.2 | 0.426 | 0.326 |
| zombie | 1d | 55 | 43.6 | 0.233 | 0.133 |

## Long vs short

| key | long n | long avg R | short n | short avg R |
|---|---|---|---|---|
| *ALL* | 0 | None | 0 | None |
| abc | 84 | 0.008 | 63 | 0.112 |
| breaker | 182 | -0.295 | 192 | 0.128 |
| breakout | 489 | -0.054 | 589 | 0.196 |
| cisd | 549 | -0.087 | 479 | -0.027 |
| crt | 547 | -0.073 | 467 | 0.002 |
| dbl | 306 | 0.117 | 369 | 0.081 |
| donch | 1197 | -0.01 | 1607 | 0.16 |
| ema_stack | 2265 | -0.05 | 2725 | 0.097 |
| ew3 | 486 | -0.075 | 528 | 0.138 |
| ew5 | 96 | -0.203 | 120 | 0.109 |
| ew_r2_d1 | 232 | -0.168 | 358 | 0.183 |
| ew_r2_d2 | 147 | -0.186 | 187 | 0.209 |
| ew_r2_v | 408 | -0.152 | 486 | 0.089 |
| ew_r3_d1 | 123 | -0.136 | 158 | 0.075 |
| ew_r3_d2 | 47 | -0.119 | 83 | 0.045 |
| ew_r3_v | 173 | -0.184 | 207 | 0.005 |
| fib | 1157 | -0.057 | 1223 | 0.07 |
| fvg | 1628 | -0.051 | 1470 | 0.115 |
| harm_altbat | 0 | None | 1 | -1.0 |
| harm_bat | 7 | -0.643 | 2 | 0.25 |
| harm_bat_tight | 3 | -0.167 | 1 | 1.5 |
| harm_butterfly | 11 | -0.042 | 7 | 0.786 |
| harm_butterfly_tight | 1 | 1.5 | 1 | 1.5 |
| harm_crab | 3 | 0.667 | 1 | -1.0 |
| harm_crab_tight | 1 | 1.5 | 0 | None |
| harm_cypher | 3 | -0.167 | 9 | 0.667 |
| harm_cypher_tight | 0 | None | 3 | 1.5 |
| harm_deepcrab | 5 | 0.0 | 2 | -1.0 |
| harm_gartley | 4 | 0.25 | 3 | -0.649 |
| harm_shark | 6 | -0.583 | 6 | -0.167 |
| harm_shark_tight | 3 | -1.0 | 3 | 0.667 |
| harm_threedrives | 6 | 0.25 | 2 | -1.0 |
| harm_threedrives_tight | 5 | 0.0 | 1 | -1.0 |
| harm_vol_altbat | 0 | None | 2 | -1.0 |
| harm_vol_bat | 4 | -0.375 | 3 | 0.667 |
| harm_vol_bat_tight | 2 | 0.25 | 1 | 1.5 |
| harm_vol_butterfly | 8 | 0.05 | 9 | 0.111 |
| harm_vol_butterfly_tight | 1 | 1.5 | 3 | -1.0 |
| harm_vol_crab | 3 | -0.167 | 1 | 1.5 |
| harm_vol_crab_tight | 1 | -1.0 | 0 | None |
| harm_vol_cypher | 7 | -0.286 | 12 | 0.458 |
| harm_vol_cypher_tight | 2 | 0.25 | 3 | 0.667 |
| harm_vol_deepcrab | 8 | -0.429 | 5 | 0.189 |
| harm_vol_gartley | 3 | -0.167 | 5 | 0.71 |
| harm_vol_shark | 10 | -0.5 | 7 | -0.643 |
| harm_vol_shark_tight | 7 | -0.286 | 5 | -0.5 |
| harm_vol_threedrives | 5 | 0.0 | 6 | -0.167 |
| harm_vol_threedrives_tight | 4 | -0.375 | 4 | -0.375 |
| judas | 1354 | -0.019 | 1342 | 0.112 |
| kzs | 25 | -0.3 | 22 | -0.205 |
| level | 3166 | -0.083 | 1714 | 0.094 |
| liqline | 1279 | 0.003 | 1496 | 0.093 |
| m2022 | 343 | -0.077 | 380 | 0.198 |
| ma_cross | 1438 | 0.033 | 1355 | 0.118 |
| macd_div | 758 | -0.009 | 620 | -0.018 |
| msb_ob | 999 | -0.158 | 926 | 0.133 |
| ob | 697 | -0.244 | 791 | 0.225 |
| ohl_break | 407 | -0.021 | 437 | 0.11 |
| ohl_open | 1547 | -0.095 | 1656 | 0.106 |
| orb | 85 | -0.176 | 96 | -0.071 |
| ote | 397 | -0.091 | 441 | 0.107 |
| pa_engulf | 148 | -0.2 | 145 | -0.018 |
| pa_inside | 184 | -0.18 | 202 | 0.167 |
| pa_pin | 180 | 0.006 | 119 | -0.051 |
| pa_star | 21 | -0.286 | 22 | -0.007 |
| po3 | 75 | -0.075 | 50 | 0.104 |
| rect | 12 | 0.042 | 20 | 0.125 |
| rsi_div | 620 | -0.103 | 566 | 0.051 |
| sess_amd | 241 | -0.073 | 229 | 0.113 |
| sma1040 | 24 | 0.782 | 28 | 0.562 |
| smt | 875 | -0.102 | 817 | 0.068 |
| sweep | 2126 | -0.11 | 1605 | 0.018 |
| tlbreak | 1143 | -0.083 | 1137 | 0.126 |
| turtle55 | 39 | 0.119 | 50 | 0.382 |
| unicorn | 220 | -0.196 | 217 | 0.201 |
| vwap | 3494 | -0.054 | 3953 | 0.133 |
| wavec | 99 | -0.07 | 80 | 0.473 |
| wyck | 108 | -0.074 | 80 | 0.089 |
| zombie | 455 | -0.064 | 416 | 0.04 |

## Trend filter: signal WITH vs AGAINST the 100-bar trend (time-series momentum)

| key | with n | with win % | with avg R | against n | against win % | against avg R |
|---|---|---|---|---|---|---|
| *ALL* | 38359 | 39.8 | 0.046 | 26650 | 37.1 | -0.022 |
| abc | 39 | 35.9 | 0.085 | 108 | 38.9 | 0.041 |
| breaker | 184 | 39.1 | 0.029 | 190 | 30.0 | -0.182 |
| breakout | 744 | 42.1 | 0.08 | 327 | 42.5 | 0.096 |
| cisd | 347 | 35.2 | -0.045 | 677 | 35.2 | -0.064 |
| crt | 374 | 34.0 | -0.093 | 639 | 36.6 | -0.005 |
| dbl | 429 | 44.3 | 0.128 | 246 | 39.4 | 0.043 |
| donch | 2477 | 41.8 | 0.093 | 321 | 40.5 | 0.05 |
| ema_stack | 4076 | 39.2 | 0.026 | 899 | 40.7 | 0.057 |
| ew3 | 614 | 42.0 | 0.094 | 397 | 37.0 | -0.046 |
| ew5 | 170 | 39.4 | 0.077 | 46 | 21.7 | -0.423 |
| ew_r2_d1 | 344 | 38.4 | 0.042 | 246 | 39.0 | 0.049 |
| ew_r2_d2 | 171 | 39.8 | 0.082 | 163 | 36.2 | -0.014 |
| ew_r2_v | 553 | 38.0 | 0.015 | 340 | 32.9 | -0.077 |
| ew_r3_d1 | 236 | 34.7 | 0.002 | 45 | 31.1 | -0.119 |
| ew_r3_d2 | 111 | 31.5 | -0.071 | 19 | 52.6 | 0.316 |
| ew_r3_v | 332 | 34.0 | -0.055 | 48 | 27.1 | -0.259 |
| fib | 1232 | 39.8 | 0.042 | 1138 | 36.6 | -0.029 |
| fvg | 1769 | 40.5 | 0.069 | 1311 | 37.5 | -0.024 |
| harm_altbat | 0 | None | None | 1 | 0.0 | -1.0 |
| harm_bat | 3 | 0.0 | -1.0 | 6 | 33.3 | -0.167 |
| harm_bat_tight | 2 | 0.0 | -1.0 | 2 | 100.0 | 1.5 |
| harm_butterfly | 5 | 80.0 | 1.0 | 13 | 38.5 | 0.003 |
| harm_butterfly_tight | 0 | None | None | 2 | 100.0 | 1.5 |
| harm_crab | 0 | None | None | 4 | 50.0 | 0.25 |
| harm_crab_tight | 0 | None | None | 1 | 100.0 | 1.5 |
| harm_cypher | 3 | 33.3 | -0.167 | 9 | 66.7 | 0.667 |
| harm_cypher_tight | 1 | 100.0 | 1.5 | 2 | 100.0 | 1.5 |
| harm_deepcrab | 1 | 100.0 | 1.5 | 6 | 16.7 | -0.583 |
| harm_gartley | 4 | 25.0 | -0.375 | 3 | 33.3 | 0.184 |
| harm_shark | 6 | 16.7 | -0.583 | 6 | 33.3 | -0.167 |
| harm_shark_tight | 3 | 33.3 | -0.167 | 3 | 33.3 | -0.167 |
| harm_threedrives | 3 | 33.3 | -0.167 | 5 | 40.0 | 0.0 |
| harm_threedrives_tight | 3 | 33.3 | -0.167 | 3 | 33.3 | -0.167 |
| harm_vol_altbat | 0 | None | None | 2 | 0.0 | -1.0 |
| harm_vol_bat | 2 | 0.0 | -1.0 | 5 | 60.0 | 0.5 |
| harm_vol_bat_tight | 1 | 0.0 | -1.0 | 2 | 100.0 | 1.5 |
| harm_vol_butterfly | 2 | 50.0 | 0.25 | 15 | 40.0 | 0.06 |
| harm_vol_butterfly_tight | 0 | None | None | 4 | 25.0 | -0.375 |
| harm_vol_crab | 0 | None | None | 4 | 50.0 | 0.25 |
| harm_vol_crab_tight | 0 | None | None | 1 | 0.0 | -1.0 |
| harm_vol_cypher | 8 | 37.5 | -0.062 | 11 | 54.5 | 0.364 |
| harm_vol_cypher_tight | 3 | 100.0 | 1.5 | 2 | 0.0 | -1.0 |
| harm_vol_deepcrab | 1 | 100.0 | 1.5 | 12 | 16.7 | -0.332 |
| harm_vol_gartley | 5 | 40.0 | 0.0 | 3 | 66.7 | 1.017 |
| harm_vol_shark | 1 | 0.0 | -1.0 | 16 | 18.8 | -0.531 |
| harm_vol_shark_tight | 1 | 0.0 | -1.0 | 11 | 27.3 | -0.318 |
| harm_vol_threedrives | 3 | 33.3 | -0.167 | 8 | 37.5 | -0.062 |
| harm_vol_threedrives_tight | 3 | 33.3 | -0.167 | 5 | 20.0 | -0.5 |
| judas | 1765 | 41.9 | 0.077 | 919 | 38.6 | -0.007 |
| kzs | 10 | 40.0 | 0.0 | 37 | 27.0 | -0.324 |
| level | 2330 | 38.9 | 0.006 | 2529 | 36.6 | -0.046 |
| liqline | 1565 | 42.0 | 0.09 | 1199 | 38.0 | 0.006 |
| m2022 | 416 | 41.1 | 0.093 | 302 | 39.7 | 0.042 |
| ma_cross | 1638 | 42.4 | 0.105 | 1140 | 39.5 | 0.032 |
| macd_div | 231 | 40.3 | 0.077 | 1143 | 36.5 | -0.032 |
| msb_ob | 986 | 39.0 | 0.03 | 929 | 36.2 | -0.064 |
| ob | 789 | 36.4 | -0.022 | 691 | 39.8 | 0.037 |
| ohl_break | 509 | 41.3 | 0.055 | 331 | 39.3 | 0.031 |
| ohl_open | 1768 | 39.3 | 0.026 | 1427 | 37.5 | -0.01 |
| orb | 106 | 38.7 | -0.033 | 72 | 30.6 | -0.213 |
| ote | 396 | 41.9 | 0.089 | 439 | 36.2 | -0.053 |
| pa_engulf | 135 | 31.1 | -0.2 | 158 | 38.0 | -0.033 |
| pa_inside | 238 | 42.4 | 0.073 | 147 | 34.0 | -0.107 |
| pa_pin | 125 | 39.2 | 0.029 | 173 | 35.3 | -0.044 |
| pa_star | 11 | 36.4 | -0.091 | 32 | 31.2 | -0.161 |
| po3 | 51 | 39.2 | 0.129 | 74 | 35.1 | -0.094 |
| rect | 28 | 46.4 | 0.161 | 4 | 25.0 | -0.375 |
| rsi_div | 280 | 42.1 | 0.112 | 903 | 34.0 | -0.079 |
| sess_amd | 189 | 43.4 | 0.12 | 279 | 36.6 | -0.045 |
| sma1040 | 18 | 55.6 | 0.466 | 34 | 64.7 | 0.768 |
| smt | 869 | 37.5 | -0.017 | 823 | 37.7 | -0.024 |
| sweep | 1596 | 37.0 | -0.01 | 2126 | 34.2 | -0.088 |
| tlbreak | 1064 | 40.8 | 0.053 | 1208 | 37.5 | -0.002 |
| turtle55 | 67 | 41.8 | 0.207 | 22 | 54.5 | 0.45 |
| unicorn | 231 | 43.7 | 0.148 | 206 | 30.6 | -0.164 |
| vwap | 6098 | 39.6 | 0.046 | 1324 | 39.8 | 0.04 |
| wavec | 53 | 54.7 | 0.499 | 126 | 39.7 | 0.036 |
| wyck | 78 | 33.3 | -0.095 | 110 | 38.2 | 0.06 |
| zombie | 453 | 40.2 | 0.043 | 416 | 36.1 | -0.071 |

## Time of day (UTC session, intraday bars) and weekday - every detector pooled

| when | n | win % | avg R |
|---|---|---|---|
| Fri | 8015 | 34.0 | 0.019 |
| Mon | 7737 | 39.2 | -0.003 |
| Sat | 6565 | 36.6 | -0.061 |
| Sun | 7491 | 38.1 | -0.023 |
| Thu | 19782 | 40.3 | 0.055 |
| Tue | 7876 | 40.7 | 0.039 |
| Wed | 7763 | 39.4 | 0.021 |
| Asia 00-07 | 12583 | 38.0 | -0.007 |
| Late 20-24 | 12639 | 37.6 | -0.014 |
| London 07-12 | 13118 | 42.0 | 0.062 |
| New York 12-20 | 23100 | 38.4 | 0.016 |

## Chain grades (docs/PIPELINE.md): every detector signal tagged with 5 context layers - htf trend, location (discount/premium), volume, volatility regime, session

Gate for a grade to count: n >= 100, t > 3 vs random direction, avg R > 0 in BOTH halves (first half = in-sample, second half = out-of-sample).

| group | n | win % | avg R | random avg R | t | 1st half n | 1st half avg R | 2nd half n | 2nd half avg R | passes gate |
|---|---|---|---|---|---|---|---|---|---|---|
| all signals | 65229 | 38.7 | 0.017 | 0.004 | +2.14 | 28061 | 0.026 | 37168 | 0.011 |  |
| grade A+++ | 584 | 40.9 | 0.097 | 0.047 | +0.71 | 230 | 0.036 | 354 | 0.136 |  |
| grade A+ | 9944 | 38.5 | 0.026 | 0.01 | +1.09 | 4475 | 0.053 | 5469 | 0.004 |  |
| grade A | 22079 | 39.4 | 0.044 | -0.016 | +5.77 | 9801 | 0.043 | 12278 | 0.045 | YES |
| grade B | 21605 | 38.5 | 0.008 | 0.022 | -1.32 | 9166 | -0.001 | 12439 | 0.014 |  |
| grade C | 11017 | 37.8 | -0.03 | 0.003 | -2.18 | 4389 | 0.018 | 6628 | -0.062 |  |
| layer htf | 38359 | 39.8 | 0.046 | 0.002 | +5.56 | 16514 | 0.061 | 21845 | 0.034 | YES |
| layer loc | 14870 | 35.6 | -0.049 | -0.023 | -2.08 | 6420 | -0.087 | 8450 | -0.021 |  |
| layer vol | 20926 | 40.0 | 0.041 | 0.025 | +1.57 | 8883 | 0.042 | 12043 | 0.041 |  |
| layer reg | 47643 | 38.2 | 0.019 | 0.003 | +2.34 | 20532 | 0.029 | 27111 | 0.012 |  |
| layer time | 40007 | 39.3 | 0.035 | -0.0 | +4.48 | 18332 | 0.047 | 21675 | 0.024 | YES |
| no htf | 26870 | 37.1 | -0.024 | 0.008 | -3.26 | 11547 | -0.025 | 15323 | -0.023 |  |
| no loc | 50359 | 39.6 | 0.037 | 0.012 | +3.56 | 21641 | 0.059 | 28718 | 0.02 | YES |
| no vol | 44303 | 38.1 | 0.006 | -0.006 | +1.52 | 19178 | 0.019 | 25125 | -0.004 |  |
| no reg | 17586 | 40.1 | 0.011 | 0.008 | +0.27 | 7529 | 0.019 | 10057 | 0.005 |  |
| no time | 25222 | 37.8 | -0.011 | 0.011 | -2.17 | 9729 | -0.014 | 15493 | -0.009 |  |
| no loc / sma1040 | 47 | 63.8 | 0.722 | 0.031 | +3.29 | 15 | 1.0 | 32 | 0.592 |  |
| grade A / wavec | 45 | 51.1 | 0.446 | -0.132 | +2.45 | 16 | 0.562 | 29 | 0.382 |  |
| no loc / turtle55 | 89 | 44.9 | 0.267 | 0.216 | +0.33 | 32 | 0.192 | 57 | 0.309 |  |
| grade A / turtle55 | 39 | 46.2 | 0.219 | 0.545 | -1.38 | 15 | 0.385 | 24 | 0.115 |  |
| loc / wavec | 59 | 45.8 | 0.218 | -0.195 | +2.13 | 22 | 0.364 | 37 | 0.131 |  |
| grade C / dbl | 112 | 47.3 | 0.218 | -0.115 | +2.31 | 47 | 0.432 | 65 | 0.064 |  |
| grade A+ / dbl | 127 | 48.0 | 0.215 | 0.114 | +0.83 | 66 | 0.223 | 61 | 0.206 |  |
| grade C / pa_engulf | 58 | 48.3 | 0.207 | -0.009 | +1.04 | 25 | 0.0 | 33 | 0.364 |  |
| grade A+ / tlbreak | 296 | 46.3 | 0.193 | 0.036 | +1.70 | 135 | 0.172 | 161 | 0.21 |  |
| grade A+ / ew_r2_d2 | 64 | 42.2 | 0.19 | 0.103 | +0.41 | 27 | -0.106 | 37 | 0.405 |  |
| grade A+ / wyck | 33 | 42.4 | 0.185 | 0.033 | +0.62 | 17 | 0.103 | 16 | 0.272 |  |
| grade A+ / ew3 | 142 | 46.5 | 0.183 | 0.059 | +0.92 | 65 | 0.102 | 77 | 0.251 |  |
| grade A / ew5 | 84 | 44.0 | 0.18 | -0.074 | +1.55 | 38 | 0.202 | 46 | 0.162 |  |
| grade C / ohl_break | 70 | 47.1 | 0.179 | 0.036 | +0.70 | 34 | 0.324 | 36 | 0.042 |  |
| grade C / wavec | 43 | 46.5 | 0.163 | -0.012 | +0.77 | 16 | 0.25 | 27 | 0.111 |  |

## Conflicts (pointing opposite ways on the same bar)

| a | b | together | opposite | % |
|---|---|---|---|---|
| sweep | vwap | 6663 | 4129 | 62.0 |
| level | vwap | 7949 | 4083 | 51.4 |
| ema_stack | sweep | 3462 | 2616 | 75.6 |
| ema_stack | level | 3858 | 2190 | 56.8 |
| fvg | vwap | 4443 | 1728 | 38.9 |
| macd_div | vwap | 2085 | 1725 | 82.7 |
| ohl_open | vwap | 4183 | 1703 | 40.7 |
| level | sweep | 3631 | 1493 | 41.1 |
| fib | vwap | 3053 | 1488 | 48.7 |
| msb_ob | vwap | 2775 | 1473 | 53.1 |
| rsi_div | vwap | 1816 | 1451 | 79.9 |
| judas | level | 2702 | 1416 | 52.4 |
| liqline | vwap | 3677 | 1382 | 37.6 |
| tlbreak | vwap | 2664 | 1321 | 49.6 |
| ma_cross | sweep | 2007 | 1320 | 65.8 |
| level | ma_cross | 2419 | 1285 | 53.1 |
| ma_cross | vwap | 4121 | 1279 | 31.0 |
| fvg | level | 3001 | 1274 | 42.5 |
| ob | vwap | 2349 | 1254 | 53.4 |
| judas | vwap | 4416 | 1245 | 28.2 |
| judas | sweep | 1998 | 1208 | 60.5 |
| level | ohl_open | 2260 | 1204 | 53.3 |
| smt | vwap | 2693 | 1181 | 43.9 |
| donch | sweep | 1612 | 1022 | 63.4 |
| ohl_open | sweep | 1940 | 1014 | 52.3 |

## Confluence: more agreeing families = better?

| agreeing families | n | win % | avg R |
|---|---|---|---|
| 1 families | 32 | 43.8 | 0.213 |
| 2 families | 443 | 38.8 | 0.052 |
| 2 families (with opposition) | 1374 | 39.0 | 0.041 |
| 3 families | 1150 | 40.2 | 0.066 |
| 3 families (with opposition) | 4668 | 38.7 | 0.017 |
| 4+ families | 947 | 38.2 | -0.006 |
| 4+ families (with opposition) | 4346 | 40.5 | 0.056 |

## Gann time cycles: another swing pivot within +-2 bars of pivot + 30/45/60/90/120/144/180 bars vs ordinary offsets

| tf | Gann hit % | Gann tries | ordinary hit % | ordinary tries | difference (sigma) |
|---|---|---|---|---|---|
| 1m | 80.3 | 23733 | 80.0 | 325876 | +1.4 |
| 1m shapes 120/180/240/360 deg | 77.0 | 9666 | 77.3 | 9774 | -0.8 |
| 15m | 66.2 | 20766 | 65.5 | 288309 | +2.0 |
| 15m shapes 120/180/240/360 deg | 64.2 | 10533 | 64.5 | 10538 | -0.7 |
| 1h | 57.5 | 15933 | 57.5 | 220476 | +0.0 |
| 1h shapes 120/180/240/360 deg | 56.2 | 8746 | 56.8 | 8731 | -1.1 |
| 4h | 56.2 | 12079 | 57.4 | 166735 | -2.7 |
| 4h shapes 120/180/240/360 deg | 56.8 | 6817 | 56.7 | 6825 | +0.2 |
| 1d | 55.2 | 3291 | 55.5 | 44305 | -0.3 |
| 1d shapes 120/180/240/360 deg | 57.1 | 2082 | 56.4 | 2091 | +0.6 |

Rough sigma (overlapping tries). Above +3 on several timeframes would be evidence for Gann timing; around 0 = ordinary offsets. Random-walk self-tests: fixed counts -1.2; shapes (control = same points with the cycle length of another swing) +0.4 to +2.5 over 4 seeds, so only > +3 on several timeframes counts.

## Gann zone trades OUT OF SAMPLE (walk-forward: grid refitted on everything before each 10 % slice of the last half, traded only in that slice; Workspace rule incl. time stop)

| tf | trades | win % | avg R | random-direction avg R | difference (t) |
|---|---|---|---|---|---|
| 15m | 92 | 22.8 | -0.015 | -0.035 | +0.09 |
| 1d | 54 | 37.0 | -0.034 | +0.337 | -1.62 |
| 1h | 101 | 24.8 | -0.095 | -0.019 | -0.50 |
| 4h | 100 | 34.0 | +0.134 | +0.205 | -0.30 |

Random-walk self-test (walk-forward, 6 x 5000 bars): +0.07R vs random -0.02R, t +0.65 (198 trades) - so only t > +3 with n >= 100 on several timeframes counts as evidence. No costs.

## Gann astro: lunar phase (daily bars, all symbols pooled; Dichev & Janes 2001 found new-moon days about twice the full-moon days)

| window | days | mean daily return % |
|---|---|---|
| 15 days around new moon | 2380 | -0.106 |
| 15 days around full moon | 2448 | 0.026 |

Difference t = -1.66 (|t| > 2 would be a hint, > 3 evidence; overlapping symbols are correlated, so this is generous).

## Exit variants on the SAME entries (RR and break-even stop)

Which target / exit gives the best expectancy. Break-even break = win rate needed = 1/(1+RR). t = mean R vs 0 (paired across the same entries, roughly). Only the totals below are for the whole pool; per-detector rows are in the JSON.

Costs: 0.1R per trade assumed (net column = avg R - costs). Costs are a planning estimate, not measured.

| exit | n | win % | avg R | net avg R (after costs) | total R | t |
|---|---|---|---|---|---|---|
| rr1.0 | 65229 | 49.7 | -0.005 | -0.105 | -322.8 | -1.27 |
| rr1.5 | 65229 | 41.3 | 0.017 | -0.083 | 1121.7 | +3.64 |
| rr2.0 | 65229 | 36.0 | 0.034 | -0.066 | 2247.3 | +6.36 |
| rr3.0 | 65229 | 30.7 | 0.068 | -0.032 | 4461.5 | +10.50 |
| rr1.5_be | 65229 | 35.2 | 0.016 | -0.084 | 1022.1 | +3.57 |
| rr2.0_be | 65229 | 28.1 | 0.032 | -0.068 | 2082.1 | +6.59 |
| rr1.5_h16 | 65229 | 42.9 | 0.016 | -0.084 | 1021.1 | +3.54 |
| rr2.0_h16 | 65229 | 39.6 | 0.024 | -0.076 | 1592.0 | +4.96 |
| pt_1.5_3 | 65229 | 49.7 | 0.045 | -0.055 | 2931.6 | +9.84 |
| pt_1.0_3 | 65229 | 49.7 | 0.033 | -0.067 | 2129.2 | +7.65 |
| pt_1.5_5 | 65229 | 49.7 | 0.058 | -0.042 | 3767.5 | +12.28 |
| trail_only | 65229 | 49.7 | 0.096 | -0.004 | 6248.9 | +17.72 |

## Exit variant x timeframe x trend (is the htf sign flip caused by the exit? docs/PREREG_2026-11-01.md)

Same entries, every detector pooled. If 'with' stays below 'against' on 1h / 1m under every exit, the exit is not the cause.

| tf | exit | with n | with avg R | with t | against n | against avg R | against t |
|---|---|---|---|---|---|---|---|
| 15m | rr1.0 | 10673 | -0.024 | -2.45 | 7282 | -0.007 | -0.64 |
| 15m | rr1.5 | 10673 | 0.007 | +0.57 | 7282 | 0.01 | +0.73 |
| 15m | rr2.0 | 10673 | 0.024 | +1.75 | 7282 | 0.034 | +2.07 |
| 15m | rr3.0 | 10673 | 0.061 | +3.70 | 7282 | 0.05 | +2.54 |
| 15m | rr1.5_be | 10673 | -0.005 | -0.42 | 7282 | 0.011 | +0.82 |
| 15m | rr2.0_be | 10673 | 0.001 | +0.11 | 7282 | 0.037 | +2.56 |
| 15m | rr1.5_h16 | 10673 | -0.005 | -0.48 | 7282 | 0.005 | +0.38 |
| 15m | rr2.0_h16 | 10673 | -0.002 | -0.19 | 7282 | 0.021 | +1.41 |
| 15m | pt_1.5_3 | 10673 | 0.012 | +1.05 | 7282 | 0.051 | +3.69 |
| 15m | pt_1.0_3 | 10673 | 0.002 | +0.18 | 7282 | 0.036 | +2.77 |
| 15m | pt_1.5_5 | 10673 | 0.026 | +2.26 | 7282 | 0.066 | +4.60 |
| 15m | trail_only | 10673 | 0.055 | +4.22 | 7282 | 0.108 | +6.57 |
| 1d | rr1.0 | 2236 | -0.036 | -1.74 | 1553 | 0.125 | +5.12 |
| 1d | rr1.5 | 2236 | -0.033 | -1.37 | 1553 | 0.18 | +6.03 |
| 1d | rr2.0 | 2236 | -0.037 | -1.41 | 1553 | 0.236 | +6.98 |
| 1d | rr3.0 | 2236 | 0.005 | +0.17 | 1553 | 0.335 | +8.34 |
| 1d | rr1.5_be | 2236 | -0.057 | -2.55 | 1553 | 0.145 | +5.21 |
| 1d | rr2.0_be | 2236 | -0.051 | -2.10 | 1553 | 0.205 | +6.56 |
| 1d | rr1.5_h16 | 2236 | -0.018 | -0.78 | 1553 | 0.174 | +5.98 |
| 1d | rr2.0_h16 | 2236 | -0.004 | -0.15 | 1553 | 0.223 | +6.84 |
| 1d | pt_1.5_3 | 2236 | -0.038 | -1.64 | 1553 | 0.192 | +6.50 |
| 1d | pt_1.0_3 | 2236 | -0.03 | -1.37 | 1553 | 0.178 | +6.51 |
| 1d | pt_1.5_5 | 2236 | -0.039 | -1.70 | 1553 | 0.204 | +6.73 |
| 1d | trail_only | 2236 | -0.026 | -1.05 | 1553 | 0.256 | +7.29 |
| 1h | rr1.0 | 10037 | -0.003 | -0.30 | 7353 | -0.003 | -0.23 |
| 1h | rr1.5 | 10037 | -0.005 | -0.42 | 7353 | 0.013 | +0.91 |
| 1h | rr2.0 | 10037 | 0.007 | +0.51 | 7353 | 0.033 | +2.07 |
| 1h | rr3.0 | 10037 | 0.03 | +1.82 | 7353 | 0.039 | +2.02 |
| 1h | rr1.5_be | 10037 | -0.007 | -0.65 | 7353 | 0.01 | +0.75 |
| 1h | rr2.0_be | 10037 | 0.002 | +0.19 | 7353 | 0.035 | +2.46 |
| 1h | rr1.5_h16 | 10037 | 0.003 | +0.31 | 7353 | 0.019 | +1.43 |
| 1h | rr2.0_h16 | 10037 | 0.006 | +0.49 | 7353 | 0.037 | +2.53 |
| 1h | pt_1.5_3 | 10037 | 0.015 | +1.34 | 7353 | 0.034 | +2.52 |
| 1h | pt_1.0_3 | 10037 | 0.016 | +1.46 | 7353 | 0.026 | +2.07 |
| 1h | pt_1.5_5 | 10037 | 0.024 | +2.05 | 7353 | 0.038 | +2.79 |
| 1h | trail_only | 10037 | 0.051 | +3.89 | 7353 | 0.063 | +4.11 |
| 1m | rr1.0 | 7487 | 0.061 | +5.34 | 4862 | -0.106 | -7.44 |
| 1m | rr1.5 | 7487 | 0.178 | +12.38 | 4862 | -0.116 | -6.79 |
| 1m | rr2.0 | 7487 | 0.258 | +15.22 | 4862 | -0.111 | -5.68 |
| 1m | rr3.0 | 7487 | 0.35 | +16.42 | 4862 | -0.045 | -1.89 |
| 1m | rr1.5_be | 7487 | 0.169 | +12.39 | 4862 | -0.092 | -5.77 |
| 1m | rr2.0_be | 7487 | 0.235 | +15.12 | 4862 | -0.083 | -4.79 |
| 1m | rr1.5_h16 | 7487 | 0.132 | +9.63 | 4862 | -0.081 | -4.95 |
| 1m | rr2.0_h16 | 7487 | 0.175 | +11.22 | 4862 | -0.08 | -4.43 |
| 1m | pt_1.5_3 | 7487 | 0.232 | +15.75 | 4862 | -0.045 | -2.68 |
| 1m | pt_1.0_3 | 7487 | 0.18 | +13.27 | 4862 | -0.058 | -3.68 |
| 1m | pt_1.5_5 | 7487 | 0.266 | +17.06 | 4862 | -0.023 | -1.30 |
| 1m | trail_only | 7487 | 0.366 | +19.34 | 4862 | 0.034 | +1.62 |
| 4h | rr1.0 | 7926 | 0.03 | +2.72 | 5600 | -0.042 | -3.17 |
| 4h | rr1.5 | 7926 | 0.061 | +4.45 | 5600 | -0.085 | -5.38 |
| 4h | rr2.0 | 7926 | 0.066 | +4.25 | 5600 | -0.129 | -7.48 |
| 4h | rr3.0 | 7926 | 0.114 | +6.33 | 5600 | -0.164 | -8.48 |
| 4h | rr1.5_be | 7926 | 0.05 | +3.99 | 5600 | -0.049 | -3.32 |
| 4h | rr2.0_be | 7926 | 0.052 | +3.78 | 5600 | -0.074 | -4.77 |
| 4h | rr1.5_h16 | 7926 | 0.056 | +4.40 | 5600 | -0.063 | -4.28 |
| 4h | rr2.0_h16 | 7926 | 0.048 | +3.42 | 5600 | -0.084 | -5.24 |
| 4h | pt_1.5_3 | 7926 | 0.078 | +5.96 | 5600 | -0.052 | -3.53 |
| 4h | pt_1.0_3 | 7926 | 0.065 | +5.33 | 5600 | -0.048 | -3.44 |
| 4h | pt_1.5_5 | 7926 | 0.083 | +6.23 | 5600 | -0.045 | -3.03 |
| 4h | trail_only | 7926 | 0.109 | +7.29 | 5600 | -0.04 | -2.45 |
