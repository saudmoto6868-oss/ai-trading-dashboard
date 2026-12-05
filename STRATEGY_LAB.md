# Strategy lab - real candles (2026-12-05)

Symbols: HL:xyz:GOLD, HL:xyz:SILVER, HL:xyz:CL, HL:xyz:BRENTOIL, HL:xyz:EUR, HL:xyz:JPY, HL:xyz:GBP, HL:xyz:SP500, HL:xyz:XYZ100, BTC-USDT, ETH-USDT, SOL-USDT · timeframes: 1m, 15m, 1h, 4h, 1d · stop 1.5 ATR, target 1.5R, break-even win rate 40% · avg R has no costs; the net column takes 0.1R per trade off (planning estimate) · n < 30 = not evidence.

## Every detector on its own (all timeframes)

| rank | key | school | n | win % | avg R | net avg R | random win % | random avg R | edge |
|---|---|---|---|---|---|---|---|---|---|
| 1 | sma1040 | Trend (hedge fund) | 60 | 56.7 | 0.508 | 0.408 | 43.3 | 0.167 |  |
| 2 | turtle55 | Trend (hedge fund) | 74 | 52.7 | 0.505 | 0.405 | 47.3 | 0.314 |  |
| 3 | cp_bump_top | Chart patterns | 161 | 49.7 | 0.274 | 0.174 | 41.6 | 0.077 |  |
| 4 | wavec | Elliott wave | 181 | 47.5 | 0.261 | 0.161 | 38.1 | 0.005 |  |
| 5 | cp_diamond_bottom | Chart patterns | 42 | 50.0 | 0.25 | 0.15 | 38.1 | -0.048 |  |
| 6 | ews_leading_diagonal | Elliott shapes | 63 | 44.4 | 0.21 | 0.11 | 36.5 | -0.033 |  |
| 7 | cp_tri_desc | Chart patterns | 136 | 47.1 | 0.193 | 0.093 | 47.1 | 0.181 |  |
| 8 | cp_tl_resist | Chart patterns | 1021 | 44.8 | 0.18 | 0.08 | 41.0 | 0.089 |  |
| 9 | cp_hs | Chart patterns | 303 | 43.9 | 0.149 | 0.049 | 37.0 | -0.039 |  |
| 10 | ews_triple_combo | Elliott shapes | 77 | 41.6 | 0.13 | 0.03 | 35.1 | -0.039 |  |
| 11 | cp_channel_dn | Chart patterns | 369 | 43.4 | 0.118 | 0.018 | 38.2 | -0.012 |  |
| 12 | harm_vol_abcd | Harmonic: Abcd (vol swings) | 99 | 40.4 | 0.111 | 0.011 | 39.4 | 0.076 |  |
| 13 | ews_double_three | Elliott shapes | 85 | 42.4 | 0.105 | 0.005 | 35.3 | -0.064 |  |
| 14 | cp_flag_bear | Chart patterns | 432 | 41.7 | 0.1 | 0.0 | 40.0 | 0.049 |  |
| 15 | po3 | Time (sessions) | 104 | 42.3 | 0.095 | -0.005 | 46.2 | 0.204 |  |
| 16 | cp_multi_top | Chart patterns | 418 | 41.6 | 0.088 | -0.012 | 36.8 | -0.033 |  |
| 17 | cp_bump_bottom | Chart patterns | 200 | 42.0 | 0.075 | -0.025 | 34.5 | -0.049 |  |
| 18 | ew_r2_d1 | Elliott wave | 574 | 39.7 | 0.074 | -0.026 | 35.5 | -0.039 |  |
| 19 | rect | Chart patterns (range) | 36 | 41.7 | 0.074 | -0.026 | 33.3 | -0.134 |  |
| 20 | ew_r3_d1 | Elliott wave | 275 | 39.6 | 0.073 | -0.027 | 38.5 | 0.08 |  |
| 21 | pa_inside | Price action | 338 | 40.8 | 0.072 | -0.028 | 41.4 | 0.082 |  |
| 22 | cp_cup_handle | Chart patterns | 75 | 40.0 | 0.071 | -0.029 | 48.0 | 0.223 |  |
| 23 | ew_r3_v | Elliott wave | 383 | 40.2 | 0.065 | -0.035 | 40.2 | 0.086 |  |
| 24 | cp_wedge_up | Chart patterns | 378 | 39.2 | 0.064 | -0.036 | 38.6 | 0.041 |  |
| 25 | cp_diamond_top | Chart patterns | 40 | 42.5 | 0.062 | -0.038 | 27.5 | -0.312 |  |
| 26 | m2022 | SMC / ICT | 699 | 40.1 | 0.06 | -0.04 | 39.2 | 0.033 |  |
| 27 | cp_dbl_top | Chart patterns | 82 | 40.2 | 0.058 | -0.042 | 26.8 | -0.269 |  |
| 28 | cp_pennant_bull | Chart patterns | 257 | 40.5 | 0.057 | -0.043 | 29.2 | -0.224 |  |
| 29 | abc | Elliott wave | 137 | 39.4 | 0.056 | -0.044 | 29.2 | -0.167 |  |
| 30 | liqline | Liquidity | 2725 | 40.4 | 0.05 | -0.05 | 38.5 | 0.01 |  |
| 31 | rsi_div | Momentum / divergence | 1194 | 39.4 | 0.049 | -0.051 | 37.4 | 0.006 |  |
| 32 | ews_double_combo | Elliott shapes | 230 | 40.0 | 0.048 | -0.052 | 41.3 | 0.077 |  |
| 33 | ews_contracting | Elliott shapes | 51 | 41.2 | 0.048 | -0.052 | 29.4 | -0.245 |  |
| 34 | cp_multi_bottom | Chart patterns | 373 | 39.9 | 0.043 | -0.057 | 37.3 | -0.026 |  |
| 35 | ew3 | Elliott wave | 969 | 41.0 | 0.042 | -0.058 | 43.0 | 0.102 |  |
| 36 | ews_running_flat | Elliott shapes | 588 | 39.1 | 0.039 | -0.061 | 37.8 | 0.01 |  |
| 37 | macd_div | Momentum / divergence | 1388 | 39.0 | 0.035 | -0.065 | 37.5 | 0.0 |  |
| 38 | ote | Fibonacci | 783 | 39.5 | 0.032 | -0.068 | 37.8 | -0.015 |  |
| 39 | tlbreak | Levels / breakouts | 2241 | 39.5 | 0.03 | -0.07 | 37.3 | -0.021 |  |
| 40 | ews_zigzag | Elliott shapes | 844 | 38.4 | 0.03 | -0.07 | 37.0 | -0.019 |  |
| 41 | ews_impulse | Elliott shapes | 181 | 39.2 | 0.03 | -0.07 | 38.1 | 0.001 |  |
| 42 | dbl | Chart patterns (range) | 695 | 40.0 | 0.027 | -0.073 | 37.8 | -0.02 |  |
| 43 | breakout | Levels / breakouts | 1095 | 39.5 | 0.025 | -0.075 | 39.9 | 0.035 |  |
| 44 | fvg | SMC / ICT | 3066 | 38.9 | 0.023 | -0.077 | 39.4 | 0.036 |  |
| 45 | donch | Trend (hedge fund) | 2682 | 38.9 | 0.022 | -0.078 | 38.0 | -0.01 |  |
| 46 | harm_abcd | Harmonic: AB=CD | 117 | 38.5 | 0.021 | -0.079 | 40.2 | 0.024 |  |
| 47 | ma_cross | Trend (MA) | 2790 | 38.7 | 0.019 | -0.081 | 39.5 | 0.036 |  |
| 48 | fib | Fibonacci | 2328 | 38.7 | 0.019 | -0.081 | 39.1 | 0.022 |  |
| 49 | ohl_open | Levels / breakouts | 3040 | 39.0 | 0.018 | -0.082 | 39.4 | 0.028 |  |
| 50 | cisd | SMC / ICT | 1013 | 39.2 | 0.018 | -0.082 | 38.2 | 0.001 |  |
| 51 | judas | Time (sessions) | 2833 | 39.6 | 0.016 | -0.084 | 39.8 | 0.024 |  |
| 52 | sess_amd | Time (sessions) | 569 | 39.7 | 0.015 | -0.085 | 40.6 | 0.045 |  |
| 53 | cp_round_bottom | Chart patterns | 84 | 40.5 | 0.012 | -0.088 | 40.5 | 0.037 |  |
| 54 | vwap | Trend (MA) | 7400 | 38.6 | 0.009 | -0.091 | 37.8 | -0.01 |  |
| 55 | ew_r2_d2 | Elliott wave | 338 | 37.0 | 0.008 | -0.092 | 34.6 | -0.06 |  |
| 56 | ew_r2_v | Elliott wave | 854 | 37.1 | 0.001 | -0.099 | 37.7 | 0.003 |  |
| 57 | ew_r3_d2 | Elliott wave | 148 | 35.1 | -0.005 | -0.105 | 35.8 | 0.071 |  |
| 58 | ema_stack | Trend (MA) | 4878 | 38.0 | -0.008 | -0.108 | 38.3 | 0.006 |  |
| 59 | ob | SMC / ICT | 1556 | 37.4 | -0.008 | -0.108 | 38.6 | 0.021 |  |
| 60 | breaker | SMC / ICT | 361 | 37.7 | -0.013 | -0.113 | 30.7 | -0.207 |  |
| 61 | zombie | Liquidity | 901 | 37.7 | -0.02 | -0.12 | 37.3 | -0.018 |  |
| 62 | smt | Intermarket (SMT) | 1668 | 37.4 | -0.022 | -0.122 | 37.4 | -0.023 |  |
| 63 | level | Levels / breakouts | 4896 | 37.3 | -0.026 | -0.126 | 39.6 | 0.03 |  |
| 64 | cp_island_top | Chart patterns | 269 | 38.7 | -0.027 | -0.127 | 42.8 | 0.085 |  |
| 65 | sweep | Liquidity | 3697 | 36.6 | -0.03 | -0.13 | 38.0 | -0.005 |  |
| 66 | wyck | Wyckoff | 181 | 36.5 | -0.031 | -0.131 | 35.4 | -0.081 |  |
| 67 | cp_flag_bull | Chart patterns | 493 | 36.5 | -0.032 | -0.132 | 38.7 | 0.008 |  |
| 68 | msb_ob | SMC / ICT | 1915 | 36.6 | -0.033 | -0.133 | 37.0 | -0.019 |  |
| 69 | cp_pennant_bear | Chart patterns | 268 | 35.8 | -0.033 | -0.133 | 34.7 | -0.064 |  |
| 70 | sc_candles | School call: Candles | 1615 | 36.7 | -0.036 | -0.136 | 39.5 | 0.026 |  |
| 71 | pa_pin | Price action | 333 | 36.0 | -0.043 | -0.143 | 39.3 | 0.021 |  |
| 72 | sc_elliott | School call: Elliott | 768 | 36.6 | -0.045 | -0.145 | 39.2 | 0.015 |  |
| 73 | ohl_break | Levels / breakouts | 916 | 36.8 | -0.046 | -0.146 | 39.2 | 0.025 |  |
| 74 | cp_tri_asc | Chart patterns | 151 | 36.4 | -0.048 | -0.148 | 38.4 | 0.019 |  |
| 75 | ew5 | Elliott wave | 238 | 36.1 | -0.054 | -0.154 | 36.1 | -0.024 |  |
| 76 | cp_ihs | Chart patterns | 342 | 36.5 | -0.06 | -0.16 | 35.4 | -0.068 |  |
| 77 | cp_tl_support | Chart patterns | 1049 | 35.6 | -0.067 | -0.167 | 40.1 | 0.047 |  |
| 78 | ews_double_zigzag | Elliott shapes | 127 | 35.4 | -0.068 | -0.168 | 40.2 | 0.023 |  |
| 79 | unicorn | SMC / ICT | 441 | 36.3 | -0.07 | -0.17 | 38.1 | 0.002 |  |
| 80 | ews_regular_flat | Elliott shapes | 65 | 36.9 | -0.077 | -0.177 | 32.3 | -0.192 |  |
| 81 | pa_engulf | Price action | 330 | 36.1 | -0.078 | -0.178 | 40.0 | 0.041 |  |
| 82 | crt | Liquidity | 967 | 34.3 | -0.083 | -0.183 | 36.2 | -0.046 |  |
| 83 | pa_star | Price action | 47 | 31.9 | -0.092 | -0.192 | 29.8 | -0.159 |  |
| 84 | ews_expanded_flat | Elliott shapes | 412 | 33.7 | -0.094 | -0.194 | 35.9 | -0.049 |  |
| 85 | cp_island_bottom | Chart patterns | 277 | 35.7 | -0.098 | -0.198 | 41.9 | 0.07 |  |
| 86 | cp_dbl_bottom | Chart patterns | 77 | 32.5 | -0.114 | -0.214 | 33.8 | -0.075 |  |
| 87 | cp_channel_up | Chart patterns | 342 | 33.9 | -0.133 | -0.233 | 39.8 | 0.037 |  |
| 88 | orb | Time (sessions) | 189 | 34.4 | -0.14 | -0.24 | 43.4 | 0.091 |  |
| 89 | sc_gann | School call: Gann | 139 | 31.7 | -0.158 | -0.258 | 39.6 | 0.058 |  |
| 90 | harm_abcd_tight | Harmonic: AB=CD | 39 | 30.8 | -0.161 | -0.261 | 35.9 | -0.08 |  |
| 91 | kzs | Time (sessions) | 44 | 31.8 | -0.172 | -0.272 | 34.1 | -0.115 |  |
| 92 | cp_wedge_dn | Chart patterns | 311 | 28.0 | -0.275 | -0.375 | 44.1 | 0.129 |  |
| 93 | ews_ending_diagonal | Elliott shapes | 57 | 28.1 | -0.29 | -0.39 | 36.8 | -0.079 |  |
| 94 | harm_crab_tight | Harmonic: Crab | 1 | 100.0 | 1.5 | 1.4 | 0.0 | -1.0 |  |
| 95 | harm_gartley_tight | Harmonic: Gartley | 1 | 100.0 | 1.5 | 1.4 | 100.0 | 1.5 |  |
| 96 | harm_vol_fiveo_tight | Harmonic: Fiveo (vol swings) | 2 | 50.0 | 1.056 | 0.956 | 0.0 | -0.194 |  |
| 97 | harm_vol_deepcrab | Harmonic: Deepcrab (vol swings) | 5 | 60.0 | 0.746 | 0.646 | 40.0 | 0.246 |  |
| 98 | harm_vol_fiveo | Harmonic: Fiveo (vol swings) | 6 | 50.0 | 0.584 | 0.484 | 50.0 | 0.519 |  |
| 99 | harm_cypher_tight | Harmonic: Cypher | 5 | 60.0 | 0.5 | 0.4 | 20.0 | -0.5 |  |
| 100 | harm_threedrives_tight | Harmonic: Three Drives | 9 | 55.6 | 0.493 | 0.393 | 22.2 | -0.34 |  |
| 101 | harm_threedrives | Harmonic: Three Drives | 11 | 54.5 | 0.449 | 0.349 | 36.4 | -0.005 |  |
| 102 | harm_vol_cypher | Harmonic: Cypher (vol swings) | 19 | 57.9 | 0.447 | 0.347 | 31.6 | -0.191 |  |
| 103 | harm_vol_butterfly | Harmonic: Butterfly (vol swings) | 14 | 42.9 | 0.376 | 0.276 | 28.6 | -0.247 |  |
| 104 | ews_expanding | Elliott shapes | 23 | 52.2 | 0.304 | 0.204 | 56.5 | 0.413 |  |
| 105 | harm_cypher | Harmonic: Cypher | 12 | 50.0 | 0.25 | 0.15 | 16.7 | -0.583 |  |
| 106 | harm_vol_cypher_tight | Harmonic: Cypher (vol swings) | 6 | 50.0 | 0.25 | 0.15 | 50.0 | 0.25 |  |
| 107 | harm_vol_gartley | Harmonic: Gartley (vol swings) | 8 | 50.0 | 0.25 | 0.15 | 62.5 | 0.562 |  |
| 108 | harm_butterfly_tight | Harmonic: Butterfly | 2 | 50.0 | 0.25 | 0.15 | 0.0 | -1.0 |  |
| 109 | harm_vol_butterfly_tight | Harmonic: Butterfly (vol swings) | 2 | 50.0 | 0.25 | 0.15 | 50.0 | 0.25 |  |
| 110 | harm_gartley | Harmonic: Gartley | 13 | 46.2 | 0.217 | 0.117 | 61.5 | 0.629 |  |
| 111 | harm_vol_threedrives | Harmonic: Threedrives (vol swings) | 7 | 42.9 | 0.206 | 0.106 | 28.6 | -0.151 |  |
| 112 | harm_shark | Harmonic: Shark | 16 | 43.8 | 0.147 | 0.047 | 62.5 | 0.616 |  |
| 113 | harm_vol_abcd_tight | Harmonic: Abcd (vol swings) | 28 | 35.7 | 0.09 | -0.01 | 39.3 | 0.179 |  |
| 114 | ews_triple_three | Elliott shapes | 5 | 40.0 | 0.0 | -0.1 | 20.0 | -0.268 |  |
| 115 | ews_triple_zigzag | Elliott shapes | 26 | 38.5 | -0.038 | -0.138 | 42.3 | 0.114 |  |
| 116 | harm_butterfly | Harmonic: Butterfly | 16 | 31.2 | -0.063 | -0.163 | 18.8 | -0.498 |  |
| 117 | harm_vol_threedrives_tight | Harmonic: Threedrives (vol swings) | 4 | 25.0 | -0.14 | -0.24 | 0.0 | -0.765 |  |
| 118 | harm_crab | Harmonic: Crab | 3 | 33.3 | -0.167 | -0.267 | 0.0 | -1.0 |  |
| 119 | harm_shark_tight | Harmonic: Shark | 9 | 33.3 | -0.167 | -0.267 | 66.7 | 0.667 |  |
| 120 | harm_vol_crab | Harmonic: Crab (vol swings) | 4 | 25.0 | -0.375 | -0.475 | 50.0 | 0.25 |  |
| 121 | harm_fiveo_tight | Harmonic: 5-0 | 3 | 0.0 | -0.462 | -0.562 | 33.3 | 0.371 |  |
| 122 | harm_vol_shark | Harmonic: Shark (vol swings) | 14 | 14.3 | -0.582 | -0.682 | 28.6 | -0.225 |  |
| 123 | harm_bat | Harmonic: Bat | 6 | 16.7 | -0.583 | -0.683 | 50.0 | 0.25 |  |
| 124 | harm_vol_bat | Harmonic: Bat (vol swings) | 6 | 16.7 | -0.583 | -0.683 | 50.0 | 0.25 |  |
| 125 | harm_vol_shark_tight | Harmonic: Shark (vol swings) | 8 | 12.5 | -0.688 | -0.788 | 37.5 | -0.062 |  |
| 126 | harm_fiveo | Harmonic: 5-0 | 8 | 0.0 | -0.75 | -0.85 | 25.0 | -0.173 |  |
| 127 | harm_vol_crab_tight | Harmonic: Crab (vol swings) | 1 | 0.0 | -1.0 | -1.1 | 0.0 | -1.0 |  |
| 128 | harm_vol_altbat | Harmonic: Altbat (vol swings) | 2 | 0.0 | -1.0 | -1.1 | 0.0 | -1.0 |  |
| 129 | harm_vol_bat_tight | Harmonic: Bat (vol swings) | 2 | 0.0 | -1.0 | -1.1 | 50.0 | 0.25 |  |
| 130 | harm_bat_tight | Harmonic: Bat | 2 | 0.0 | -1.0 | -1.1 | 50.0 | 0.25 |  |

## Stop study: where should the stop sit? (same entries, target fixed at 2.25 ATR, results in ATR, cost 0.15 ATR)

| group | stop | n | target hit % | stopped % | avg ATR | net ATR | mirror avg ATR | t (net vs 0) |
|---|---|---|---|---|---|---|---|---|
| all | 1.0 ATR | 78386 | 30.9 | 67.0 | 0.037 | -0.113 | 0.055 | -21.14 |
| all | 1.5 ATR | 78386 | 38.5 | 57.6 | 0.013 | -0.137 | 0.022 | -21.24 |
| all | 2.0 ATR | 78386 | 43.9 | 49.9 | -0.005 | -0.155 | 0.009 | -21.01 |
| all | 2.5 ATR | 78386 | 47.6 | 43.8 | -0.032 | -0.182 | -0.014 | -22.33 |
| all | 3.0 ATR | 78386 | 50.6 | 38.7 | -0.052 | -0.202 | -0.031 | -22.79 |
| 1m | 1.0 ATR | 14624 | 32.9 | 66.3 | 0.079 | -0.071 | 0.171 | -5.64 |
| 1m | 1.5 ATR | 14624 | 40.7 | 58.2 | 0.043 | -0.107 | 0.107 | -7.04 |
| 1m | 2.0 ATR | 14624 | 45.8 | 52.8 | -0.027 | -0.177 | 0.055 | -10.13 |
| 1m | 2.5 ATR | 14624 | 50.1 | 47.3 | -0.058 | -0.208 | 0.0 | -10.70 |
| 1m | 3.0 ATR | 14624 | 53.6 | 42.5 | -0.077 | -0.227 | -0.036 | -10.70 |
| 15m | 1.0 ATR | 21625 | 31.0 | 67.6 | 0.029 | -0.121 | 0.053 | -11.80 |
| 15m | 1.5 ATR | 21625 | 38.6 | 59.0 | -0.007 | -0.157 | 0.027 | -12.74 |
| 15m | 2.0 ATR | 21625 | 44.9 | 51.3 | -0.012 | -0.162 | 0.034 | -11.44 |
| 15m | 2.5 ATR | 21625 | 48.6 | 46.0 | -0.063 | -0.213 | 0.014 | -13.50 |
| 15m | 3.0 ATR | 21625 | 52.0 | 41.3 | -0.091 | -0.241 | -0.003 | -14.00 |
| 1h | 1.0 ATR | 21072 | 31.6 | 65.9 | 0.061 | -0.089 | 0.02 | -8.62 |
| 1h | 1.5 ATR | 21072 | 39.2 | 56.5 | 0.042 | -0.108 | -0.005 | -8.65 |
| 1h | 2.0 ATR | 21072 | 44.6 | 49.3 | 0.019 | -0.131 | -0.027 | -9.19 |
| 1h | 2.5 ATR | 21072 | 48.5 | 43.6 | -0.01 | -0.16 | -0.041 | -10.17 |
| 1h | 3.0 ATR | 21072 | 51.6 | 39.0 | -0.034 | -0.184 | -0.052 | -10.71 |
| 4h | 1.0 ATR | 16398 | 28.1 | 69.4 | -0.046 | -0.196 | 0.023 | -17.22 |
| 4h | 1.5 ATR | 16398 | 36.0 | 58.5 | -0.051 | -0.201 | 0.006 | -14.44 |
| 4h | 2.0 ATR | 16398 | 40.9 | 49.1 | -0.049 | -0.199 | 0.016 | -12.60 |
| 4h | 2.5 ATR | 16398 | 44.5 | 41.5 | -0.044 | -0.194 | 0.011 | -11.15 |
| 4h | 3.0 ATR | 16398 | 46.8 | 34.6 | -0.046 | -0.196 | 0.006 | -10.50 |
| 1d | 1.0 ATR | 4667 | 31.6 | 62.4 | 0.124 | -0.026 | -0.029 | -1.19 |
| 1d | 1.5 ATR | 4667 | 36.4 | 50.8 | 0.103 | -0.047 | -0.097 | -1.83 |
| 1d | 2.0 ATR | 4667 | 40.3 | 39.9 | 0.145 | -0.005 | -0.11 | -0.19 |
| 1d | 2.5 ATR | 4667 | 42.1 | 31.9 | 0.133 | -0.017 | -0.156 | -0.57 |
| 1d | 3.0 ATR | 4667 | 43.3 | 26.8 | 0.104 | -0.046 | -0.186 | -1.42 |

| group | question | n | value |
|---|---|---|---|
| all | stopped at 1.5 ATR, target reached later | 57413 | 31.1 % reached it later (mirror direction 31.7 %); 73.2 % of all trades were stopped |
| all | MAE of trades that reached the target (ATR) | 48521 | p50 1.0 · p75 2.33 · p90 4.54 |
| 1m | stopped at 1.5 ATR, target reached later | 11319 | 33.1 % reached it later (mirror direction 34.2 %); 77.4 % of all trades were stopped |
| 1m | MAE of trades that reached the target (ATR) | 9782 | p50 1.03 · p75 2.51 · p90 4.84 |
| 15m | stopped at 1.5 ATR, target reached later | 16804 | 35.8 % reached it later (mirror direction 36.4 %); 77.7 % of all trades were stopped |
| 15m | MAE of trades that reached the target (ATR) | 14506 | p50 1.16 · p75 2.78 · p90 5.62 |
| 1h | stopped at 1.5 ATR, target reached later | 15570 | 32.8 % reached it later (mirror direction 34.3 %); 73.9 % of all trades were stopped |
| 1h | MAE of trades that reached the target (ATR) | 13510 | p50 1.02 · p75 2.44 · p90 4.5 |
| 4h | stopped at 1.5 ATR, target reached later | 11129 | 23.6 % reached it later (mirror direction 23.3 %); 67.9 % of all trades were stopped |
| 4h | MAE of trades that reached the target (ATR) | 8631 | p50 0.91 · p75 1.82 · p90 3.16 |
| 1d | stopped at 1.5 ATR, target reached later | 2591 | 14.2 % reached it later (mirror direction 12.0 %); 55.5 % of all trades were stopped |
| 1d | MAE of trades that reached the target (ATR) | 2092 | p50 0.59 · p75 1.21 · p90 2.0 |

Reading: a stop that is never reached only helps if the AVERAGE (net ATR) goes up, not just the target-hit share; compare with the mirror column (the opposite direction on the same bars).


## Pre-registered tests (signals after the freeze date only; docs/PREREG_2026-11-01.md)

| hypothesis | n | win % | avg R | net avg R | t vs random | net 1st half (n) | net 2nd half (n) | PASS |
|---|---|---|---|---|---|---|---|---|
| H1 sess_amd + loc | 145 | 42.1 | 0.07 | -0.03 | -0.82 | -0.045 (72) | -0.016 (73) |  |
| H2 ohl_open + Late 20-24 | 240 | 36.7 | -0.052 | -0.152 | -0.39 | -0.238 (120) | -0.066 (120) |  |

Gate: n >= 100, t > 3.0, net > 0 overall and in both time halves. Under n = 100 it is not evidence, whatever the numbers say.


## Schools of analysis (all their detectors pooled)

| rank | school | n | avg R |
|---|---|---|---|
| 1 | Harmonic: Deepcrab (vol swings) | 5 | 0.746 |
| 2 | Harmonic: Fiveo (vol swings) | 8 | 0.702 |
| 3 | Harmonic: Three Drives | 20 | 0.469 |
| 4 | Harmonic: Cypher (vol swings) | 25 | 0.4 |
| 5 | Harmonic: Butterfly (vol swings) | 16 | 0.36 |
| 6 | Harmonic: Cypher | 17 | 0.324 |
| 7 | Harmonic: Gartley | 14 | 0.309 |
| 8 | Harmonic: Gartley (vol swings) | 8 | 0.25 |
| 9 | Harmonic: Crab | 4 | 0.25 |
| 10 | Harmonic: Abcd (vol swings) | 127 | 0.106 |
| 11 | Harmonic: Threedrives (vol swings) | 11 | 0.08 |
| 12 | Trend (hedge fund) | 2816 | 0.045 |
| 13 | Elliott wave | 4097 | 0.042 |
| 14 | Momentum / divergence | 2582 | 0.041 |
| 15 | Harmonic: Shark | 25 | 0.034 |
| 16 | Chart patterns (range) | 731 | 0.029 |
| 17 | Chart patterns | 7950 | 0.028 |
| 18 | Fibonacci | 3111 | 0.022 |
| 19 | Elliott shapes | 2834 | 0.013 |
| 20 | Time (sessions) | 3739 | 0.008 |
| 21 | Trend (MA) | 15068 | 0.005 |
| 22 | SMC / ICT | 9051 | 0.002 |
| 23 | Levels / breakouts | 12188 | -0.002 |
| 24 | Liquidity | 8290 | -0.009 |
| 25 | Price action | 1048 | -0.019 |
| 26 | Intermarket (SMT) | 1668 | -0.022 |
| 27 | Harmonic: AB=CD | 156 | -0.024 |
| 28 | Harmonic: Butterfly | 18 | -0.028 |
| 29 | Wyckoff | 181 | -0.031 |
| 30 | School call: Candles | 1615 | -0.036 |
| 31 | School call: Elliott | 768 | -0.045 |
| 32 | School call: Gann | 139 | -0.158 |
| 33 | Harmonic: Crab (vol swings) | 5 | -0.5 |
| 34 | Harmonic: Shark (vol swings) | 22 | -0.621 |
| 35 | Harmonic: 5-0 | 11 | -0.671 |
| 36 | Harmonic: Bat | 8 | -0.687 |
| 37 | Harmonic: Bat (vol swings) | 8 | -0.687 |
| 38 | Harmonic: Altbat (vol swings) | 2 | -1.0 |

## Best timeframe per detector (n >= 30)

| key | tf | n | win % | avg R | net avg R |
|---|---|---|---|---|---|
| abc | 1m | 34 | 50.0 | 0.25 | 0.15 |
| breaker | 1m | 41 | 48.8 | 0.22 | 0.12 |
| breakout | 1d | 67 | 52.2 | 0.392 | 0.292 |
| cisd | 4h | 208 | 42.8 | 0.13 | 0.03 |
| cp_bump_bottom | 15m | 60 | 48.3 | 0.242 | 0.142 |
| cp_bump_top | 15m | 57 | 56.1 | 0.432 | 0.332 |
| cp_channel_dn | 1h | 100 | 52.0 | 0.341 | 0.241 |
| cp_channel_up | 1h | 95 | 40.0 | 0.007 | -0.093 |
| cp_flag_bear | 1m | 101 | 50.5 | 0.292 | 0.192 |
| cp_flag_bull | 1h | 121 | 40.5 | 0.087 | -0.013 |
| cp_hs | 1h | 83 | 54.2 | 0.417 | 0.317 |
| cp_ihs | 4h | 62 | 46.8 | 0.225 | 0.125 |
| cp_island_bottom | 1m | 117 | 39.3 | -0.005 | -0.105 |
| cp_island_top | 1m | 109 | 41.3 | 0.032 | -0.068 |
| cp_multi_bottom | 1m | 53 | 47.2 | 0.179 | 0.079 |
| cp_multi_top | 1h | 130 | 43.8 | 0.134 | 0.034 |
| cp_pennant_bear | 1m | 38 | 47.4 | 0.211 | 0.111 |
| cp_pennant_bull | 1m | 55 | 47.3 | 0.189 | 0.089 |
| cp_tl_resist | 1h | 282 | 48.6 | 0.291 | 0.191 |
| cp_tl_support | 1m | 175 | 44.6 | 0.116 | 0.016 |
| cp_tri_asc | 4h | 32 | 43.8 | 0.175 | 0.075 |
| cp_tri_desc | 15m | 43 | 62.8 | 0.57 | 0.47 |
| cp_wedge_dn | 1m | 51 | 41.2 | 0.029 | -0.071 |
| cp_wedge_up | 1m | 69 | 46.4 | 0.159 | 0.059 |
| crt | 15m | 350 | 38.0 | -0.006 | -0.106 |
| dbl | 1d | 40 | 42.5 | 0.181 | 0.081 |
| donch | 1d | 164 | 40.9 | 0.191 | 0.091 |
| ema_stack | 1d | 295 | 39.3 | 0.158 | 0.058 |
| ew3 | 1h | 240 | 43.3 | 0.109 | 0.009 |
| ew5 | 1m | 52 | 38.5 | -0.031 | -0.131 |
| ew_r2_d1 | 1h | 174 | 51.7 | 0.345 | 0.245 |
| ew_r2_d2 | 1h | 72 | 48.6 | 0.227 | 0.127 |
| ew_r2_v | 1h | 226 | 43.4 | 0.133 | 0.033 |
| ew_r3_d1 | 15m | 53 | 52.8 | 0.373 | 0.273 |
| ew_r3_d2 | 1h | 50 | 34.0 | 0.036 | -0.064 |
| ew_r3_v | 1m | 59 | 49.2 | 0.235 | 0.135 |
| ews_double_combo | 1h | 52 | 51.9 | 0.351 | 0.251 |
| ews_double_zigzag | 15m | 32 | 31.2 | -0.164 | -0.264 |
| ews_expanded_flat | 4h | 91 | 33.0 | -0.027 | -0.127 |
| ews_impulse | 4h | 37 | 45.9 | 0.199 | 0.099 |
| ews_running_flat | 1h | 180 | 41.7 | 0.087 | -0.013 |
| ews_triple_combo | 4h | 31 | 35.5 | -0.016 | -0.116 |
| ews_zigzag | 4h | 191 | 41.9 | 0.134 | 0.034 |
| fib | 4h | 496 | 39.9 | 0.065 | -0.035 |
| fvg | 1m | 824 | 43.4 | 0.111 | 0.011 |
| harm_abcd | 4h | 31 | 41.9 | 0.174 | 0.074 |
| harm_vol_abcd | 1h | 33 | 36.4 | 0.033 | -0.067 |
| judas | 1h | 673 | 40.4 | 0.066 | -0.034 |
| level | 1m | 1206 | 41.5 | 0.059 | -0.041 |
| liqline | 1d | 141 | 44.7 | 0.353 | 0.253 |
| m2022 | 1d | 89 | 51.7 | 0.456 | 0.356 |
| ma_cross | 1d | 136 | 45.6 | 0.324 | 0.224 |
| macd_div | 1d | 75 | 44.0 | 0.287 | 0.187 |
| msb_ob | 1m | 373 | 43.2 | 0.107 | 0.007 |
| ob | 1m | 268 | 45.1 | 0.16 | 0.06 |
| ohl_break | 1d | 58 | 44.8 | 0.259 | 0.159 |
| ohl_open | 1d | 148 | 37.8 | 0.107 | 0.007 |
| orb | 15m | 172 | 34.9 | -0.128 | -0.228 |
| ote | 4h | 157 | 42.7 | 0.135 | 0.035 |
| pa_engulf | 1m | 44 | 38.6 | -0.034 | -0.134 |
| pa_inside | 1h | 83 | 49.4 | 0.255 | 0.155 |
| pa_pin | 1h | 76 | 39.5 | 0.08 | -0.02 |
| po3 | 1h | 51 | 43.1 | 0.118 | 0.018 |
| rsi_div | 1m | 210 | 46.2 | 0.166 | 0.066 |
| sc_candles | 4h | 334 | 38.0 | 0.029 | -0.071 |
| sc_elliott | 1m | 93 | 39.8 | 0.031 | -0.069 |
| sc_gann | 1h | 33 | 33.3 | -0.167 | -0.267 |
| sess_amd | 1m | 118 | 44.1 | 0.102 | 0.002 |
| sma1040 | 1d | 60 | 56.7 | 0.508 | 0.408 |
| smt | 1m | 331 | 45.0 | 0.125 | 0.025 |
| sweep | 1m | 543 | 41.3 | 0.038 | -0.062 |
| tlbreak | 1d | 157 | 42.7 | 0.153 | 0.053 |
| turtle55 | 1d | 74 | 52.7 | 0.505 | 0.405 |
| unicorn | 1m | 66 | 42.4 | 0.061 | -0.039 |
| vwap | 1h | 2028 | 39.9 | 0.04 | -0.06 |
| wavec | 1h | 50 | 58.0 | 0.521 | 0.421 |
| wyck | 4h | 54 | 44.4 | 0.201 | 0.101 |
| zombie | 1d | 43 | 55.8 | 0.496 | 0.396 |

## Long vs short

| key | long n | long avg R | short n | short avg R |
|---|---|---|---|---|
| *ALL* | 0 | None | 0 | None |
| abc | 70 | -0.022 | 67 | 0.137 |
| breaker | 181 | -0.176 | 180 | 0.151 |
| breakout | 519 | -0.038 | 576 | 0.083 |
| cisd | 517 | 0.002 | 496 | 0.034 |
| cp_bump_bottom | 200 | 0.075 | 0 | None |
| cp_bump_top | 0 | None | 161 | 0.274 |
| cp_channel_dn | 0 | None | 369 | 0.118 |
| cp_channel_up | 342 | -0.133 | 0 | None |
| cp_cup_handle | 75 | 0.071 | 0 | None |
| cp_dbl_bottom | 77 | -0.114 | 0 | None |
| cp_dbl_top | 0 | None | 82 | 0.058 |
| cp_diamond_bottom | 42 | 0.25 | 0 | None |
| cp_diamond_top | 0 | None | 40 | 0.062 |
| cp_flag_bear | 0 | None | 432 | 0.1 |
| cp_flag_bull | 493 | -0.032 | 0 | None |
| cp_hs | 0 | None | 303 | 0.149 |
| cp_ihs | 342 | -0.06 | 0 | None |
| cp_island_bottom | 277 | -0.098 | 0 | None |
| cp_island_top | 0 | None | 269 | -0.027 |
| cp_multi_bottom | 373 | 0.043 | 0 | None |
| cp_multi_top | 0 | None | 418 | 0.088 |
| cp_pennant_bear | 0 | None | 268 | -0.033 |
| cp_pennant_bull | 257 | 0.057 | 0 | None |
| cp_round_bottom | 84 | 0.012 | 0 | None |
| cp_tl_resist | 0 | None | 1021 | 0.18 |
| cp_tl_support | 1049 | -0.067 | 0 | None |
| cp_tri_asc | 151 | -0.048 | 0 | None |
| cp_tri_desc | 0 | None | 136 | 0.193 |
| cp_wedge_dn | 311 | -0.275 | 0 | None |
| cp_wedge_up | 0 | None | 378 | 0.064 |
| crt | 483 | -0.195 | 484 | 0.029 |
| dbl | 329 | 0.043 | 366 | 0.012 |
| donch | 1210 | -0.102 | 1472 | 0.124 |
| ema_stack | 2281 | -0.108 | 2597 | 0.081 |
| ew3 | 468 | -0.122 | 501 | 0.196 |
| ew5 | 104 | -0.197 | 134 | 0.057 |
| ew_r2_d1 | 217 | -0.06 | 357 | 0.155 |
| ew_r2_d2 | 146 | -0.144 | 192 | 0.123 |
| ew_r2_v | 405 | -0.046 | 449 | 0.043 |
| ew_r3_d1 | 117 | -0.183 | 158 | 0.262 |
| ew_r3_d2 | 47 | -0.22 | 101 | 0.096 |
| ew_r3_v | 178 | -0.059 | 205 | 0.173 |
| ews_contracting | 32 | -0.032 | 19 | 0.184 |
| ews_double_combo | 111 | 0.069 | 119 | 0.028 |
| ews_double_three | 41 | -0.097 | 44 | 0.293 |
| ews_double_zigzag | 73 | -0.136 | 54 | 0.025 |
| ews_ending_diagonal | 33 | -0.318 | 24 | -0.251 |
| ews_expanded_flat | 209 | -0.135 | 203 | -0.051 |
| ews_expanding | 6 | 0.25 | 17 | 0.324 |
| ews_impulse | 103 | -0.104 | 78 | 0.206 |
| ews_leading_diagonal | 31 | 0.45 | 32 | -0.023 |
| ews_regular_flat | 29 | -0.224 | 36 | 0.042 |
| ews_running_flat | 299 | -0.1 | 289 | 0.183 |
| ews_triple_combo | 35 | 0.092 | 42 | 0.161 |
| ews_triple_three | 1 | 1.5 | 4 | -0.375 |
| ews_triple_zigzag | 12 | 0.042 | 14 | -0.107 |
| ews_zigzag | 434 | -0.063 | 410 | 0.127 |
| fib | 1105 | -0.077 | 1223 | 0.106 |
| fvg | 1664 | -0.028 | 1402 | 0.083 |
| harm_abcd | 58 | -0.141 | 59 | 0.179 |
| harm_abcd_tight | 15 | -0.226 | 24 | -0.119 |
| harm_bat | 5 | -0.5 | 1 | -1.0 |
| harm_bat_tight | 1 | -1.0 | 1 | -1.0 |
| harm_butterfly | 10 | -0.251 | 6 | 0.25 |
| harm_butterfly_tight | 2 | 0.25 | 0 | None |
| harm_crab | 3 | -0.167 | 0 | None |
| harm_crab_tight | 1 | 1.5 | 0 | None |
| harm_cypher | 4 | -0.375 | 8 | 0.562 |
| harm_cypher_tight | 1 | -1.0 | 4 | 0.875 |
| harm_fiveo | 6 | -0.666 | 2 | -1.0 |
| harm_fiveo_tight | 2 | -0.194 | 1 | -1.0 |
| harm_gartley | 5 | -0.5 | 8 | 0.665 |
| harm_gartley_tight | 0 | None | 1 | 1.5 |
| harm_shark | 10 | 0.0 | 6 | 0.393 |
| harm_shark_tight | 5 | -0.5 | 4 | 0.25 |
| harm_threedrives | 5 | 0.0 | 6 | 0.823 |
| harm_threedrives_tight | 4 | -0.375 | 5 | 1.188 |
| harm_vol_abcd | 53 | 0.12 | 46 | 0.101 |
| harm_vol_abcd_tight | 11 | -0.117 | 17 | 0.223 |
| harm_vol_altbat | 0 | None | 2 | -1.0 |
| harm_vol_bat | 4 | -1.0 | 2 | 0.25 |
| harm_vol_bat_tight | 2 | -1.0 | 0 | None |
| harm_vol_butterfly | 8 | -0.154 | 6 | 1.083 |
| harm_vol_butterfly_tight | 0 | None | 2 | 0.25 |
| harm_vol_crab | 4 | -0.375 | 0 | None |
| harm_vol_crab_tight | 1 | -1.0 | 0 | None |
| harm_vol_cypher | 7 | 0.071 | 12 | 0.667 |
| harm_vol_cypher_tight | 1 | -1.0 | 5 | 0.5 |
| harm_vol_deepcrab | 4 | 0.875 | 1 | 0.23 |
| harm_vol_fiveo | 3 | 0.501 | 3 | 0.667 |
| harm_vol_fiveo_tight | 1 | 0.613 | 1 | 1.5 |
| harm_vol_gartley | 4 | -0.375 | 4 | 0.875 |
| harm_vol_shark | 9 | -0.444 | 5 | -0.829 |
| harm_vol_shark_tight | 4 | -0.375 | 4 | -1.0 |
| harm_vol_threedrives | 3 | -0.167 | 4 | 0.485 |
| harm_vol_threedrives_tight | 3 | -0.167 | 1 | -0.06 |
| judas | 1426 | -0.078 | 1407 | 0.111 |
| kzs | 26 | -0.038 | 18 | -0.365 |
| level | 3149 | -0.091 | 1747 | 0.091 |
| liqline | 1266 | -0.054 | 1459 | 0.14 |
| m2022 | 323 | -0.001 | 376 | 0.113 |
| ma_cross | 1398 | -0.025 | 1392 | 0.063 |
| macd_div | 747 | 0.004 | 641 | 0.072 |
| msb_ob | 1003 | -0.124 | 912 | 0.068 |
| ob | 721 | -0.137 | 835 | 0.103 |
| ohl_break | 447 | -0.14 | 469 | 0.044 |
| ohl_open | 1524 | -0.058 | 1516 | 0.094 |
| orb | 96 | -0.219 | 93 | -0.059 |
| ote | 357 | -0.181 | 426 | 0.21 |
| pa_engulf | 170 | -0.08 | 160 | -0.075 |
| pa_inside | 159 | -0.093 | 179 | 0.219 |
| pa_pin | 165 | -0.2 | 168 | 0.111 |
| pa_star | 23 | -0.614 | 24 | 0.409 |
| po3 | 60 | -0.032 | 44 | 0.269 |
| rect | 22 | 0.076 | 14 | 0.071 |
| rsi_div | 610 | -0.041 | 584 | 0.142 |
| sc_candles | 841 | -0.112 | 774 | 0.046 |
| sc_elliott | 379 | -0.142 | 389 | 0.049 |
| sc_gann | 63 | -0.127 | 76 | -0.183 |
| sess_amd | 274 | 0.008 | 295 | 0.021 |
| sma1040 | 28 | 0.62 | 32 | 0.41 |
| smt | 829 | -0.147 | 839 | 0.101 |
| sweep | 2094 | -0.108 | 1603 | 0.071 |
| tlbreak | 1064 | -0.114 | 1177 | 0.16 |
| turtle55 | 33 | 0.251 | 41 | 0.71 |
| unicorn | 226 | -0.199 | 215 | 0.065 |
| vwap | 3607 | -0.08 | 3793 | 0.093 |
| wavec | 90 | 0.151 | 91 | 0.369 |
| wyck | 101 | -0.048 | 80 | -0.011 |
| zombie | 462 | -0.03 | 439 | -0.009 |

## Trend filter: signal WITH vs AGAINST the 100-bar trend (time-series momentum)

| key | with n | with win % | with avg R | against n | against win % | against avg R |
|---|---|---|---|---|---|---|
| *ALL* | 44274 | 38.1 | 0.0 | 33788 | 38.9 | 0.018 |
| abc | 38 | 44.7 | 0.211 | 99 | 37.4 | -0.003 |
| breaker | 176 | 37.5 | -0.013 | 185 | 37.8 | -0.012 |
| breakout | 738 | 40.1 | 0.043 | 355 | 38.3 | -0.013 |
| cisd | 369 | 40.1 | 0.036 | 641 | 38.8 | 0.012 |
| cp_bump_bottom | 49 | 42.9 | 0.087 | 149 | 41.6 | 0.068 |
| cp_bump_top | 57 | 47.4 | 0.236 | 102 | 51.0 | 0.295 |
| cp_channel_dn | 236 | 41.9 | 0.086 | 131 | 45.8 | 0.172 |
| cp_channel_up | 194 | 33.5 | -0.154 | 146 | 34.9 | -0.093 |
| cp_cup_handle | 66 | 39.4 | 0.047 | 9 | 44.4 | 0.251 |
| cp_dbl_bottom | 43 | 25.6 | -0.302 | 34 | 41.2 | 0.123 |
| cp_dbl_top | 53 | 37.7 | -0.003 | 29 | 44.8 | 0.17 |
| cp_diamond_bottom | 27 | 55.6 | 0.389 | 15 | 40.0 | 0.0 |
| cp_diamond_top | 27 | 44.4 | 0.111 | 13 | 38.5 | -0.038 |
| cp_flag_bear | 300 | 39.3 | 0.054 | 131 | 46.6 | 0.194 |
| cp_flag_bull | 297 | 37.0 | -0.021 | 193 | 35.8 | -0.047 |
| cp_hs | 152 | 45.4 | 0.209 | 149 | 42.3 | 0.086 |
| cp_ihs | 156 | 39.1 | 0.013 | 183 | 33.3 | -0.148 |
| cp_island_bottom | 141 | 31.9 | -0.199 | 130 | 40.0 | 0.015 |
| cp_island_top | 129 | 34.1 | -0.137 | 138 | 43.5 | 0.091 |
| cp_multi_bottom | 195 | 38.5 | 0.019 | 177 | 41.2 | 0.061 |
| cp_multi_top | 236 | 40.7 | 0.068 | 180 | 42.8 | 0.112 |
| cp_pennant_bear | 187 | 34.8 | -0.064 | 80 | 37.5 | 0.018 |
| cp_pennant_bull | 160 | 37.5 | -0.04 | 96 | 44.8 | 0.205 |
| cp_round_bottom | 78 | 38.5 | -0.038 | 6 | 66.7 | 0.667 |
| cp_tl_resist | 543 | 44.6 | 0.196 | 474 | 44.9 | 0.161 |
| cp_tl_support | 484 | 33.1 | -0.125 | 565 | 37.7 | -0.017 |
| cp_tri_asc | 78 | 39.7 | 0.012 | 72 | 33.3 | -0.099 |
| cp_tri_desc | 85 | 42.4 | 0.085 | 51 | 54.9 | 0.373 |
| cp_wedge_dn | 110 | 28.2 | -0.253 | 201 | 27.9 | -0.287 |
| cp_wedge_up | 153 | 39.9 | 0.109 | 225 | 38.7 | 0.033 |
| crt | 356 | 33.4 | -0.098 | 607 | 34.9 | -0.072 |
| dbl | 434 | 38.7 | -0.012 | 260 | 42.3 | 0.095 |
| donch | 2319 | 39.1 | 0.026 | 355 | 37.5 | -0.019 |
| ema_stack | 3948 | 37.2 | -0.024 | 904 | 41.3 | 0.063 |
| ew3 | 568 | 41.9 | 0.074 | 396 | 39.6 | -0.003 |
| ew5 | 189 | 37.0 | -0.028 | 49 | 32.7 | -0.154 |
| ew_r2_d1 | 354 | 39.5 | 0.054 | 220 | 40.0 | 0.105 |
| ew_r2_d2 | 188 | 37.2 | -0.004 | 150 | 36.7 | 0.022 |
| ew_r2_v | 532 | 38.2 | 0.005 | 318 | 35.5 | -0.001 |
| ew_r3_d1 | 237 | 41.4 | 0.109 | 38 | 28.9 | -0.151 |
| ew_r3_d2 | 131 | 35.1 | 0.003 | 17 | 35.3 | -0.06 |
| ew_r3_v | 336 | 41.1 | 0.09 | 47 | 34.0 | -0.111 |
| ews_contracting | 19 | 52.6 | 0.316 | 32 | 34.4 | -0.11 |
| ews_double_combo | 59 | 42.4 | 0.131 | 171 | 39.2 | 0.019 |
| ews_double_three | 33 | 42.4 | 0.087 | 51 | 43.1 | 0.138 |
| ews_double_zigzag | 17 | 47.1 | 0.176 | 110 | 33.6 | -0.106 |
| ews_ending_diagonal | 2 | 50.0 | 0.25 | 55 | 27.3 | -0.309 |
| ews_expanded_flat | 187 | 32.1 | -0.159 | 222 | 35.1 | -0.037 |
| ews_expanding | 6 | 33.3 | -0.167 | 17 | 58.8 | 0.471 |
| ews_impulse | 15 | 26.7 | -0.333 | 166 | 40.4 | 0.062 |
| ews_leading_diagonal | 24 | 41.7 | 0.244 | 39 | 46.2 | 0.189 |
| ews_regular_flat | 34 | 29.4 | -0.265 | 31 | 45.2 | 0.129 |
| ews_running_flat | 384 | 39.1 | 0.034 | 202 | 39.6 | 0.059 |
| ews_triple_combo | 15 | 53.3 | 0.363 | 62 | 38.7 | 0.073 |
| ews_triple_three | 0 | None | None | 5 | 40.0 | 0.0 |
| ews_triple_zigzag | 4 | 0.0 | -1.0 | 22 | 45.5 | 0.136 |
| ews_zigzag | 315 | 37.1 | 0.003 | 528 | 39.2 | 0.047 |
| fib | 1151 | 39.4 | 0.034 | 1170 | 38.2 | 0.007 |
| fvg | 1772 | 38.4 | 0.02 | 1272 | 39.3 | 0.021 |
| harm_abcd | 43 | 39.5 | 0.037 | 74 | 37.8 | 0.011 |
| harm_abcd_tight | 13 | 23.1 | -0.336 | 26 | 34.6 | -0.073 |
| harm_bat | 2 | 0.0 | -1.0 | 4 | 25.0 | -0.375 |
| harm_bat_tight | 1 | 0.0 | -1.0 | 1 | 0.0 | -1.0 |
| harm_butterfly | 5 | 60.0 | 0.5 | 11 | 18.2 | -0.319 |
| harm_butterfly_tight | 1 | 100.0 | 1.5 | 1 | 0.0 | -1.0 |
| harm_crab | 0 | None | None | 3 | 33.3 | -0.167 |
| harm_crab_tight | 0 | None | None | 1 | 100.0 | 1.5 |
| harm_cypher | 6 | 16.7 | -0.583 | 6 | 83.3 | 1.083 |
| harm_cypher_tight | 3 | 33.3 | -0.167 | 2 | 100.0 | 1.5 |
| harm_fiveo | 4 | 0.0 | -0.597 | 4 | 0.0 | -0.902 |
| harm_fiveo_tight | 2 | 0.0 | -0.194 | 1 | 0.0 | -1.0 |
| harm_gartley | 8 | 50.0 | 0.352 | 5 | 40.0 | 0.0 |
| harm_gartley_tight | 0 | None | None | 1 | 100.0 | 1.5 |
| harm_shark | 6 | 33.3 | -0.024 | 10 | 50.0 | 0.25 |
| harm_shark_tight | 4 | 25.0 | -0.375 | 5 | 40.0 | 0.0 |
| harm_threedrives | 3 | 33.3 | 0.147 | 8 | 62.5 | 0.562 |
| harm_threedrives_tight | 3 | 33.3 | 0.147 | 6 | 66.7 | 0.667 |
| harm_vol_abcd | 31 | 45.2 | 0.261 | 68 | 38.2 | 0.042 |
| harm_vol_abcd_tight | 7 | 14.3 | -0.295 | 21 | 42.9 | 0.218 |
| harm_vol_altbat | 0 | None | None | 2 | 0.0 | -1.0 |
| harm_vol_bat | 3 | 0.0 | -1.0 | 3 | 33.3 | -0.167 |
| harm_vol_bat_tight | 1 | 0.0 | -1.0 | 1 | 0.0 | -1.0 |
| harm_vol_butterfly | 3 | 66.7 | 0.667 | 11 | 36.4 | 0.297 |
| harm_vol_butterfly_tight | 1 | 100.0 | 1.5 | 1 | 0.0 | -1.0 |
| harm_vol_crab | 0 | None | None | 4 | 25.0 | -0.375 |
| harm_vol_crab_tight | 0 | None | None | 1 | 0.0 | -1.0 |
| harm_vol_cypher | 8 | 37.5 | -0.062 | 11 | 72.7 | 0.818 |
| harm_vol_cypher_tight | 3 | 33.3 | -0.167 | 3 | 66.7 | 0.667 |
| harm_vol_deepcrab | 0 | None | None | 5 | 60.0 | 0.746 |
| harm_vol_fiveo | 5 | 60.0 | 0.823 | 1 | 0.0 | -0.609 |
| harm_vol_fiveo_tight | 2 | 50.0 | 1.056 | 0 | None | None |
| harm_vol_gartley | 6 | 33.3 | -0.167 | 2 | 100.0 | 1.5 |
| harm_vol_shark | 3 | 0.0 | -0.715 | 11 | 18.2 | -0.545 |
| harm_vol_shark_tight | 2 | 0.0 | -1.0 | 6 | 16.7 | -0.583 |
| harm_vol_threedrives | 3 | 33.3 | 0.147 | 4 | 50.0 | 0.25 |
| harm_vol_threedrives_tight | 3 | 33.3 | 0.147 | 1 | 0.0 | -1.0 |
| judas | 1777 | 39.9 | 0.023 | 1043 | 39.0 | 0.005 |
| kzs | 7 | 28.6 | -0.286 | 37 | 32.4 | -0.151 |
| level | 2334 | 36.2 | -0.058 | 2518 | 38.4 | 0.004 |
| liqline | 1523 | 41.0 | 0.063 | 1191 | 39.5 | 0.029 |
| m2022 | 408 | 39.5 | 0.035 | 288 | 41.0 | 0.098 |
| ma_cross | 1636 | 37.7 | -0.006 | 1136 | 40.2 | 0.058 |
| macd_div | 249 | 36.5 | -0.021 | 1135 | 39.6 | 0.047 |
| msb_ob | 927 | 36.0 | -0.046 | 976 | 37.1 | -0.021 |
| ob | 854 | 35.8 | -0.044 | 695 | 39.1 | 0.032 |
| ohl_break | 526 | 37.8 | -0.012 | 386 | 35.2 | -0.094 |
| ohl_open | 1644 | 38.4 | -0.004 | 1388 | 39.8 | 0.047 |
| orb | 113 | 31.0 | -0.226 | 76 | 39.5 | -0.013 |
| ote | 356 | 39.3 | 0.025 | 425 | 39.5 | 0.036 |
| pa_engulf | 152 | 34.9 | -0.11 | 178 | 37.1 | -0.05 |
| pa_inside | 204 | 41.2 | 0.098 | 134 | 40.3 | 0.032 |
| pa_pin | 142 | 38.7 | 0.05 | 190 | 33.7 | -0.121 |
| pa_star | 14 | 28.6 | -0.188 | 33 | 33.3 | -0.051 |
| po3 | 52 | 44.2 | 0.145 | 51 | 41.2 | 0.067 |
| rect | 26 | 38.5 | 0.007 | 10 | 50.0 | 0.25 |
| rsi_div | 284 | 41.2 | 0.119 | 904 | 38.7 | 0.025 |
| sc_candles | 645 | 35.7 | -0.057 | 962 | 37.4 | -0.022 |
| sc_elliott | 279 | 30.5 | -0.175 | 487 | 39.8 | 0.023 |
| sc_gann | 74 | 35.1 | -0.057 | 63 | 27.0 | -0.29 |
| sess_amd | 248 | 43.1 | 0.097 | 319 | 37.0 | -0.05 |
| sma1040 | 27 | 44.4 | 0.163 | 33 | 66.7 | 0.791 |
| smt | 866 | 35.7 | -0.058 | 801 | 39.1 | 0.015 |
| sweep | 1657 | 36.1 | -0.04 | 2031 | 37.1 | -0.022 |
| tlbreak | 1048 | 38.7 | 0.009 | 1187 | 40.0 | 0.044 |
| turtle55 | 53 | 50.9 | 0.499 | 21 | 57.1 | 0.522 |
| unicorn | 246 | 37.4 | -0.046 | 193 | 34.7 | -0.105 |
| vwap | 5920 | 38.3 | 0.002 | 1448 | 39.9 | 0.034 |
| wavec | 54 | 46.3 | 0.305 | 127 | 48.0 | 0.242 |
| wyck | 69 | 33.3 | -0.139 | 112 | 38.4 | 0.035 |
| zombie | 489 | 38.2 | -0.012 | 410 | 37.3 | -0.025 |

## Time of day (UTC session, intraday bars) and weekday - every detector pooled

| when | n | win % | avg R |
|---|---|---|---|
| Fri | 9095 | 35.9 | 0.045 |
| Mon | 9463 | 38.2 | -0.029 |
| Sat | 23080 | 39.0 | 0.012 |
| Sun | 8691 | 37.5 | -0.033 |
| Thu | 9179 | 38.6 | 0.018 |
| Tue | 9399 | 38.9 | 0.001 |
| Wed | 9479 | 40.0 | 0.033 |
| Asia 00-07 | 22208 | 39.7 | 0.025 |
| Late 20-24 | 12489 | 36.9 | -0.029 |
| London 07-12 | 11916 | 40.5 | 0.026 |
| New York 12-20 | 27106 | 37.6 | -0.008 |

## Chain grades (docs/PIPELINE.md): every detector signal tagged with 5 context layers - htf trend, location (discount/premium), volume, volatility regime, session

Gate for a grade to count: n >= 100, t > 3 vs random direction, avg R > 0 in BOTH halves (first half = in-sample, second half = out-of-sample).

| group | n | win % | avg R | random avg R | t | 1st half n | 1st half avg R | 2nd half n | 2nd half avg R | passes gate |
|---|---|---|---|---|---|---|---|---|---|---|
| all signals | 78386 | 38.5 | 0.008 | 0.009 | -0.25 | 34207 | 0.006 | 44179 | 0.01 |  |
| grade A+++ | 720 | 36.7 | -0.021 | -0.059 | +0.65 | 272 | -0.004 | 448 | -0.032 |  |
| grade A+ | 11459 | 37.7 | 0.003 | -0.006 | +0.66 | 4540 | -0.031 | 6919 | 0.025 |  |
| grade A | 24885 | 37.7 | -0.002 | 0.043 | -4.50 | 10148 | 0.008 | 14737 | -0.008 |  |
| grade B | 26654 | 39.0 | 0.019 | -0.001 | +1.98 | 11965 | 0.017 | 14689 | 0.02 |  |
| grade C | 14668 | 39.4 | 0.011 | -0.014 | +1.88 | 7282 | 0.008 | 7386 | 0.013 |  |
| layer htf | 44274 | 38.1 | 0.0 | 0.005 | -0.59 | 19377 | 0.009 | 24897 | -0.007 |  |
| layer loc | 19772 | 37.4 | -0.015 | 0.02 | -3.24 | 8579 | -0.0 | 11193 | -0.026 |  |
| layer vol | 25006 | 38.7 | 0.008 | 0.001 | +0.76 | 11111 | -0.002 | 13895 | 0.016 |  |
| layer reg | 57314 | 38.0 | 0.01 | -0.0 | +1.63 | 24674 | 0.006 | 32640 | 0.013 |  |
| layer time | 43689 | 38.3 | 0.01 | 0.044 | -4.61 | 16408 | -0.011 | 27281 | 0.022 |  |
| no htf | 34112 | 38.9 | 0.018 | 0.016 | +0.29 | 14830 | 0.002 | 19282 | 0.031 |  |
| no loc | 58614 | 38.8 | 0.016 | 0.006 | +1.56 | 25628 | 0.008 | 32986 | 0.022 |  |
| no vol | 53380 | 38.3 | 0.008 | 0.013 | -0.80 | 23096 | 0.01 | 30284 | 0.007 |  |
| no reg | 21072 | 39.6 | 0.002 | 0.036 | -3.11 | 9533 | 0.004 | 11539 | 0.0 |  |
| no time | 34697 | 38.7 | 0.006 | -0.035 | +4.80 | 17799 | 0.021 | 16898 | -0.01 |  |
| no loc / sma1040 | 56 | 58.9 | 0.559 | 0.251 | +1.82 | 16 | 0.562 | 40 | 0.558 |  |
| grade A / turtle55 | 33 | 54.5 | 0.525 | 0.553 | -0.12 | 14 | 0.95 | 19 | 0.213 |  |
| no loc / turtle55 | 74 | 52.7 | 0.505 | 0.314 | +1.10 | 27 | 0.594 | 47 | 0.454 |  |
| grade B / harm_abcd | 45 | 57.8 | 0.48 | 0.222 | +0.98 | 25 | 0.564 | 20 | 0.375 |  |
| grade A / po3 | 36 | 55.6 | 0.445 | 0.257 | +0.81 | 16 | 0.637 | 20 | 0.291 |  |
| grade C / cp_tri_desc | 39 | 56.4 | 0.41 | -0.103 | +1.95 | 19 | 0.053 | 20 | 0.75 |  |
| grade B / cp_channel_dn | 145 | 53.8 | 0.382 | -0.013 | +2.97 | 47 | 0.277 | 98 | 0.432 |  |
| grade B / cp_tri_desc | 38 | 55.3 | 0.382 | 0.513 | -0.42 | 18 | 0.667 | 20 | 0.125 |  |
| grade C / cp_bump_top | 42 | 52.4 | 0.36 | -0.167 | +2.13 | 15 | 0.141 | 27 | 0.481 |  |
| loc / wavec | 54 | 50.0 | 0.359 | 0.243 | +0.51 | 22 | 0.705 | 32 | 0.122 |  |
| grade A / cp_bump_bottom | 45 | 53.3 | 0.35 | 0.038 | +1.21 | 15 | 0.383 | 30 | 0.333 |  |
| grade A / cp_bump_top | 47 | 51.1 | 0.34 | -0.007 | +1.71 | 20 | 0.58 | 27 | 0.162 |  |
| loc / ews_triple_combo | 31 | 48.4 | 0.333 | 0.074 | +1.14 | 13 | -0.076 | 18 | 0.629 |  |
| grade B / cp_tl_resist | 347 | 51.3 | 0.324 | 0.128 | +2.37 | 151 | 0.139 | 196 | 0.467 |  |
| grade B / harm_vol_abcd | 34 | 52.9 | 0.324 | 0.176 | +0.49 | 16 | 0.719 | 18 | -0.028 |  |

## Conflicts (pointing opposite ways on the same bar)

| a | b | together | opposite | % |
|---|---|---|---|---|
| sweep | vwap | 6560 | 3940 | 60.1 |
| level | vwap | 8062 | 3849 | 47.7 |
| ema_stack | sweep | 3306 | 2452 | 74.2 |
| ema_stack | level | 3861 | 2043 | 52.9 |
| fvg | vwap | 4458 | 1756 | 39.4 |
| macd_div | vwap | 2120 | 1704 | 80.4 |
| ohl_open | vwap | 3854 | 1617 | 42.0 |
| judas | vwap | 4735 | 1588 | 33.5 |
| msb_ob | vwap | 2778 | 1552 | 55.9 |
| judas | level | 3049 | 1500 | 49.2 |
| fib | vwap | 2989 | 1499 | 50.2 |
| level | sweep | 3613 | 1486 | 41.1 |
| rsi_div | vwap | 1833 | 1425 | 77.7 |
| fvg | level | 3069 | 1396 | 45.5 |
| liqline | vwap | 3598 | 1345 | 37.4 |
| tlbreak | vwap | 2657 | 1329 | 50.0 |
| ma_cross | sweep | 2026 | 1304 | 64.4 |
| level | ma_cross | 2476 | 1296 | 52.3 |
| ob | vwap | 2455 | 1288 | 52.5 |
| ma_cross | vwap | 4181 | 1278 | 30.6 |
| sc_candles | vwap | 1792 | 1232 | 68.8 |
| judas | sweep | 2082 | 1221 | 58.6 |
| smt | vwap | 2647 | 1183 | 44.7 |
| level | ohl_open | 2173 | 1138 | 52.4 |
| level | liqline | 1890 | 1011 | 53.5 |

## Confluence: more agreeing families = better?

| agreeing families | n | win % | avg R |
|---|---|---|---|
| 1 families | 15 | 46.7 | 0.167 |
| 2 families | 180 | 36.1 | -0.056 |
| 2 families (with opposition) | 706 | 39.5 | 0.047 |
| 3 families | 567 | 36.0 | -0.051 |
| 3 families (with opposition) | 3570 | 38.2 | 0.002 |
| 4+ families | 873 | 37.2 | -0.029 |
| 4+ families (with opposition) | 6696 | 38.5 | 0.005 |

## Gann time cycles: another swing pivot within +-2 bars of pivot + 30/45/60/90/120/144/180 bars vs ordinary offsets

| tf | Gann hit % | Gann tries | ordinary hit % | ordinary tries | difference (sigma) |
|---|---|---|---|---|---|
| 1m | 85.2 | 30574 | 85.4 | 421402 | -0.7 |
| 1m shapes 120/180/240/360 deg | 83.4 | 12471 | 83.4 | 12486 | -0.2 |
| 15m | 65.7 | 20414 | 65.2 | 283120 | +1.4 |
| 15m shapes 120/180/240/360 deg | 63.8 | 10575 | 64.2 | 10532 | -0.7 |
| 1h | 57.3 | 15809 | 57.4 | 218773 | -0.1 |
| 1h shapes 120/180/240/360 deg | 56.0 | 8657 | 56.3 | 8633 | -0.6 |
| 4h | 56.1 | 12073 | 57.3 | 166804 | -2.6 |
| 4h shapes 120/180/240/360 deg | 56.8 | 6819 | 56.3 | 6822 | +0.7 |
| 1d | 55.0 | 3289 | 55.3 | 44259 | -0.3 |
| 1d shapes 120/180/240/360 deg | 57.0 | 2078 | 56.4 | 2085 | +0.6 |

Rough sigma (overlapping tries). Above +3 on several timeframes would be evidence for Gann timing; around 0 = ordinary offsets. Random-walk self-tests: fixed counts -1.2; shapes (control = same points with the cycle length of another swing) +0.4 to +2.5 over 4 seeds, so only > +3 on several timeframes counts.

## Gann zone trades OUT OF SAMPLE (walk-forward: grid refitted on everything before each 10 % slice of the last half, traded only in that slice; Workspace rule incl. time stop)

| tf | trades | win % | avg R | random-direction avg R | difference (t) |
|---|---|---|---|---|---|
| 15m | 84 | 28.6 | +0.454 | +0.066 | +1.28 |
| 1d | 52 | 38.5 | +0.134 | -0.010 | +0.51 |
| 1h | 110 | 23.6 | -0.115 | -0.053 | -0.31 |
| 4h | 91 | 33.0 | +0.121 | -0.013 | +0.62 |

Random-walk self-test (walk-forward, 6 x 5000 bars): +0.07R vs random -0.02R, t +0.65 (198 trades) - so only t > +3 with n >= 100 on several timeframes counts as evidence. No costs.

## Gann astro: lunar phase (daily bars, all symbols pooled; Dichev & Janes 2001 found new-moon days about twice the full-moon days)

| window | days | mean daily return % |
|---|---|---|
| 15 days around new moon | 2392 | -0.134 |
| 15 days around full moon | 2442 | 0.025 |

Difference t = -1.98 (|t| > 2 would be a hint, > 3 evidence; overlapping symbols are correlated, so this is generous).

## Exit variants on the SAME entries (RR and break-even stop)

Which target / exit gives the best expectancy. Break-even break = win rate needed = 1/(1+RR). t = mean R vs 0 (paired across the same entries, roughly). Only the totals below are for the whole pool; per-detector rows are in the JSON.

Costs: 0.1R per trade assumed (net column = avg R - costs). Costs are a planning estimate, not measured.

| exit | n | win % | avg R | net avg R (after costs) | total R | t |
|---|---|---|---|---|---|---|
| rr1.0 | 78386 | 49.4 | -0.01 | -0.11 | -771.8 | -2.78 |
| rr1.5 | 78386 | 40.8 | 0.008 | -0.092 | 626.9 | +1.86 |
| rr2.0 | 78386 | 35.8 | 0.028 | -0.072 | 2186.1 | +5.65 |
| rr3.0 | 78386 | 30.1 | 0.047 | -0.053 | 3719.1 | +8.04 |
| rr1.5_be | 78386 | 35.0 | 0.012 | -0.088 | 904.6 | +2.88 |
| rr2.0_be | 78386 | 27.9 | 0.029 | -0.071 | 2299.0 | +6.63 |
| rr1.5_h16 | 78386 | 42.3 | 0.006 | -0.094 | 453.2 | +1.43 |
| rr2.0_h16 | 78386 | 39.3 | 0.02 | -0.08 | 1581.1 | +4.50 |
| pt_1.5_3 | 78386 | 49.4 | 0.04 | -0.06 | 3137.1 | +9.61 |
| pt_1.0_3 | 78386 | 49.4 | 0.027 | -0.073 | 2106.3 | +6.91 |
| pt_1.5_5 | 78386 | 49.4 | 0.055 | -0.045 | 4321.1 | +12.79 |
| trail_only | 78386 | 49.4 | 0.094 | -0.006 | 7340.2 | +18.84 |

## Exit variant x timeframe x trend (is the htf sign flip caused by the exit? docs/PREREG_2026-11-01.md)

Same entries, every detector pooled. If 'with' stays below 'against' on 1h / 1m under every exit, the exit is not the cause.

| tf | exit | with n | with avg R | with t | against n | against avg R | against t |
|---|---|---|---|---|---|---|---|
| 15m | rr1.0 | 12259 | -0.003 | -0.38 | 9262 | -0.029 | -2.77 |
| 15m | rr1.5 | 12259 | 0.003 | +0.29 | 9262 | -0.022 | -1.74 |
| 15m | rr2.0 | 12259 | 0.016 | +1.29 | 9262 | -0.01 | -0.68 |
| 15m | rr3.0 | 12259 | 0.038 | +2.49 | 9262 | 0.018 | +1.01 |
| 15m | rr1.5_be | 12259 | -0.004 | -0.36 | 9262 | -0.006 | -0.52 |
| 15m | rr2.0_be | 12259 | 0.004 | +0.39 | 9262 | 0.007 | +0.56 |
| 15m | rr1.5_h16 | 12259 | -0.013 | -1.25 | 9262 | -0.015 | -1.28 |
| 15m | rr2.0_h16 | 12259 | -0.004 | -0.39 | 9262 | -0.006 | -0.45 |
| 15m | pt_1.5_3 | 12259 | 0.022 | +2.13 | 9262 | 0.011 | +0.91 |
| 15m | pt_1.0_3 | 12259 | 0.018 | +1.88 | 9262 | 0.001 | +0.11 |
| 15m | pt_1.5_5 | 12259 | 0.031 | +2.90 | 9262 | 0.03 | +2.37 |
| 15m | trail_only | 12259 | 0.057 | +4.74 | 9262 | 0.069 | +4.71 |
| 1d | rr1.0 | 2669 | 0.01 | +0.50 | 1998 | 0.115 | +5.25 |
| 1d | rr1.5 | 2669 | -0.012 | -0.56 | 1998 | 0.177 | +6.71 |
| 1d | rr2.0 | 2669 | 0.019 | +0.76 | 1998 | 0.23 | +7.67 |
| 1d | rr3.0 | 2669 | 0.081 | +2.78 | 1998 | 0.296 | +8.35 |
| 1d | rr1.5_be | 2669 | -0.01 | -0.49 | 1998 | 0.153 | +6.11 |
| 1d | rr2.0_be | 2669 | 0.01 | +0.45 | 1998 | 0.19 | +6.82 |
| 1d | rr1.5_h16 | 2669 | -0.003 | -0.13 | 1998 | 0.159 | +6.16 |
| 1d | rr2.0_h16 | 2669 | 0.036 | +1.50 | 1998 | 0.2 | +6.85 |
| 1d | pt_1.5_3 | 2669 | 0.006 | +0.27 | 1998 | 0.19 | +7.18 |
| 1d | pt_1.0_3 | 2669 | 0.017 | +0.84 | 1998 | 0.172 | +6.99 |
| 1d | pt_1.5_5 | 2669 | 0.005 | +0.24 | 1998 | 0.215 | +7.74 |
| 1d | trail_only | 2669 | 0.023 | +0.97 | 1998 | 0.278 | +8.43 |
| 1h | rr1.0 | 11753 | 0.022 | +2.38 | 9292 | -0.016 | -1.54 |
| 1h | rr1.5 | 11753 | 0.036 | +3.20 | 9292 | 0.018 | +1.43 |
| 1h | rr2.0 | 11753 | 0.055 | +4.31 | 9292 | 0.047 | +3.25 |
| 1h | rr3.0 | 11753 | 0.047 | +3.08 | 9292 | 0.057 | +3.25 |
| 1h | rr1.5_be | 11753 | 0.04 | +3.90 | 9292 | 0.009 | +0.76 |
| 1h | rr2.0_be | 11753 | 0.055 | +4.79 | 9292 | 0.037 | +2.84 |
| 1h | rr1.5_h16 | 11753 | 0.044 | +4.23 | 9292 | 0.004 | +0.30 |
| 1h | rr2.0_h16 | 11753 | 0.053 | +4.56 | 9292 | 0.019 | +1.50 |
| 1h | pt_1.5_3 | 11753 | 0.062 | +5.84 | 9292 | 0.036 | +2.99 |
| 1h | pt_1.0_3 | 11753 | 0.05 | +5.02 | 9292 | 0.023 | +2.07 |
| 1h | pt_1.5_5 | 11753 | 0.072 | +6.60 | 9292 | 0.041 | +3.35 |
| 1h | trail_only | 11753 | 0.097 | +7.89 | 9292 | 0.073 | +5.23 |
| 1m | rr1.0 | 8221 | -0.061 | -5.58 | 6218 | 0.029 | +2.31 |
| 1m | rr1.5 | 8221 | -0.038 | -2.81 | 6218 | 0.118 | +7.51 |
| 1m | rr2.0 | 8221 | -0.021 | -1.34 | 6218 | 0.179 | +9.72 |
| 1m | rr3.0 | 8221 | -0.028 | -1.51 | 6218 | 0.287 | +12.40 |
| 1m | rr1.5_be | 8221 | -0.017 | -1.39 | 6218 | 0.118 | +7.95 |
| 1m | rr2.0_be | 8221 | 0.01 | +0.73 | 6218 | 0.158 | +9.46 |
| 1m | rr1.5_h16 | 8221 | -0.022 | -1.71 | 6218 | 0.09 | +6.04 |
| 1m | rr2.0_h16 | 8221 | 0.009 | +0.62 | 6218 | 0.132 | +7.85 |
| 1m | pt_1.5_3 | 8221 | 0.041 | +3.06 | 6218 | 0.166 | +10.44 |
| 1m | pt_1.0_3 | 8221 | 0.013 | +1.04 | 6218 | 0.123 | +8.39 |
| 1m | pt_1.5_5 | 8221 | 0.087 | +5.97 | 6218 | 0.201 | +11.93 |
| 1m | trail_only | 8221 | 0.179 | +9.98 | 6218 | 0.287 | +14.03 |
| 4h | rr1.0 | 9372 | -0.018 | -1.72 | 7018 | -0.043 | -3.62 |
| 4h | rr1.5 | 9372 | -0.012 | -0.94 | 7018 | -0.064 | -4.55 |
| 4h | rr2.0 | 9372 | 0.016 | +1.12 | 7018 | -0.09 | -5.75 |
| 4h | rr3.0 | 9372 | 0.057 | +3.49 | 7018 | -0.133 | -7.59 |
| 4h | rr1.5_be | 9372 | -0.006 | -0.54 | 7018 | -0.051 | -3.91 |
| 4h | rr2.0_be | 9372 | 0.017 | +1.38 | 7018 | -0.063 | -4.46 |
| 4h | rr1.5_h16 | 9372 | -0.011 | -0.99 | 7018 | -0.058 | -4.41 |
| 4h | rr2.0_h16 | 9372 | 0.003 | +0.24 | 7018 | -0.079 | -5.49 |
| 4h | pt_1.5_3 | 9372 | 0.026 | +2.20 | 7018 | -0.047 | -3.60 |
| 4h | pt_1.0_3 | 9372 | 0.015 | +1.37 | 7018 | -0.048 | -3.86 |
| 4h | pt_1.5_5 | 9372 | 0.031 | +2.59 | 7018 | -0.044 | -3.31 |
| 4h | trail_only | 9372 | 0.059 | +4.29 | 7018 | -0.046 | -3.19 |

## Per market (each market alone, all timeframes, all sides; same gate, not evidence on its own)

Gate for a row to count: n >= 100, t > 3, net > 0 overall and in both halves (costs as above).

| market | key | n | avg R | net avg R | t | 1st half net | 2nd half net |
|---|---|---|---|---|---|---|---|
| HL:xyz:GOLD | wavec | 19 | 0.544 | None | 2.35 | 1.083 | 0.295 |
| HL:xyz:GOLD | m2022 | 61 | 0.345 | None | 2.19 | 0.127 | 0.459 |
| HL:xyz:GOLD | cp_multi_top | 26 | 0.303 | None | 2.14 | 0.429 | 0.156 |
| HL:xyz:GOLD | ma_cross | 221 | 0.22 | None | 2.1 | 0.249 | 0.199 |
| HL:xyz:GOLD | cp_dbl_top | 12 | 0.042 | None | 1.91 | -0.167 | 0.25 |
| HL:xyz:SILVER | wavec | 13 | 0.513 | None | 2.7 | 0.875 | 0.351 |
| HL:xyz:SILVER | ew5 | 15 | 0.167 | None | 2.26 | -1.0 | 0.25 |
| HL:xyz:SILVER | level | 360 | 0.046 | None | 1.78 | 0.066 | 0.03 |
| HL:xyz:SILVER | pa_inside | 28 | 0.208 | None | 1.69 | 0.042 | 0.332 |
| HL:xyz:SILVER | cp_hs | 23 | 0.377 | None | 1.67 | 0.364 | 0.39 |
| HL:xyz:CL | cp_diamond_top | 6 | 0.25 | None | 2.24 | -1.0 | 0.875 |
| HL:xyz:CL | ews_double_three | 12 | -0.167 | None | 1.91 | -0.375 | 0.25 |
| HL:xyz:CL | cp_multi_top | 26 | 0.058 | None | 1.73 | -0.286 | 0.458 |
| HL:xyz:CL | ews_contracting | 5 | 0.0 | None | 1.63 | -0.167 | 0.25 |
| HL:xyz:CL | po3 | 6 | 0.667 | None | 1.58 | 1.5 | 0.25 |
| HL:xyz:BRENTOIL | breaker | 29 | 0.121 | None | 2.4 | 0.154 | 0.094 |
| HL:xyz:BRENTOIL | ote | 56 | 0.112 | None | 1.44 | 0.0 | 0.174 |
| HL:xyz:BRENTOIL | cp_multi_bottom | 24 | 0.489 | None | 1.28 | 0.667 | 0.311 |
| HL:xyz:BRENTOIL | liqline | 222 | 0.188 | None | 1.22 | 0.227 | 0.156 |
| HL:xyz:BRENTOIL | cp_multi_top | 33 | 0.114 | None | 1.21 | -0.423 | 0.463 |
| HL:xyz:EUR | cp_tl_resist | 78 | 0.272 | None | 2.16 | 0.312 | 0.236 |
| HL:xyz:EUR | wavec | 8 | 0.083 | None | 2.05 | 0.25 | -0.083 |
| HL:xyz:EUR | msb_ob | 165 | 0.193 | None | 1.8 | 0.027 | 0.31 |
| HL:xyz:EUR | ews_expanded_flat | 20 | 0.111 | None | 1.55 | 0.223 | 0.0 |
| HL:xyz:EUR | pa_pin | 35 | -0.005 | None | 1.52 | 0.324 | -0.353 |
| HL:xyz:JPY | ews_zigzag | 47 | 0.223 | None | 2.32 | 0.184 | 0.275 |
| HL:xyz:JPY | sma1040 | 6 | 0.548 | None | 2.24 | 1.5 | 0.358 |
| HL:xyz:JPY | ews_contracting | 4 | 0.875 | None | 1.73 | 0.667 | 1.5 |
| HL:xyz:JPY | ob | 139 | 0.1 | None | 1.57 | 0.26 | -0.007 |
| HL:xyz:JPY | cp_tri_desc | 10 | 0.5 | None | 1.5 | 0.5 | 0.5 |
| HL:xyz:GBP | cp_pennant_bull | 13 | 0.721 | None | 2.52 | 1.0 | 0.547 |
| HL:xyz:GBP | cp_channel_dn | 13 | 0.538 | None | 2.31 | 0.25 | 0.591 |
| HL:xyz:GBP | ews_impulse | 8 | 0.562 | None | 2.05 | 0.25 | 0.667 |
| HL:xyz:GBP | cp_diamond_top | 3 | 1.5 | None | 2.0 | 1.5 | 1.5 |
| HL:xyz:GBP | ew_r3_v | 17 | -0.265 | None | 1.73 | 0.389 | -1.0 |
| HL:xyz:SP500 | ews_impulse | 12 | 0.458 | None | 3.32 | 0.875 | 0.25 |
| HL:xyz:SP500 | breaker | 29 | 0.724 | None | 3.02 | 0.731 | 0.719 |
| HL:xyz:SP500 | ews_double_three | 9 | 0.173 | None | 2.35 | 0.18 | 0.169 |
| HL:xyz:SP500 | unicorn | 34 | 0.324 | None | 2.32 | 0.375 | 0.25 |
| HL:xyz:SP500 | cp_multi_bottom | 33 | 0.198 | None | 2.24 | 0.538 | -0.023 |
| HL:xyz:XYZ100 | wavec | 22 | 0.933 | None | 2.2 | 0.893 | 0.967 |
| HL:xyz:XYZ100 | m2022 | 61 | 0.2 | None | 1.79 | 0.146 | 0.235 |
| HL:xyz:XYZ100 | kzs | 5 | 0.5 | None | 1.63 | 0.875 | -1.0 |
| HL:xyz:XYZ100 | ew_r2_d1 | 52 | 0.223 | None | 1.55 | 0.25 | 0.213 |
| HL:xyz:XYZ100 | cp_flag_bull | 39 | 0.317 | None | 1.45 | 0.136 | 0.528 |
| BTC-USDT | ews_double_zigzag | 18 | 0.25 | None | 3.29 | 1.5 | -0.231 |
| BTC-USDT | liqline | 260 | 0.144 | None | 2.24 | 0.071 | 0.202 |
| BTC-USDT | donch | 263 | 0.18 | None | 2.12 | -0.039 | 0.361 |
| BTC-USDT | breaker | 48 | 0.109 | None | 2.1 | -0.123 | 0.362 |
| BTC-USDT | sc_gann | 6 | 0.631 | None | 2.07 | 1.014 | 0.247 |
| ETH-USDT | ohl_open | 263 | 0.121 | None | 2.23 | 0.2 | 0.062 |
| ETH-USDT | vwap | 694 | 0.095 | None | 2.19 | 0.019 | 0.153 |
| ETH-USDT | ew_r2_v | 93 | 0.143 | None | 2.17 | 0.006 | 0.247 |
| ETH-USDT | ema_stack | 463 | 0.111 | None | 2.04 | -0.005 | 0.193 |
| ETH-USDT | ews_triple_combo | 10 | 0.146 | None | 1.95 | 1.241 | -0.583 |
| SOL-USDT | ews_contracting | 4 | 0.875 | None | 3.0 | 0.667 | 1.5 |
| SOL-USDT | cp_pennant_bear | 14 | 0.715 | None | 2.46 | 0.667 | 0.728 |
| SOL-USDT | cp_channel_dn | 40 | 0.432 | None | 2.19 | 0.667 | 0.239 |
| SOL-USDT | zombie | 76 | 0.402 | None | 2.17 | 0.488 | 0.316 |
| SOL-USDT | cp_hs | 31 | 0.246 | None | 2.17 | -0.062 | 0.353 |
