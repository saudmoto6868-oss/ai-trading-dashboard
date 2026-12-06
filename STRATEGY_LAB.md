# Strategy lab - real candles (2026-12-06)

Symbols: HL:xyz:GOLD, HL:xyz:SILVER, HL:xyz:CL, HL:xyz:BRENTOIL, HL:xyz:EUR, HL:xyz:JPY, HL:xyz:GBP, HL:xyz:SP500, HL:xyz:XYZ100, BTC-USDT, ETH-USDT, SOL-USDT · timeframes: 1m, 15m, 1h, 4h, 1d · stop 1.5 ATR, target 1.5R, break-even win rate 40% · avg R has no costs; the net column takes 0.1R per trade off (planning estimate) · n < 30 = not evidence.

## Every detector on its own (all timeframes)

| rank | key | school | n | win % | avg R | net avg R | random win % | random avg R | edge |
|---|---|---|---|---|---|---|---|---|---|
| 1 | turtle55 | Trend (hedge fund) | 74 | 52.7 | 0.512 | 0.412 | 47.3 | 0.314 |  |
| 2 | sma1040 | Trend (hedge fund) | 60 | 56.7 | 0.508 | 0.408 | 43.3 | 0.167 |  |
| 3 | cp_diamond_bottom | Chart patterns | 38 | 52.6 | 0.316 | 0.216 | 44.7 | 0.118 |  |
| 4 | wavec | Elliott wave | 168 | 47.0 | 0.265 | 0.165 | 42.9 | 0.141 |  |
| 5 | ews_double_three | Elliott shapes | 74 | 44.6 | 0.228 | 0.128 | 36.5 | -0.009 |  |
| 6 | ews_triple_combo | Elliott shapes | 76 | 44.7 | 0.214 | 0.114 | 36.8 | 0.017 |  |
| 7 | cp_round_bottom | Chart patterns | 81 | 48.1 | 0.213 | 0.113 | 34.6 | -0.1 |  |
| 8 | wyck | Wyckoff | 167 | 44.3 | 0.191 | 0.091 | 43.1 | 0.164 |  |
| 9 | cp_tl_resist | Chart patterns | 1023 | 44.7 | 0.189 | 0.089 | 41.2 | 0.09 |  |
| 10 | cp_channel_dn | Chart patterns | 357 | 45.9 | 0.186 | 0.086 | 41.2 | 0.063 |  |
| 11 | cp_cup_handle | Chart patterns | 65 | 44.6 | 0.171 | 0.071 | 41.5 | 0.046 |  |
| 12 | ews_contracting | Elliott shapes | 42 | 42.9 | 0.14 | 0.04 | 47.6 | 0.233 |  |
| 13 | ews_leading_diagonal | Elliott shapes | 62 | 43.5 | 0.136 | 0.036 | 35.5 | -0.062 |  |
| 14 | cp_hs | Chart patterns | 319 | 43.6 | 0.121 | 0.021 | 41.7 | 0.078 |  |
| 15 | cp_bump_top | Chart patterns | 170 | 42.9 | 0.111 | 0.011 | 38.2 | -0.008 |  |
| 16 | cp_pennant_bull | Chart patterns | 269 | 42.4 | 0.109 | 0.009 | 36.4 | -0.044 |  |
| 17 | cp_tri_desc | Chart patterns | 139 | 41.7 | 0.097 | -0.003 | 45.3 | 0.157 |  |
| 18 | sess_amd | Time (sessions) | 567 | 42.7 | 0.091 | -0.009 | 44.6 | 0.129 |  |
| 19 | harm_abcd | Harmonic: AB=CD | 100 | 40.0 | 0.07 | -0.03 | 35.0 | -0.043 |  |
| 20 | ews_expanded_flat | Elliott shapes | 386 | 40.2 | 0.064 | -0.036 | 42.7 | 0.138 |  |
| 21 | po3 | Time (sessions) | 116 | 41.4 | 0.064 | -0.036 | 34.5 | -0.108 |  |
| 22 | ote | Fibonacci | 799 | 40.3 | 0.056 | -0.044 | 38.8 | 0.013 |  |
| 23 | ews_running_flat | Elliott shapes | 577 | 39.0 | 0.052 | -0.048 | 36.6 | -0.003 |  |
| 24 | ew_r2_d1 | Elliott wave | 556 | 38.3 | 0.048 | -0.052 | 36.7 | 0.01 |  |
| 25 | pa_star | Price action | 42 | 38.1 | 0.043 | -0.057 | 45.2 | 0.185 |  |
| 26 | abc | Elliott wave | 110 | 38.2 | 0.043 | -0.057 | 40.0 | 0.076 |  |
| 27 | m2022 | SMC / ICT | 644 | 39.1 | 0.036 | -0.064 | 41.1 | 0.104 |  |
| 28 | ob | SMC / ICT | 1711 | 39.3 | 0.034 | -0.066 | 40.4 | 0.061 |  |
| 29 | fvg | SMC / ICT | 3127 | 39.0 | 0.028 | -0.072 | 39.9 | 0.047 |  |
| 30 | fib | Fibonacci | 2352 | 39.0 | 0.027 | -0.073 | 38.1 | 0.009 |  |
| 31 | ews_double_combo | Elliott shapes | 220 | 39.1 | 0.027 | -0.073 | 40.0 | 0.031 |  |
| 32 | judas | Time (sessions) | 2782 | 39.7 | 0.025 | -0.075 | 39.5 | 0.021 |  |
| 33 | pa_pin | Price action | 292 | 38.7 | 0.025 | -0.075 | 41.4 | 0.092 |  |
| 34 | msb_ob | SMC / ICT | 1953 | 38.8 | 0.02 | -0.08 | 39.5 | 0.047 |  |
| 35 | vwap | Trend (MA) | 7392 | 38.8 | 0.017 | -0.083 | 38.9 | 0.023 |  |
| 36 | ew3 | Elliott wave | 952 | 39.8 | 0.016 | -0.084 | 42.3 | 0.081 |  |
| 37 | cp_flag_bull | Chart patterns | 522 | 38.1 | 0.015 | -0.085 | 37.9 | 0.005 |  |
| 38 | harm_vol_abcd | Harmonic: Abcd (vol swings) | 95 | 36.8 | 0.015 | -0.085 | 32.6 | -0.07 |  |
| 39 | ew_r3_d2 | Elliott wave | 136 | 36.8 | 0.009 | -0.091 | 39.7 | 0.087 |  |
| 40 | cp_ihs | Chart patterns | 335 | 39.1 | 0.008 | -0.092 | 43.3 | 0.129 |  |
| 41 | ohl_open | Levels / breakouts | 3093 | 38.4 | 0.005 | -0.095 | 38.5 | 0.012 |  |
| 42 | cp_island_bottom | Chart patterns | 315 | 40.0 | 0.005 | -0.095 | 41.9 | 0.065 |  |
| 43 | cp_multi_top | Chart patterns | 425 | 39.1 | 0.005 | -0.095 | 37.6 | -0.011 |  |
| 44 | pa_inside | Price action | 354 | 39.3 | 0.003 | -0.097 | 40.1 | 0.042 |  |
| 45 | ema_stack | Trend (MA) | 4960 | 38.3 | 0.002 | -0.098 | 39.1 | 0.029 |  |
| 46 | donch | Trend (hedge fund) | 2684 | 38.4 | 0.002 | -0.098 | 39.9 | 0.044 |  |
| 47 | cp_flag_bear | Chart patterns | 432 | 38.2 | 0.001 | -0.099 | 37.5 | -0.036 |  |
| 48 | breakout | Levels / breakouts | 1034 | 38.9 | 0.001 | -0.099 | 40.6 | 0.052 |  |
| 49 | cisd | SMC / ICT | 1018 | 38.5 | -0.0 | -0.1 | 38.2 | -0.001 |  |
| 50 | cp_multi_bottom | Chart patterns | 365 | 38.4 | -0.001 | -0.101 | 40.0 | 0.042 |  |
| 51 | rsi_div | Momentum / divergence | 1180 | 36.8 | -0.002 | -0.102 | 35.3 | -0.041 |  |
| 52 | ews_impulse | Elliott shapes | 164 | 36.0 | -0.003 | -0.103 | 42.1 | 0.12 |  |
| 53 | ew_r3_d1 | Elliott wave | 261 | 36.0 | -0.003 | -0.103 | 37.9 | 0.052 |  |
| 54 | macd_div | Momentum / divergence | 1375 | 37.1 | -0.01 | -0.11 | 36.1 | -0.032 |  |
| 55 | cp_wedge_up | Chart patterns | 357 | 36.7 | -0.012 | -0.112 | 37.8 | -0.0 |  |
| 56 | cp_diamond_top | Chart patterns | 38 | 39.5 | -0.013 | -0.113 | 42.1 | 0.053 |  |
| 57 | ews_zigzag | Elliott shapes | 792 | 36.0 | -0.014 | -0.114 | 36.7 | -0.011 |  |
| 58 | liqline | Liquidity | 2657 | 37.7 | -0.016 | -0.116 | 39.1 | 0.027 |  |
| 59 | dbl | Chart patterns (range) | 637 | 38.0 | -0.017 | -0.117 | 38.0 | -0.006 |  |
| 60 | tlbreak | Levels / breakouts | 2149 | 37.5 | -0.019 | -0.119 | 39.1 | 0.024 |  |
| 61 | zombie | Liquidity | 895 | 37.9 | -0.021 | -0.121 | 37.8 | -0.008 |  |
| 62 | cp_island_top | Chart patterns | 297 | 38.0 | -0.025 | -0.125 | 36.4 | -0.061 |  |
| 63 | ma_cross | Trend (MA) | 2833 | 37.1 | -0.026 | -0.126 | 40.1 | 0.048 |  |
| 64 | ew_r2_v | Elliott wave | 842 | 35.3 | -0.028 | -0.128 | 36.6 | -0.004 |  |
| 65 | ew5 | Elliott wave | 203 | 36.9 | -0.03 | -0.13 | 37.4 | 0.037 |  |
| 66 | level | Levels / breakouts | 4996 | 37.1 | -0.033 | -0.133 | 40.2 | 0.043 |  |
| 67 | ew_r2_d2 | Elliott wave | 324 | 34.3 | -0.035 | -0.135 | 38.0 | 0.036 |  |
| 68 | cp_channel_up | Chart patterns | 353 | 37.1 | -0.036 | -0.136 | 37.4 | 0.002 |  |
| 69 | sc_elliott | School call: Elliott | 741 | 36.8 | -0.038 | -0.138 | 40.1 | 0.043 |  |
| 70 | orb | Time (sessions) | 164 | 37.8 | -0.046 | -0.146 | 42.7 | 0.076 |  |
| 71 | cp_tri_asc | Chart patterns | 144 | 35.4 | -0.049 | -0.149 | 37.5 | 0.016 |  |
| 72 | sweep | Liquidity | 3608 | 35.6 | -0.055 | -0.155 | 39.9 | 0.048 |  |
| 73 | ohl_break | Levels / breakouts | 827 | 36.8 | -0.056 | -0.156 | 42.1 | 0.086 |  |
| 74 | smt | Intermarket (SMT) | 1655 | 35.6 | -0.058 | -0.158 | 37.2 | -0.015 |  |
| 75 | ew_r3_v | Elliott wave | 351 | 34.8 | -0.061 | -0.161 | 43.0 | 0.153 |  |
| 76 | unicorn | SMC / ICT | 438 | 35.6 | -0.069 | -0.169 | 40.0 | 0.073 |  |
| 77 | cp_bump_bottom | Chart patterns | 178 | 36.0 | -0.07 | -0.17 | 43.8 | 0.135 |  |
| 78 | cp_tl_support | Chart patterns | 1021 | 35.3 | -0.072 | -0.172 | 40.0 | 0.041 |  |
| 79 | ews_regular_flat | Elliott shapes | 67 | 35.8 | -0.073 | -0.173 | 31.3 | -0.173 |  |
| 80 | crt | Liquidity | 938 | 34.3 | -0.076 | -0.176 | 40.1 | 0.077 |  |
| 81 | breaker | SMC / ICT | 397 | 34.5 | -0.089 | -0.189 | 37.5 | -0.016 |  |
| 82 | pa_engulf | Price action | 280 | 35.7 | -0.09 | -0.19 | 40.4 | 0.041 |  |
| 83 | cp_dbl_top | Chart patterns | 76 | 34.2 | -0.109 | -0.209 | 35.5 | -0.045 |  |
| 84 | harm_abcd_tight | Harmonic: AB=CD | 33 | 33.3 | -0.118 | -0.218 | 36.4 | -0.042 |  |
| 85 | cp_pennant_bear | Chart patterns | 263 | 33.1 | -0.121 | -0.221 | 35.7 | -0.051 |  |
| 86 | sc_gann | School call: Gann | 115 | 33.0 | -0.128 | -0.228 | 27.8 | -0.218 |  |
| 87 | sc_candles | School call: Candles | 1595 | 32.5 | -0.134 | -0.234 | 38.4 | 0.024 |  |
| 88 | kzs | Time (sessions) | 45 | 33.3 | -0.167 | -0.267 | 40.0 | 0.043 |  |
| 89 | ews_double_zigzag | Elliott shapes | 130 | 30.8 | -0.176 | -0.276 | 39.2 | 0.032 |  |
| 90 | cp_dbl_bottom | Chart patterns | 76 | 31.6 | -0.186 | -0.286 | 32.9 | -0.141 |  |
| 91 | cp_wedge_dn | Chart patterns | 291 | 29.2 | -0.243 | -0.343 | 38.8 | 0.001 |  |
| 92 | ews_ending_diagonal | Elliott shapes | 48 | 29.2 | -0.261 | -0.361 | 45.8 | 0.179 |  |
| 93 | harm_crab_tight | Harmonic: Crab | 2 | 100.0 | 1.5 | 1.4 | 50.0 | 0.25 |  |
| 94 | harm_gartley_tight | Harmonic: Gartley | 1 | 100.0 | 1.5 | 1.4 | 100.0 | 1.5 |  |
| 95 | harm_butterfly_tight | Harmonic: Butterfly | 3 | 100.0 | 1.5 | 1.4 | 66.7 | 0.667 |  |
| 96 | harm_vol_butterfly_tight | Harmonic: Butterfly (vol swings) | 1 | 100.0 | 1.5 | 1.4 | 100.0 | 1.5 |  |
| 97 | harm_vol_fiveo_tight | Harmonic: Fiveo (vol swings) | 2 | 50.0 | 1.005 | 0.905 | 50.0 | 1.005 |  |
| 98 | harm_crab | Harmonic: Crab | 5 | 80.0 | 1.0 | 0.9 | 60.0 | 0.5 |  |
| 99 | harm_vol_fiveo | Harmonic: Fiveo (vol swings) | 5 | 60.0 | 0.88 | 0.78 | 40.0 | 0.302 |  |
| 100 | harm_cypher_tight | Harmonic: Cypher | 4 | 75.0 | 0.875 | 0.775 | 50.0 | 0.25 |  |
| 101 | harm_vol_gartley | Harmonic: Gartley (vol swings) | 7 | 71.4 | 0.786 | 0.686 | 57.1 | 0.429 |  |
| 102 | harm_bat_tight | Harmonic: Bat | 3 | 66.7 | 0.667 | 0.567 | 33.3 | -0.167 |  |
| 103 | harm_cypher | Harmonic: Cypher | 11 | 63.6 | 0.591 | 0.491 | 45.5 | 0.136 |  |
| 104 | ews_expanding | Elliott shapes | 16 | 56.2 | 0.406 | 0.306 | 31.2 | -0.219 |  |
| 105 | harm_vol_butterfly | Harmonic: Butterfly (vol swings) | 12 | 41.7 | 0.397 | 0.297 | 50.0 | 0.443 |  |
| 106 | harm_vol_cypher | Harmonic: Cypher (vol swings) | 12 | 50.0 | 0.25 | 0.15 | 50.0 | 0.28 |  |
| 107 | harm_gartley | Harmonic: Gartley | 10 | 50.0 | 0.25 | 0.15 | 30.0 | -0.25 |  |
| 108 | harm_butterfly | Harmonic: Butterfly | 14 | 42.9 | 0.249 | 0.149 | 35.7 | -0.069 |  |
| 109 | harm_vol_shark | Harmonic: Shark (vol swings) | 18 | 44.4 | 0.159 | 0.059 | 44.4 | 0.159 |  |
| 110 | harm_shark | Harmonic: Shark | 16 | 43.8 | 0.147 | 0.047 | 68.8 | 0.772 |  |
| 111 | harm_bat | Harmonic: Bat | 7 | 42.9 | 0.071 | -0.029 | 42.9 | 0.071 |  |
| 112 | harm_vol_threedrives | Harmonic: Threedrives (vol swings) | 14 | 35.7 | -0.04 | -0.14 | 57.1 | 0.496 |  |
| 113 | rect | Chart patterns (range) | 29 | 37.9 | -0.052 | -0.152 | 48.3 | 0.207 |  |
| 114 | ews_triple_zigzag | Elliott shapes | 22 | 36.4 | -0.091 | -0.191 | 27.3 | -0.318 |  |
| 115 | harm_vol_deepcrab | Harmonic: Deepcrab (vol swings) | 6 | 33.3 | -0.167 | -0.267 | 0.0 | -1.0 |  |
| 116 | harm_vol_abcd_tight | Harmonic: Abcd (vol swings) | 27 | 25.9 | -0.236 | -0.336 | 22.2 | -0.329 |  |
| 117 | harm_fiveo_tight | Harmonic: 5-0 | 2 | 0.0 | -0.245 | -0.345 | 50.0 | 1.005 |  |
| 118 | harm_vol_shark_tight | Harmonic: Shark (vol swings) | 10 | 30.0 | -0.25 | -0.35 | 50.0 | 0.25 |  |
| 119 | harm_shark_tight | Harmonic: Shark | 7 | 28.6 | -0.286 | -0.386 | 71.4 | 0.786 |  |
| 120 | harm_threedrives | Harmonic: Three Drives | 5 | 20.0 | -0.312 | -0.412 | 80.0 | 1.188 |  |
| 121 | harm_vol_crab | Harmonic: Crab (vol swings) | 4 | 25.0 | -0.375 | -0.475 | 0.0 | -1.0 |  |
| 122 | ews_triple_three | Elliott shapes | 4 | 25.0 | -0.375 | -0.475 | 75.0 | 1.164 |  |
| 123 | harm_vol_bat | Harmonic: Bat (vol swings) | 6 | 16.7 | -0.583 | -0.683 | 33.3 | 0.156 |  |
| 124 | harm_vol_threedrives_tight | Harmonic: Threedrives (vol swings) | 9 | 11.1 | -0.618 | -0.718 | 44.4 | 0.216 |  |
| 125 | harm_fiveo | Harmonic: 5-0 | 7 | 0.0 | -0.728 | -0.828 | 14.3 | -0.427 |  |
| 126 | harm_threedrives_tight | Harmonic: Three Drives | 4 | 0.0 | -0.765 | -0.865 | 75.0 | 1.11 |  |
| 127 | harm_vol_altbat | Harmonic: Altbat (vol swings) | 2 | 0.0 | -1.0 | -1.1 | 0.0 | -1.0 |  |
| 128 | harm_vol_altbat_tight | Harmonic: Altbat (vol swings) | 1 | 0.0 | -1.0 | -1.1 | 0.0 | -1.0 |  |
| 129 | harm_vol_crab_tight | Harmonic: Crab (vol swings) | 1 | 0.0 | -1.0 | -1.1 | 0.0 | -1.0 |  |
| 130 | harm_vol_cypher_tight | Harmonic: Cypher (vol swings) | 2 | 0.0 | -1.0 | -1.1 | 100.0 | 1.5 |  |
| 131 | harm_vol_bat_tight | Harmonic: Bat (vol swings) | 2 | 0.0 | -1.0 | -1.1 | 50.0 | 0.25 |  |

## Stop study: where should the stop sit? (same entries, target fixed at 2.25 ATR, results in ATR, cost 0.15 ATR)

| group | stop | n | target hit % | stopped % | avg ATR | net ATR | mirror avg ATR | t (net vs 0) |
|---|---|---|---|---|---|---|---|---|
| all | 1.0 ATR | 77777 | 30.7 | 67.2 | 0.03 | -0.12 | 0.051 | -22.40 |
| all | 1.5 ATR | 77777 | 38.0 | 57.9 | -0.003 | -0.153 | 0.021 | -23.60 |
| all | 2.0 ATR | 77777 | 43.6 | 50.0 | -0.014 | -0.164 | 0.013 | -22.22 |
| all | 2.5 ATR | 77777 | 47.3 | 43.8 | -0.04 | -0.19 | -0.008 | -23.26 |
| all | 3.0 ATR | 77777 | 50.0 | 38.9 | -0.075 | -0.225 | -0.026 | -25.33 |
| 1m | 1.0 ATR | 14309 | 32.1 | 66.8 | 0.056 | -0.094 | 0.165 | -7.40 |
| 1m | 1.5 ATR | 14309 | 39.3 | 59.2 | -0.004 | -0.154 | 0.101 | -10.09 |
| 1m | 2.0 ATR | 14309 | 44.7 | 52.8 | -0.052 | -0.202 | 0.067 | -11.51 |
| 1m | 2.5 ATR | 14309 | 48.2 | 48.3 | -0.127 | -0.277 | 0.029 | -14.18 |
| 1m | 3.0 ATR | 14309 | 50.6 | 44.4 | -0.208 | -0.358 | -0.015 | -16.69 |
| 15m | 1.0 ATR | 21547 | 31.3 | 67.7 | 0.034 | -0.116 | 0.05 | -11.28 |
| 15m | 1.5 ATR | 21547 | 39.3 | 58.9 | 0.009 | -0.141 | 0.026 | -11.37 |
| 15m | 2.0 ATR | 21547 | 45.5 | 51.3 | 0.002 | -0.148 | 0.012 | -10.37 |
| 15m | 2.5 ATR | 21547 | 49.5 | 45.8 | -0.036 | -0.186 | -0.009 | -11.76 |
| 15m | 3.0 ATR | 21547 | 52.6 | 41.1 | -0.071 | -0.221 | -0.019 | -12.77 |
| 1h | 1.0 ATR | 21093 | 30.0 | 67.2 | 0.016 | -0.134 | 0.018 | -13.14 |
| 1h | 1.5 ATR | 21093 | 37.6 | 57.4 | -0.006 | -0.156 | -0.001 | -12.64 |
| 1h | 2.0 ATR | 21093 | 43.5 | 49.5 | -0.011 | -0.161 | 0.015 | -11.38 |
| 1h | 2.5 ATR | 21093 | 47.6 | 43.7 | -0.034 | -0.184 | -0.008 | -11.73 |
| 1h | 3.0 ATR | 21093 | 50.3 | 39.4 | -0.082 | -0.232 | -0.029 | -13.53 |
| 4h | 1.0 ATR | 16158 | 29.3 | 68.1 | -0.008 | -0.158 | 0.02 | -13.63 |
| 4h | 1.5 ATR | 16158 | 36.2 | 58.3 | -0.043 | -0.193 | 0.008 | -13.74 |
| 4h | 2.0 ATR | 16158 | 41.1 | 49.5 | -0.054 | -0.204 | 0.001 | -12.74 |
| 4h | 2.5 ATR | 16158 | 44.9 | 40.9 | -0.027 | -0.177 | 0.004 | -10.10 |
| 4h | 3.0 ATR | 16158 | 47.4 | 33.9 | -0.007 | -0.157 | 0.004 | -8.40 |
| 1d | 1.0 ATR | 4670 | 31.6 | 62.3 | 0.125 | -0.025 | -0.029 | -1.14 |
| 1d | 1.5 ATR | 4670 | 36.4 | 50.7 | 0.104 | -0.046 | -0.097 | -1.78 |
| 1d | 2.0 ATR | 4670 | 40.3 | 39.9 | 0.146 | -0.004 | -0.111 | -0.16 |
| 1d | 2.5 ATR | 4670 | 42.1 | 31.8 | 0.134 | -0.016 | -0.157 | -0.54 |
| 1d | 3.0 ATR | 4670 | 43.3 | 26.7 | 0.104 | -0.046 | -0.188 | -1.41 |

| group | question | n | value |
|---|---|---|---|
| all | stopped at 1.5 ATR, target reached later | 56971 | 31.3 % reached it later (mirror direction 31.9 %); 73.2 % of all trades were stopped |
| all | MAE of trades that reached the target (ATR) | 47898 | p50 1.0 · p75 2.33 · p90 4.6 |
| 1m | stopped at 1.5 ATR, target reached later | 11142 | 32.6 % reached it later (mirror direction 35.0 %); 77.9 % of all trades were stopped |
| 1m | MAE of trades that reached the target (ATR) | 9386 | p50 1.04 · p75 2.67 · p90 5.74 |
| 15m | stopped at 1.5 ATR, target reached later | 16699 | 35.9 % reached it later (mirror direction 36.5 %); 77.5 % of all trades were stopped |
| 15m | MAE of trades that reached the target (ATR) | 14565 | p50 1.16 · p75 2.69 · p90 5.4 |
| 1h | stopped at 1.5 ATR, target reached later | 15609 | 33.0 % reached it later (mirror direction 34.9 %); 74.0 % of all trades were stopped |
| 1h | MAE of trades that reached the target (ATR) | 13209 | p50 1.06 · p75 2.41 · p90 4.49 |
| 4h | stopped at 1.5 ATR, target reached later | 10930 | 24.7 % reached it later (mirror direction 22.6 %); 67.6 % of all trades were stopped |
| 4h | MAE of trades that reached the target (ATR) | 8646 | p50 0.89 · p75 1.89 · p90 3.22 |
| 1d | stopped at 1.5 ATR, target reached later | 2591 | 14.2 % reached it later (mirror direction 12.0 %); 55.5 % of all trades were stopped |
| 1d | MAE of trades that reached the target (ATR) | 2092 | p50 0.59 · p75 1.21 · p90 2.0 |

Reading: a stop that is never reached only helps if the AVERAGE (net ATR) goes up, not just the target-hit share; compare with the mirror column (the opposite direction on the same bars).


## Pre-registered tests (signals after the freeze date only; docs/PREREG_2026-11-01.md)

| hypothesis | n | win % | avg R | net avg R | t vs random | net 1st half (n) | net 2nd half (n) | PASS |
|---|---|---|---|---|---|---|---|---|
| H1 sess_amd + loc | 157 | 42.0 | 0.078 | -0.022 | -0.60 | -0.053 (78) | 0.008 (79) |  |
| H2 ohl_open + Late 20-24 | 366 | 38.0 | -0.03 | -0.13 | +0.62 | -0.126 (183) | -0.133 (183) |  |

Gate: n >= 100, t > 3.0, net > 0 overall and in both time halves. Under n = 100 it is not evidence, whatever the numbers say.


## Schools of analysis (all their detectors pooled)

| rank | school | n | avg R |
|---|---|---|---|
| 1 | Harmonic: Crab | 7 | 1.143 |
| 2 | Harmonic: Fiveo (vol swings) | 7 | 0.916 |
| 3 | Harmonic: Gartley (vol swings) | 7 | 0.786 |
| 4 | Harmonic: Cypher | 15 | 0.667 |
| 5 | Harmonic: Butterfly (vol swings) | 13 | 0.482 |
| 6 | Harmonic: Butterfly | 17 | 0.47 |
| 7 | Harmonic: Gartley | 11 | 0.364 |
| 8 | Harmonic: Bat | 10 | 0.25 |
| 9 | Wyckoff | 167 | 0.191 |
| 10 | Harmonic: Cypher (vol swings) | 14 | 0.071 |
| 11 | Fibonacci | 3151 | 0.034 |
| 12 | Time (sessions) | 3674 | 0.031 |
| 13 | Trend (hedge fund) | 2818 | 0.026 |
| 14 | Harmonic: AB=CD | 133 | 0.023 |
| 15 | Elliott shapes | 2680 | 0.022 |
| 16 | Chart patterns | 7949 | 0.022 |
| 17 | SMC / ICT | 9288 | 0.015 |
| 18 | Harmonic: Shark | 23 | 0.015 |
| 19 | Harmonic: Shark (vol swings) | 28 | 0.013 |
| 20 | Elliott wave | 3903 | 0.007 |
| 21 | Trend (MA) | 15185 | 0.004 |
| 22 | Momentum / divergence | 2555 | -0.006 |
| 23 | Price action | 968 | -0.016 |
| 24 | Chart patterns (range) | 666 | -0.019 |
| 25 | Levels / breakouts | 12099 | -0.019 |
| 26 | School call: Elliott | 741 | -0.038 |
| 27 | Harmonic: Abcd (vol swings) | 122 | -0.041 |
| 28 | Liquidity | 8098 | -0.041 |
| 29 | Intermarket (SMT) | 1655 | -0.058 |
| 30 | School call: Gann | 115 | -0.128 |
| 31 | School call: Candles | 1595 | -0.134 |
| 32 | Harmonic: Deepcrab (vol swings) | 6 | -0.167 |
| 33 | Harmonic: Threedrives (vol swings) | 23 | -0.266 |
| 34 | Harmonic: Crab (vol swings) | 5 | -0.5 |
| 35 | Harmonic: Three Drives | 9 | -0.513 |
| 36 | Harmonic: 5-0 | 9 | -0.621 |
| 37 | Harmonic: Bat (vol swings) | 8 | -0.687 |
| 38 | Harmonic: Altbat (vol swings) | 3 | -1.0 |

## Best timeframe per detector (n >= 30)

| key | tf | n | win % | avg R | net avg R |
|---|---|---|---|---|---|
| abc | 15m | 32 | 43.8 | 0.094 | -0.006 |
| breaker | 1m | 59 | 45.8 | 0.152 | 0.052 |
| breakout | 1d | 67 | 52.2 | 0.399 | 0.299 |
| cisd | 1d | 55 | 38.2 | 0.095 | -0.005 |
| cp_bump_bottom | 15m | 46 | 45.7 | 0.172 | 0.072 |
| cp_bump_top | 15m | 56 | 50.0 | 0.25 | 0.15 |
| cp_channel_dn | 15m | 89 | 57.3 | 0.443 | 0.343 |
| cp_channel_up | 1m | 61 | 47.5 | 0.189 | 0.089 |
| cp_flag_bear | 1h | 111 | 44.1 | 0.167 | 0.067 |
| cp_flag_bull | 15m | 144 | 47.9 | 0.23 | 0.13 |
| cp_hs | 1h | 83 | 49.4 | 0.266 | 0.166 |
| cp_ihs | 1m | 46 | 52.2 | 0.399 | 0.299 |
| cp_island_bottom | 1m | 158 | 41.8 | 0.054 | -0.046 |
| cp_island_top | 1m | 136 | 39.7 | 0.015 | -0.085 |
| cp_multi_bottom | 4h | 83 | 41.0 | 0.082 | -0.018 |
| cp_multi_top | 1h | 129 | 44.2 | 0.145 | 0.045 |
| cp_pennant_bear | 1h | 94 | 36.2 | -0.018 | -0.118 |
| cp_pennant_bull | 1m | 63 | 57.1 | 0.442 | 0.342 |
| cp_tl_resist | 1d | 71 | 40.8 | 0.274 | 0.174 |
| cp_tl_support | 1m | 176 | 47.7 | 0.211 | 0.111 |
| cp_tri_asc | 1h | 37 | 35.1 | 0.002 | -0.098 |
| cp_tri_desc | 15m | 39 | 53.8 | 0.404 | 0.304 |
| cp_wedge_dn | 1m | 35 | 40.0 | 0.0 | -0.1 |
| cp_wedge_up | 4h | 87 | 41.4 | 0.106 | 0.006 |
| crt | 15m | 356 | 39.0 | 0.011 | -0.089 |
| dbl | 1d | 40 | 42.5 | 0.181 | 0.081 |
| donch | 1d | 164 | 40.9 | 0.191 | 0.091 |
| ema_stack | 1d | 296 | 39.2 | 0.16 | 0.06 |
| ew3 | 1h | 248 | 44.0 | 0.126 | 0.026 |
| ew5 | 1h | 45 | 40.0 | 0.074 | -0.026 |
| ew_r2_d1 | 1h | 173 | 49.7 | 0.296 | 0.196 |
| ew_r2_d2 | 1h | 72 | 43.1 | 0.117 | 0.017 |
| ew_r2_v | 1m | 94 | 38.3 | -0.009 | -0.109 |
| ew_r3_d1 | 15m | 53 | 47.2 | 0.208 | 0.108 |
| ew_r3_d2 | 1h | 45 | 31.1 | -0.082 | -0.182 |
| ew_r3_v | 1d | 30 | 40.0 | 0.198 | 0.098 |
| ews_double_combo | 1h | 51 | 47.1 | 0.298 | 0.198 |
| ews_double_zigzag | 15m | 38 | 31.6 | -0.153 | -0.253 |
| ews_expanded_flat | 1h | 101 | 47.5 | 0.215 | 0.115 |
| ews_impulse | 4h | 35 | 42.9 | 0.133 | 0.033 |
| ews_running_flat | 15m | 145 | 44.8 | 0.174 | 0.074 |
| ews_triple_combo | 4h | 30 | 40.0 | 0.065 | -0.035 |
| ews_zigzag | 4h | 196 | 42.3 | 0.165 | 0.065 |
| fib | 15m | 676 | 41.6 | 0.066 | -0.034 |
| fvg | 1m | 941 | 41.2 | 0.054 | -0.046 |
| harm_abcd | 1h | 32 | 46.9 | 0.172 | 0.072 |
| harm_vol_abcd | 1h | 30 | 40.0 | 0.065 | -0.035 |
| judas | 1h | 709 | 39.6 | 0.048 | -0.052 |
| level | 15m | 1499 | 38.0 | -0.021 | -0.121 |
| liqline | 1d | 141 | 44.7 | 0.357 | 0.257 |
| m2022 | 1d | 89 | 51.7 | 0.457 | 0.357 |
| ma_cross | 1d | 137 | 45.3 | 0.323 | 0.223 |
| macd_div | 1d | 75 | 44.0 | 0.287 | 0.187 |
| msb_ob | 1m | 400 | 49.8 | 0.268 | 0.168 |
| ob | 1m | 383 | 48.0 | 0.225 | 0.125 |
| ohl_break | 1d | 58 | 44.8 | 0.259 | 0.159 |
| ohl_open | 1d | 148 | 37.8 | 0.112 | 0.012 |
| orb | 15m | 159 | 39.0 | -0.016 | -0.116 |
| ote | 15m | 229 | 46.3 | 0.173 | 0.073 |
| pa_engulf | 15m | 69 | 42.0 | 0.071 | -0.029 |
| pa_inside | 15m | 97 | 48.5 | 0.211 | 0.111 |
| pa_pin | 15m | 81 | 48.1 | 0.204 | 0.104 |
| po3 | 15m | 55 | 47.3 | 0.211 | 0.111 |
| rsi_div | 15m | 317 | 40.1 | 0.031 | -0.069 |
| sc_candles | 15m | 442 | 36.7 | -0.052 | -0.152 |
| sc_elliott | 15m | 202 | 41.6 | 0.04 | -0.06 |
| sc_gann | 15m | 45 | 37.8 | -0.009 | -0.109 |
| sess_amd | 1m | 87 | 46.0 | 0.149 | 0.049 |
| sma1040 | 1d | 60 | 56.7 | 0.508 | 0.408 |
| smt | 1h | 408 | 37.3 | 0.012 | -0.088 |
| sweep | 1m | 454 | 39.9 | 0.006 | -0.094 |
| tlbreak | 1d | 157 | 42.7 | 0.154 | 0.054 |
| turtle55 | 1d | 74 | 52.7 | 0.512 | 0.412 |
| unicorn | 1m | 59 | 47.5 | 0.186 | 0.086 |
| vwap | 15m | 2006 | 41.2 | 0.062 | -0.038 |
| wavec | 1h | 53 | 50.9 | 0.396 | 0.296 |
| wyck | 4h | 48 | 52.1 | 0.396 | 0.296 |
| zombie | 1d | 43 | 55.8 | 0.496 | 0.396 |

## Long vs short

| key | long n | long avg R | short n | short avg R |
|---|---|---|---|---|
| *ALL* | 0 | None | 0 | None |
| abc | 52 | -0.043 | 58 | 0.12 |
| breaker | 200 | -0.227 | 197 | 0.052 |
| breakout | 506 | -0.05 | 528 | 0.05 |
| cisd | 529 | -0.035 | 489 | 0.038 |
| cp_bump_bottom | 178 | -0.07 | 0 | None |
| cp_bump_top | 0 | None | 170 | 0.111 |
| cp_channel_dn | 0 | None | 357 | 0.186 |
| cp_channel_up | 353 | -0.036 | 0 | None |
| cp_cup_handle | 65 | 0.171 | 0 | None |
| cp_dbl_bottom | 76 | -0.186 | 0 | None |
| cp_dbl_top | 0 | None | 76 | -0.109 |
| cp_diamond_bottom | 38 | 0.316 | 0 | None |
| cp_diamond_top | 0 | None | 38 | -0.013 |
| cp_flag_bear | 0 | None | 432 | 0.001 |
| cp_flag_bull | 522 | 0.015 | 0 | None |
| cp_hs | 0 | None | 319 | 0.121 |
| cp_ihs | 335 | 0.008 | 0 | None |
| cp_island_bottom | 315 | 0.005 | 0 | None |
| cp_island_top | 0 | None | 297 | -0.025 |
| cp_multi_bottom | 365 | -0.001 | 0 | None |
| cp_multi_top | 0 | None | 425 | 0.005 |
| cp_pennant_bear | 0 | None | 263 | -0.121 |
| cp_pennant_bull | 269 | 0.109 | 0 | None |
| cp_round_bottom | 81 | 0.213 | 0 | None |
| cp_tl_resist | 0 | None | 1023 | 0.189 |
| cp_tl_support | 1021 | -0.072 | 0 | None |
| cp_tri_asc | 144 | -0.049 | 0 | None |
| cp_tri_desc | 0 | None | 139 | 0.097 |
| cp_wedge_dn | 291 | -0.243 | 0 | None |
| cp_wedge_up | 0 | None | 357 | -0.012 |
| crt | 479 | -0.108 | 459 | -0.043 |
| dbl | 303 | 0.028 | 334 | -0.058 |
| donch | 1248 | -0.134 | 1436 | 0.12 |
| ema_stack | 2408 | -0.069 | 2552 | 0.069 |
| ew3 | 474 | -0.089 | 478 | 0.12 |
| ew5 | 86 | -0.175 | 117 | 0.077 |
| ew_r2_d1 | 212 | -0.079 | 344 | 0.126 |
| ew_r2_d2 | 139 | -0.23 | 185 | 0.111 |
| ew_r2_v | 396 | -0.086 | 446 | 0.023 |
| ew_r3_d1 | 114 | -0.07 | 147 | 0.049 |
| ew_r3_d2 | 46 | -0.204 | 90 | 0.117 |
| ew_r3_v | 162 | -0.19 | 189 | 0.05 |
| ews_contracting | 28 | 0.084 | 14 | 0.25 |
| ews_double_combo | 103 | 0.097 | 117 | -0.035 |
| ews_double_three | 34 | 0.051 | 40 | 0.379 |
| ews_double_zigzag | 67 | -0.344 | 63 | 0.002 |
| ews_ending_diagonal | 27 | -0.352 | 21 | -0.144 |
| ews_expanded_flat | 195 | 0.059 | 191 | 0.068 |
| ews_expanding | 5 | 0.0 | 11 | 0.591 |
| ews_impulse | 98 | -0.049 | 66 | 0.065 |
| ews_leading_diagonal | 33 | 0.262 | 29 | -0.008 |
| ews_regular_flat | 28 | -0.136 | 39 | -0.029 |
| ews_running_flat | 280 | 0.021 | 297 | 0.081 |
| ews_triple_combo | 33 | 0.147 | 43 | 0.266 |
| ews_triple_three | 0 | None | 4 | -0.375 |
| ews_triple_zigzag | 11 | 0.136 | 11 | -0.318 |
| ews_zigzag | 415 | -0.013 | 377 | -0.015 |
| fib | 1139 | -0.035 | 1213 | 0.085 |
| fvg | 1757 | -0.018 | 1370 | 0.086 |
| harm_abcd | 48 | 0.024 | 52 | 0.113 |
| harm_abcd_tight | 13 | -0.107 | 20 | -0.125 |
| harm_bat | 6 | -0.167 | 1 | 1.5 |
| harm_bat_tight | 2 | 0.25 | 1 | 1.5 |
| harm_butterfly | 9 | 0.11 | 5 | 0.5 |
| harm_butterfly_tight | 2 | 1.5 | 1 | 1.5 |
| harm_crab | 4 | 0.875 | 1 | 1.5 |
| harm_crab_tight | 1 | 1.5 | 1 | 1.5 |
| harm_cypher | 3 | -0.167 | 8 | 0.875 |
| harm_cypher_tight | 1 | -1.0 | 3 | 1.5 |
| harm_fiveo | 5 | -0.62 | 2 | -1.0 |
| harm_fiveo_tight | 1 | 0.511 | 1 | -1.0 |
| harm_gartley | 5 | -0.5 | 5 | 1.0 |
| harm_gartley_tight | 0 | None | 1 | 1.5 |
| harm_shark | 11 | 0.364 | 5 | -0.329 |
| harm_shark_tight | 4 | -0.375 | 3 | -0.167 |
| harm_threedrives | 4 | -0.375 | 1 | -0.06 |
| harm_threedrives_tight | 3 | -1.0 | 1 | -0.06 |
| harm_vol_abcd | 48 | 0.132 | 47 | -0.104 |
| harm_vol_abcd_tight | 10 | 0.226 | 17 | -0.508 |
| harm_vol_altbat | 1 | -1.0 | 1 | -1.0 |
| harm_vol_altbat_tight | 1 | -1.0 | 0 | None |
| harm_vol_bat | 4 | -1.0 | 2 | 0.25 |
| harm_vol_bat_tight | 2 | -1.0 | 0 | None |
| harm_vol_butterfly | 7 | -0.033 | 5 | 1.0 |
| harm_vol_butterfly_tight | 0 | None | 1 | 1.5 |
| harm_vol_crab | 3 | -1.0 | 1 | 1.5 |
| harm_vol_crab_tight | 1 | -1.0 | 0 | None |
| harm_vol_cypher | 4 | -0.375 | 8 | 0.562 |
| harm_vol_cypher_tight | 1 | -1.0 | 1 | -1.0 |
| harm_vol_deepcrab | 3 | -0.167 | 3 | -0.167 |
| harm_vol_fiveo | 3 | 0.467 | 2 | 1.5 |
| harm_vol_fiveo_tight | 1 | 0.511 | 1 | 1.5 |
| harm_vol_gartley | 3 | -0.167 | 4 | 1.5 |
| harm_vol_shark | 11 | 0.364 | 7 | -0.164 |
| harm_vol_shark_tight | 5 | 0.0 | 5 | -0.5 |
| harm_vol_threedrives | 5 | -0.5 | 9 | 0.216 |
| harm_vol_threedrives_tight | 3 | -1.0 | 6 | -0.427 |
| judas | 1769 | -0.023 | 1013 | 0.109 |
| kzs | 21 | -0.167 | 24 | -0.167 |
| level | 3305 | -0.062 | 1691 | 0.024 |
| liqline | 1296 | -0.097 | 1361 | 0.062 |
| m2022 | 292 | -0.032 | 352 | 0.092 |
| ma_cross | 1448 | -0.046 | 1385 | -0.005 |
| macd_div | 723 | 0.022 | 652 | -0.046 |
| msb_ob | 1041 | -0.049 | 912 | 0.098 |
| ob | 869 | -0.062 | 842 | 0.134 |
| ohl_break | 411 | -0.041 | 416 | -0.071 |
| ohl_open | 1529 | -0.034 | 1564 | 0.043 |
| orb | 81 | -0.088 | 83 | -0.006 |
| ote | 408 | -0.07 | 391 | 0.186 |
| pa_engulf | 154 | -0.175 | 126 | 0.014 |
| pa_inside | 184 | -0.027 | 170 | 0.035 |
| pa_pin | 171 | -0.054 | 121 | 0.136 |
| pa_star | 27 | 0.019 | 15 | 0.088 |
| po3 | 67 | 0.036 | 49 | 0.103 |
| rect | 16 | -0.062 | 13 | -0.038 |
| rsi_div | 574 | -0.011 | 606 | 0.006 |
| sc_candles | 820 | -0.194 | 775 | -0.07 |
| sc_elliott | 358 | -0.073 | 383 | -0.005 |
| sc_gann | 42 | -0.116 | 73 | -0.134 |
| sess_amd | 308 | -0.013 | 259 | 0.216 |
| sma1040 | 28 | 0.62 | 32 | 0.41 |
| smt | 844 | -0.094 | 811 | -0.022 |
| sweep | 2027 | -0.108 | 1581 | 0.013 |
| tlbreak | 1059 | -0.126 | 1090 | 0.085 |
| turtle55 | 33 | 0.251 | 41 | 0.722 |
| unicorn | 213 | -0.258 | 225 | 0.111 |
| vwap | 3635 | -0.05 | 3757 | 0.082 |
| wavec | 83 | 0.132 | 85 | 0.394 |
| wyck | 97 | 0.156 | 70 | 0.239 |
| zombie | 455 | -0.068 | 440 | 0.027 |

## Trend filter: signal WITH vs AGAINST the 100-bar trend (time-series momentum)

| key | with n | with win % | with avg R | against n | against win % | against avg R |
|---|---|---|---|---|---|---|
| *ALL* | 44217 | 37.5 | -0.014 | 33147 | 38.6 | 0.014 |
| abc | 36 | 38.9 | 0.088 | 74 | 37.8 | 0.021 |
| breaker | 206 | 33.0 | -0.118 | 191 | 36.1 | -0.056 |
| breakout | 705 | 38.7 | 0.0 | 327 | 39.4 | 0.01 |
| cisd | 375 | 36.0 | -0.069 | 638 | 40.1 | 0.044 |
| cp_bump_bottom | 54 | 33.3 | -0.141 | 120 | 38.3 | -0.007 |
| cp_bump_top | 58 | 43.1 | 0.137 | 112 | 42.9 | 0.098 |
| cp_channel_dn | 226 | 43.8 | 0.138 | 131 | 49.6 | 0.267 |
| cp_channel_up | 198 | 37.4 | -0.055 | 155 | 36.8 | -0.013 |
| cp_cup_handle | 53 | 41.5 | 0.1 | 12 | 58.3 | 0.487 |
| cp_dbl_bottom | 47 | 29.8 | -0.244 | 29 | 34.5 | -0.092 |
| cp_dbl_top | 48 | 29.2 | -0.214 | 28 | 42.9 | 0.071 |
| cp_diamond_bottom | 27 | 55.6 | 0.389 | 11 | 45.5 | 0.136 |
| cp_diamond_top | 24 | 50.0 | 0.25 | 14 | 21.4 | -0.464 |
| cp_flag_bear | 282 | 34.4 | -0.079 | 148 | 45.3 | 0.151 |
| cp_flag_bull | 322 | 39.4 | 0.042 | 192 | 37.0 | -0.002 |
| cp_hs | 159 | 41.5 | 0.096 | 158 | 45.6 | 0.146 |
| cp_ihs | 158 | 40.5 | 0.021 | 174 | 37.4 | -0.015 |
| cp_island_bottom | 166 | 36.7 | -0.081 | 136 | 45.6 | 0.151 |
| cp_island_top | 141 | 34.8 | -0.111 | 147 | 39.5 | 0.016 |
| cp_multi_bottom | 192 | 35.9 | -0.051 | 173 | 41.0 | 0.056 |
| cp_multi_top | 242 | 40.9 | 0.058 | 179 | 37.4 | -0.045 |
| cp_pennant_bear | 185 | 31.9 | -0.15 | 76 | 36.8 | -0.026 |
| cp_pennant_bull | 178 | 41.6 | 0.091 | 90 | 44.4 | 0.156 |
| cp_round_bottom | 74 | 45.9 | 0.149 | 7 | 71.4 | 0.897 |
| cp_tl_resist | 537 | 42.6 | 0.174 | 481 | 46.6 | 0.196 |
| cp_tl_support | 473 | 35.3 | -0.085 | 546 | 35.0 | -0.067 |
| cp_tri_asc | 77 | 36.4 | -0.044 | 65 | 33.8 | -0.064 |
| cp_tri_desc | 81 | 40.7 | 0.082 | 57 | 43.9 | 0.136 |
| cp_wedge_dn | 105 | 26.7 | -0.314 | 185 | 30.3 | -0.212 |
| cp_wedge_up | 145 | 36.6 | -0.001 | 211 | 36.5 | -0.027 |
| crt | 347 | 34.0 | -0.094 | 589 | 34.6 | -0.062 |
| dbl | 398 | 36.4 | -0.059 | 239 | 40.6 | 0.052 |
| donch | 2337 | 37.9 | -0.009 | 338 | 42.3 | 0.088 |
| ema_stack | 4048 | 37.4 | -0.018 | 883 | 42.9 | 0.102 |
| ew3 | 577 | 41.4 | 0.058 | 367 | 37.6 | -0.042 |
| ew5 | 163 | 37.4 | -0.013 | 40 | 35.0 | -0.098 |
| ew_r2_d1 | 336 | 38.1 | 0.016 | 220 | 38.6 | 0.096 |
| ew_r2_d2 | 174 | 33.9 | -0.062 | 150 | 34.7 | -0.003 |
| ew_r2_v | 531 | 36.3 | -0.023 | 309 | 33.3 | -0.038 |
| ew_r3_d1 | 217 | 36.4 | -0.002 | 44 | 34.1 | -0.01 |
| ew_r3_d2 | 119 | 37.0 | 0.019 | 17 | 35.3 | -0.06 |
| ew_r3_v | 305 | 34.8 | -0.061 | 46 | 34.8 | -0.062 |
| ews_contracting | 14 | 35.7 | -0.107 | 28 | 46.4 | 0.263 |
| ews_double_combo | 58 | 44.8 | 0.164 | 161 | 36.6 | -0.032 |
| ews_double_three | 29 | 48.3 | 0.235 | 43 | 44.2 | 0.281 |
| ews_double_zigzag | 19 | 42.1 | 0.138 | 111 | 28.8 | -0.23 |
| ews_ending_diagonal | 0 | None | None | 48 | 29.2 | -0.261 |
| ews_expanded_flat | 170 | 40.6 | 0.046 | 215 | 40.0 | 0.082 |
| ews_expanding | 4 | 50.0 | 0.25 | 12 | 58.3 | 0.458 |
| ews_impulse | 14 | 21.4 | -0.464 | 150 | 37.3 | 0.04 |
| ews_leading_diagonal | 27 | 37.0 | -0.027 | 35 | 48.6 | 0.261 |
| ews_regular_flat | 35 | 28.6 | -0.286 | 30 | 43.3 | 0.136 |
| ews_running_flat | 363 | 37.7 | 0.026 | 212 | 41.0 | 0.094 |
| ews_triple_combo | 15 | 73.3 | 0.863 | 61 | 37.7 | 0.055 |
| ews_triple_three | 0 | None | None | 4 | 25.0 | -0.375 |
| ews_triple_zigzag | 3 | 0.0 | -1.0 | 19 | 42.1 | 0.053 |
| ews_zigzag | 292 | 36.0 | -0.024 | 497 | 36.0 | -0.008 |
| fib | 1170 | 38.7 | 0.029 | 1173 | 39.0 | 0.02 |
| fvg | 1800 | 37.4 | -0.003 | 1285 | 41.4 | 0.079 |
| harm_abcd | 42 | 47.6 | 0.213 | 58 | 34.5 | -0.033 |
| harm_abcd_tight | 13 | 23.1 | -0.423 | 20 | 40.0 | 0.08 |
| harm_bat | 2 | 0.0 | -1.0 | 5 | 60.0 | 0.5 |
| harm_bat_tight | 1 | 0.0 | -1.0 | 2 | 100.0 | 1.5 |
| harm_butterfly | 5 | 40.0 | 0.0 | 9 | 44.4 | 0.388 |
| harm_butterfly_tight | 1 | 100.0 | 1.5 | 2 | 100.0 | 1.5 |
| harm_crab | 0 | None | None | 5 | 80.0 | 1.0 |
| harm_crab_tight | 0 | None | None | 2 | 100.0 | 1.5 |
| harm_cypher | 3 | 33.3 | -0.167 | 8 | 75.0 | 0.875 |
| harm_cypher_tight | 1 | 0.0 | -1.0 | 3 | 100.0 | 1.5 |
| harm_fiveo | 4 | 0.0 | -0.622 | 3 | 0.0 | -0.87 |
| harm_fiveo_tight | 2 | 0.0 | -0.245 | 0 | None | None |
| harm_gartley | 4 | 75.0 | 0.875 | 6 | 33.3 | -0.167 |
| harm_gartley_tight | 0 | None | None | 1 | 100.0 | 1.5 |
| harm_shark | 7 | 28.6 | -0.164 | 9 | 55.6 | 0.389 |
| harm_shark_tight | 4 | 25.0 | -0.375 | 3 | 33.3 | -0.167 |
| harm_threedrives | 3 | 0.0 | -0.687 | 2 | 50.0 | 0.25 |
| harm_threedrives_tight | 3 | 0.0 | -0.687 | 1 | 0.0 | -1.0 |
| harm_vol_abcd | 32 | 46.9 | 0.201 | 63 | 31.7 | -0.079 |
| harm_vol_abcd_tight | 7 | 42.9 | 0.071 | 20 | 20.0 | -0.344 |
| harm_vol_altbat | 0 | None | None | 2 | 0.0 | -1.0 |
| harm_vol_altbat_tight | 0 | None | None | 1 | 0.0 | -1.0 |
| harm_vol_bat | 3 | 0.0 | -1.0 | 3 | 33.3 | -0.167 |
| harm_vol_bat_tight | 1 | 0.0 | -1.0 | 1 | 0.0 | -1.0 |
| harm_vol_butterfly | 2 | 50.0 | 0.25 | 10 | 40.0 | 0.427 |
| harm_vol_butterfly_tight | 0 | None | None | 1 | 100.0 | 1.5 |
| harm_vol_crab | 0 | None | None | 4 | 25.0 | -0.375 |
| harm_vol_crab_tight | 0 | None | None | 1 | 0.0 | -1.0 |
| harm_vol_cypher | 6 | 50.0 | 0.25 | 6 | 50.0 | 0.25 |
| harm_vol_cypher_tight | 1 | 0.0 | -1.0 | 1 | 0.0 | -1.0 |
| harm_vol_deepcrab | 0 | None | None | 6 | 33.3 | -0.167 |
| harm_vol_fiveo | 4 | 75.0 | 1.253 | 1 | 0.0 | -0.609 |
| harm_vol_fiveo_tight | 2 | 50.0 | 1.005 | 0 | None | None |
| harm_vol_gartley | 4 | 50.0 | 0.25 | 3 | 100.0 | 1.5 |
| harm_vol_shark | 3 | 33.3 | 0.118 | 15 | 46.7 | 0.167 |
| harm_vol_shark_tight | 1 | 0.0 | -1.0 | 9 | 33.3 | -0.167 |
| harm_vol_threedrives | 3 | 0.0 | -0.687 | 11 | 45.5 | 0.136 |
| harm_vol_threedrives_tight | 3 | 0.0 | -0.687 | 6 | 16.7 | -0.583 |
| judas | 1828 | 37.9 | -0.022 | 939 | 42.9 | 0.11 |
| kzs | 12 | 41.7 | 0.042 | 33 | 30.3 | -0.242 |
| level | 2491 | 36.3 | -0.053 | 2457 | 38.0 | -0.009 |
| liqline | 1484 | 38.4 | 0.004 | 1153 | 37.0 | -0.033 |
| m2022 | 382 | 37.7 | 0.003 | 262 | 41.2 | 0.084 |
| ma_cross | 1684 | 36.5 | -0.039 | 1127 | 38.2 | -0.001 |
| macd_div | 257 | 34.6 | -0.056 | 1114 | 37.7 | 0.001 |
| msb_ob | 968 | 37.5 | -0.015 | 961 | 39.0 | 0.027 |
| ob | 941 | 36.5 | -0.038 | 755 | 41.9 | 0.101 |
| ohl_break | 472 | 37.3 | -0.051 | 345 | 36.8 | -0.042 |
| ohl_open | 1649 | 38.5 | 0.006 | 1435 | 38.5 | 0.007 |
| orb | 99 | 33.3 | -0.167 | 64 | 45.3 | 0.155 |
| ote | 352 | 41.5 | 0.086 | 444 | 39.0 | 0.021 |
| pa_engulf | 126 | 34.1 | -0.144 | 154 | 37.0 | -0.045 |
| pa_inside | 227 | 40.5 | 0.026 | 127 | 37.0 | -0.039 |
| pa_pin | 134 | 46.3 | 0.187 | 158 | 32.3 | -0.112 |
| pa_star | 16 | 50.0 | 0.25 | 26 | 30.8 | -0.084 |
| po3 | 51 | 45.1 | 0.157 | 64 | 37.5 | -0.033 |
| rect | 22 | 45.5 | 0.136 | 7 | 14.3 | -0.643 |
| rsi_div | 275 | 36.0 | -0.003 | 903 | 37.1 | -0.0 |
| sc_candles | 634 | 30.4 | -0.189 | 956 | 34.0 | -0.095 |
| sc_elliott | 252 | 32.9 | -0.119 | 488 | 38.7 | 0.001 |
| sc_gann | 58 | 39.7 | 0.025 | 55 | 27.3 | -0.257 |
| sess_amd | 240 | 43.3 | 0.094 | 325 | 42.2 | 0.088 |
| sma1040 | 27 | 44.4 | 0.163 | 33 | 66.7 | 0.791 |
| smt | 833 | 33.5 | -0.105 | 822 | 37.8 | -0.012 |
| sweep | 1612 | 36.5 | -0.033 | 1992 | 34.8 | -0.072 |
| tlbreak | 980 | 36.7 | -0.049 | 1167 | 38.1 | 0.008 |
| turtle55 | 53 | 50.9 | 0.508 | 21 | 57.1 | 0.522 |
| unicorn | 225 | 34.7 | -0.092 | 212 | 36.3 | -0.052 |
| vwap | 5945 | 38.4 | 0.009 | 1409 | 41.0 | 0.057 |
| wavec | 46 | 52.2 | 0.446 | 119 | 43.7 | 0.164 |
| wyck | 58 | 44.8 | 0.183 | 109 | 44.0 | 0.195 |
| zombie | 478 | 38.5 | 0.001 | 415 | 37.3 | -0.042 |

## Time of day (UTC session, intraday bars) and weekday - every detector pooled

| when | n | win % | avg R |
|---|---|---|---|
| Fri | 8880 | 34.9 | 0.022 |
| Mon | 9369 | 39.1 | -0.006 |
| Sat | 12751 | 36.5 | -0.037 |
| Sun | 18775 | 37.9 | -0.02 |
| Thu | 9172 | 38.0 | 0.001 |
| Tue | 9370 | 40.0 | 0.024 |
| Wed | 9460 | 39.9 | 0.034 |
| Asia 00-07 | 21302 | 38.4 | -0.009 |
| Late 20-24 | 12550 | 37.6 | -0.02 |
| London 07-12 | 17406 | 39.8 | 0.022 |
| New York 12-20 | 21849 | 36.7 | -0.02 |

## Chain grades (docs/PIPELINE.md): every detector signal tagged with 5 context layers - htf trend, location (discount/premium), volume, volatility regime, session

Gate for a grade to count: n >= 100, t > 3 vs random direction, avg R > 0 in BOTH halves (first half = in-sample, second half = out-of-sample).

| group | n | win % | avg R | random avg R | t | 1st half n | 1st half avg R | 2nd half n | 2nd half avg R | passes gate |
|---|---|---|---|---|---|---|---|---|---|---|
| all signals | 77777 | 38.0 | -0.002 | 0.032 | -6.09 | 33504 | 0.002 | 44273 | -0.005 |  |
| grade A+++ | 588 | 38.8 | 0.048 | -0.037 | +1.31 | 255 | -0.091 | 333 | 0.155 |  |
| grade A+ | 10563 | 36.8 | -0.015 | 0.064 | -5.09 | 4400 | -0.056 | 6163 | 0.014 |  |
| grade A | 25257 | 37.1 | -0.009 | 0.038 | -4.87 | 10537 | -0.013 | 14720 | -0.007 |  |
| grade B | 26900 | 38.7 | 0.011 | 0.015 | -0.45 | 11732 | 0.042 | 15168 | -0.013 |  |
| grade C | 14469 | 39.0 | -0.005 | 0.033 | -2.86 | 6580 | -0.005 | 7889 | -0.004 |  |
| layer htf | 44217 | 37.5 | -0.014 | 0.035 | -6.51 | 19097 | 0.008 | 25120 | -0.03 |  |
| layer loc | 19709 | 36.2 | -0.037 | 0.028 | -5.87 | 8801 | -0.097 | 10908 | 0.012 |  |
| layer vol | 22897 | 38.2 | -0.0 | 0.046 | -4.43 | 10156 | -0.003 | 12741 | 0.001 |  |
| layer reg | 56487 | 37.7 | 0.005 | 0.03 | -3.87 | 23846 | 0.011 | 32641 | 0.0 |  |
| layer time | 43925 | 37.9 | 0.007 | 0.04 | -4.53 | 17775 | 0.003 | 26150 | 0.009 |  |
| no htf | 33560 | 38.6 | 0.014 | 0.029 | -1.77 | 14407 | -0.006 | 19153 | 0.029 |  |
| no loc | 58068 | 38.6 | 0.01 | 0.034 | -3.63 | 24703 | 0.037 | 33365 | -0.01 |  |
| no vol | 54880 | 37.9 | -0.003 | 0.027 | -4.38 | 23348 | 0.003 | 31532 | -0.007 |  |
| no reg | 21290 | 38.7 | -0.02 | 0.038 | -5.28 | 9658 | -0.022 | 11632 | -0.018 |  |
| no time | 33852 | 38.1 | -0.013 | 0.022 | -4.07 | 15729 | -0.0 | 18123 | -0.024 |  |
| no loc / sma1040 | 56 | 58.9 | 0.559 | 0.251 | +1.82 | 16 | 0.562 | 40 | 0.558 |  |
| grade A / turtle55 | 33 | 54.5 | 0.525 | 0.553 | -0.12 | 14 | 0.95 | 19 | 0.213 |  |
| no loc / turtle55 | 74 | 52.7 | 0.512 | 0.314 | +1.13 | 27 | 0.594 | 47 | 0.465 |  |
| grade B / cp_cup_handle | 34 | 58.8 | 0.471 | 0.25 | +0.77 | 25 | 0.4 | 9 | 0.667 |  |
| no loc / wyck | 61 | 54.1 | 0.416 | 0.17 | +1.29 | 22 | 0.295 | 39 | 0.484 |  |
| grade A / wyck | 61 | 55.7 | 0.413 | 0.249 | +0.89 | 24 | 0.354 | 37 | 0.451 |  |
| grade B / ews_triple_combo | 30 | 50.0 | 0.38 | 0.155 | +0.69 | 13 | 0.496 | 17 | 0.292 |  |
| loc / ews_triple_combo | 31 | 48.4 | 0.368 | -0.044 | +1.46 | 13 | 0.116 | 18 | 0.55 |  |
| grade A / cp_bump_top | 39 | 53.8 | 0.367 | -0.116 | +1.93 | 13 | 0.538 | 26 | 0.281 |  |
| no loc / cp_diamond_bottom | 37 | 54.1 | 0.351 | 0.149 | +1.00 | 13 | 0.731 | 24 | 0.146 |  |
| no loc / wavec | 108 | 51.9 | 0.351 | 0.157 | +1.35 | 38 | 0.513 | 70 | 0.263 |  |
| grade C / cp_channel_dn | 53 | 52.8 | 0.321 | -0.104 | +2.27 | 24 | 0.25 | 29 | 0.379 |  |
| grade A+ / cp_channel_dn | 31 | 48.4 | 0.281 | -0.113 | +1.22 | 5 | 0.5 | 26 | 0.239 |  |
| grade B / cp_tl_resist | 362 | 48.9 | 0.277 | 0.196 | +1.08 | 158 | 0.148 | 204 | 0.377 |  |
| grade B / cp_pennant_bull | 118 | 50.0 | 0.276 | 0.133 | +0.91 | 57 | 0.418 | 61 | 0.144 |  |

## Conflicts (pointing opposite ways on the same bar)

| a | b | together | opposite | % |
|---|---|---|---|---|
| level | vwap | 8317 | 3879 | 46.6 |
| sweep | vwap | 6390 | 3816 | 59.7 |
| ema_stack | sweep | 3286 | 2393 | 72.8 |
| ema_stack | level | 4145 | 2055 | 49.6 |
| fvg | vwap | 4586 | 1772 | 38.6 |
| macd_div | vwap | 2083 | 1698 | 81.5 |
| ohl_open | vwap | 3883 | 1628 | 41.9 |
| msb_ob | vwap | 2820 | 1544 | 54.8 |
| level | sweep | 3563 | 1493 | 41.9 |
| fib | vwap | 2976 | 1487 | 50.0 |
| rsi_div | vwap | 1792 | 1430 | 79.8 |
| ob | vwap | 2683 | 1381 | 51.5 |
| judas | level | 3147 | 1362 | 43.3 |
| judas | vwap | 4689 | 1352 | 28.8 |
| fvg | level | 3309 | 1333 | 40.3 |
| liqline | vwap | 3483 | 1296 | 37.2 |
| level | ma_cross | 2579 | 1294 | 50.2 |
| ma_cross | vwap | 4194 | 1267 | 30.2 |
| ma_cross | sweep | 1981 | 1265 | 63.9 |
| sc_candles | vwap | 1797 | 1239 | 68.9 |
| tlbreak | vwap | 2505 | 1228 | 49.0 |
| smt | vwap | 2664 | 1200 | 45.0 |
| judas | sweep | 1995 | 1178 | 59.0 |
| level | ohl_open | 2175 | 1101 | 50.6 |
| level | liqline | 1912 | 987 | 51.6 |

## Confluence: more agreeing families = better?

| agreeing families | n | win % | avg R |
|---|---|---|---|
| 1 families | 14 | 50.0 | 0.25 |
| 2 families | 183 | 37.2 | -0.008 |
| 2 families (with opposition) | 684 | 36.8 | -0.023 |
| 3 families | 616 | 35.9 | -0.046 |
| 3 families (with opposition) | 3545 | 38.0 | 0.002 |
| 4+ families | 908 | 36.8 | -0.039 |
| 4+ families (with opposition) | 6686 | 38.5 | 0.007 |

## Gann time cycles: another swing pivot within +-2 bars of pivot + 30/45/60/90/120/144/180 bars vs ordinary offsets

| tf | Gann hit % | Gann tries | ordinary hit % | ordinary tries | difference (sigma) |
|---|---|---|---|---|---|
| 1m | 85.4 | 33912 | 85.2 | 468121 | +1.2 |
| 1m shapes 120/180/240/360 deg | 83.9 | 13699 | 83.9 | 13852 | -0.1 |
| 15m | 65.8 | 20446 | 65.4 | 282538 | +1.4 |
| 15m shapes 120/180/240/360 deg | 64.2 | 10570 | 64.4 | 10522 | -0.3 |
| 1h | 57.4 | 15753 | 57.3 | 218237 | +0.3 |
| 1h shapes 120/180/240/360 deg | 55.8 | 8624 | 56.6 | 8601 | -1.4 |
| 4h | 56.1 | 12094 | 57.3 | 167079 | -2.8 |
| 4h shapes 120/180/240/360 deg | 56.8 | 6833 | 56.4 | 6837 | +0.6 |
| 1d | 54.8 | 3297 | 55.2 | 44335 | -0.4 |
| 1d shapes 120/180/240/360 deg | 56.8 | 2083 | 56.2 | 2090 | +0.6 |

Rough sigma (overlapping tries). Above +3 on several timeframes would be evidence for Gann timing; around 0 = ordinary offsets. Random-walk self-tests: fixed counts -1.2; shapes (control = same points with the cycle length of another swing) +0.4 to +2.5 over 4 seeds, so only > +3 on several timeframes counts.

## Gann zone trades OUT OF SAMPLE (walk-forward: grid refitted on everything before each 10 % slice of the last half, traded only in that slice; Workspace rule incl. time stop)

| tf | trades | win % | avg R | random-direction avg R | difference (t) |
|---|---|---|---|---|---|
| 15m | 102 | 26.5 | +0.260 | +0.372 | -0.72 |
| 1d | 54 | 42.6 | +0.258 | +0.297 | -0.14 |
| 1h | 110 | 21.8 | -0.203 | -0.286 | +0.43 |
| 4h | 96 | 30.2 | +0.029 | +0.182 | -0.76 |

Random-walk self-test (walk-forward, 6 x 5000 bars): +0.07R vs random -0.02R, t +0.65 (198 trades) - so only t > +3 with n >= 100 on several timeframes counts as evidence. No costs.

## Gann astro: lunar phase (daily bars, all symbols pooled; Dichev & Janes 2001 found new-moon days about twice the full-moon days)

| window | days | mean daily return % |
|---|---|---|
| 15 days around new moon | 2398 | -0.124 |
| 15 days around full moon | 2442 | 0.025 |

Difference t = -1.86 (|t| > 2 would be a hint, > 3 evidence; overlapping symbols are correlated, so this is generous).

## Exit variants on the SAME entries (RR and break-even stop)

Which target / exit gives the best expectancy. Break-even break = win rate needed = 1/(1+RR). t = mean R vs 0 (paired across the same entries, roughly). Only the totals below are for the whole pool; per-detector rows are in the JSON.

Costs: 0.1R per trade assumed (net column = avg R - costs). Costs are a planning estimate, not measured.

| exit | n | win % | avg R | net avg R (after costs) | total R | t |
|---|---|---|---|---|---|---|
| rr1.0 | 77777 | 49.1 | -0.018 | -0.118 | -1385.4 | -5.01 |
| rr1.5 | 77777 | 40.5 | -0.002 | -0.102 | -147.7 | -0.44 |
| rr2.0 | 77777 | 35.5 | 0.018 | -0.082 | 1367.8 | +3.56 |
| rr3.0 | 77777 | 30.1 | 0.042 | -0.058 | 3298.0 | +7.17 |
| rr1.5_be | 77777 | 34.5 | -0.0 | -0.1 | -13.9 | -0.04 |
| rr2.0_be | 77777 | 27.5 | 0.016 | -0.084 | 1225.5 | +3.57 |
| rr1.5_h16 | 77777 | 42.4 | 0.001 | -0.099 | 51.6 | +0.16 |
| rr2.0_h16 | 77777 | 39.3 | 0.013 | -0.087 | 1036.5 | +2.97 |
| pt_1.5_3 | 77777 | 49.0 | 0.028 | -0.072 | 2162.9 | +6.67 |
| pt_1.0_3 | 77777 | 49.1 | 0.018 | -0.082 | 1374.5 | +4.53 |
| pt_1.5_5 | 77777 | 49.0 | 0.041 | -0.059 | 3182.7 | +9.51 |
| trail_only | 77777 | 49.0 | 0.079 | -0.021 | 6174.6 | +16.03 |

## Exit variant x timeframe x trend (is the htf sign flip caused by the exit? docs/PREREG_2026-11-01.md)

Same entries, every detector pooled. If 'with' stays below 'against' on 1h / 1m under every exit, the exit is not the cause.

| tf | exit | with n | with avg R | with t | against n | against avg R | against t |
|---|---|---|---|---|---|---|---|
| 15m | rr1.0 | 12336 | -0.02 | -2.19 | 9122 | -0.008 | -0.77 |
| 15m | rr1.5 | 12336 | 0.005 | +0.41 | 9122 | 0.006 | +0.45 |
| 15m | rr2.0 | 12336 | 0.0 | +0.01 | 9122 | 0.03 | +2.03 |
| 15m | rr3.0 | 12336 | 0.062 | +4.08 | 9122 | 0.041 | +2.35 |
| 15m | rr1.5_be | 12336 | -0.01 | -1.02 | 9122 | 0.018 | +1.51 |
| 15m | rr2.0_be | 12336 | -0.016 | -1.48 | 9122 | 0.04 | +3.03 |
| 15m | rr1.5_h16 | 12336 | -0.007 | -0.65 | 9122 | 0.019 | +1.58 |
| 15m | rr2.0_h16 | 12336 | -0.01 | -0.93 | 9122 | 0.026 | +1.99 |
| 15m | pt_1.5_3 | 12336 | 0.003 | +0.27 | 9122 | 0.047 | +3.78 |
| 15m | pt_1.0_3 | 12336 | -0.001 | -0.09 | 9122 | 0.033 | +2.84 |
| 15m | pt_1.5_5 | 12336 | 0.01 | +0.96 | 9122 | 0.061 | +4.82 |
| 15m | trail_only | 12336 | 0.032 | +2.73 | 9122 | 0.103 | +7.03 |
| 1d | rr1.0 | 2671 | 0.01 | +0.50 | 1999 | 0.115 | +5.27 |
| 1d | rr1.5 | 2671 | -0.012 | -0.52 | 1999 | 0.178 | +6.73 |
| 1d | rr2.0 | 2671 | 0.02 | +0.81 | 1999 | 0.231 | +7.71 |
| 1d | rr3.0 | 2671 | 0.08 | +2.75 | 1999 | 0.297 | +8.39 |
| 1d | rr1.5_be | 2671 | -0.01 | -0.50 | 1999 | 0.154 | +6.13 |
| 1d | rr2.0_be | 2671 | 0.011 | +0.46 | 1999 | 0.191 | +6.86 |
| 1d | rr1.5_h16 | 2671 | -0.002 | -0.09 | 1999 | 0.16 | +6.19 |
| 1d | rr2.0_h16 | 2671 | 0.037 | +1.55 | 1999 | 0.201 | +6.89 |
| 1d | pt_1.5_3 | 2671 | 0.006 | +0.27 | 1999 | 0.19 | +7.20 |
| 1d | pt_1.0_3 | 2671 | 0.017 | +0.84 | 1999 | 0.172 | +7.01 |
| 1d | pt_1.5_5 | 2671 | 0.004 | +0.18 | 1999 | 0.215 | +7.76 |
| 1d | trail_only | 2671 | 0.021 | +0.88 | 1999 | 0.278 | +8.44 |
| 1h | rr1.0 | 11806 | -0.007 | -0.81 | 9263 | -0.011 | -1.04 |
| 1h | rr1.5 | 11806 | -0.014 | -1.29 | 9263 | 0.01 | +0.78 |
| 1h | rr2.0 | 11806 | 0.004 | +0.35 | 9263 | 0.039 | +2.69 |
| 1h | rr3.0 | 11806 | 0.009 | +0.59 | 9263 | 0.045 | +2.58 |
| 1h | rr1.5_be | 11806 | -0.007 | -0.73 | 9263 | 0.006 | +0.55 |
| 1h | rr2.0_be | 11806 | 0.003 | +0.24 | 9263 | 0.037 | +2.87 |
| 1h | rr1.5_h16 | 11806 | -0.009 | -0.84 | 9263 | 0.008 | +0.65 |
| 1h | rr2.0_h16 | 11806 | -0.005 | -0.42 | 9263 | 0.03 | +2.35 |
| 1h | pt_1.5_3 | 11806 | 0.007 | +0.72 | 9263 | 0.033 | +2.79 |
| 1h | pt_1.0_3 | 11806 | 0.006 | +0.61 | 9263 | 0.024 | +2.18 |
| 1h | pt_1.5_5 | 11806 | 0.016 | +1.53 | 9263 | 0.04 | +3.26 |
| 1h | trail_only | 11806 | 0.037 | +3.07 | 9263 | 0.073 | +5.21 |
| 1m | rr1.0 | 8255 | -0.09 | -8.24 | 5765 | 0.03 | +2.32 |
| 1m | rr1.5 | 8255 | -0.065 | -4.94 | 5765 | 0.089 | +5.50 |
| 1m | rr2.0 | 8255 | -0.047 | -3.10 | 5765 | 0.147 | +7.76 |
| 1m | rr3.0 | 8255 | -0.042 | -2.29 | 5765 | 0.229 | +9.73 |
| 1m | rr1.5_be | 8255 | -0.044 | -3.50 | 5765 | 0.08 | +5.32 |
| 1m | rr2.0_be | 8255 | -0.02 | -1.48 | 5765 | 0.127 | +7.47 |
| 1m | rr1.5_h16 | 8255 | -0.037 | -2.96 | 5765 | 0.059 | +3.89 |
| 1m | rr2.0_h16 | 8255 | -0.024 | -1.74 | 5765 | 0.105 | +6.15 |
| 1m | pt_1.5_3 | 8255 | 0.014 | +1.05 | 5765 | 0.143 | +8.76 |
| 1m | pt_1.0_3 | 8255 | -0.013 | -1.00 | 5765 | 0.118 | +7.77 |
| 1m | pt_1.5_5 | 8255 | 0.05 | +3.50 | 5765 | 0.182 | +10.42 |
| 1m | trail_only | 8255 | 0.137 | +7.84 | 5765 | 0.283 | +13.20 |
| 4h | rr1.0 | 9149 | -0.022 | -2.10 | 6998 | -0.044 | -3.70 |
| 4h | rr1.5 | 9149 | 0.008 | +0.66 | 6998 | -0.077 | -5.44 |
| 4h | rr2.0 | 9149 | 0.04 | +2.84 | 6998 | -0.102 | -6.53 |
| 4h | rr3.0 | 9149 | 0.079 | +4.77 | 6998 | -0.135 | -7.70 |
| 4h | rr1.5_be | 9149 | 0.004 | +0.36 | 6998 | -0.061 | -4.66 |
| 4h | rr2.0_be | 9149 | 0.025 | +1.97 | 6998 | -0.075 | -5.35 |
| 4h | rr1.5_h16 | 9149 | 0.016 | +1.39 | 6998 | -0.068 | -5.22 |
| 4h | rr2.0_h16 | 9149 | 0.033 | +2.51 | 6998 | -0.076 | -5.34 |
| 4h | pt_1.5_3 | 9149 | 0.035 | +2.91 | 6998 | -0.056 | -4.30 |
| 4h | pt_1.0_3 | 9149 | 0.018 | +1.57 | 6998 | -0.05 | -4.00 |
| 4h | pt_1.5_5 | 9149 | 0.038 | +3.07 | 6998 | -0.055 | -4.17 |
| 4h | trail_only | 9149 | 0.062 | +4.53 | 6998 | -0.053 | -3.69 |

## Per market (each market alone, all timeframes, all sides; same gate, not evidence on its own)

Gate for a row to count: n >= 100, t > 3, net > 0 overall and in both halves (costs as above).

| market | key | n | avg R | net avg R | t | 1st half net | 2nd half net |
|---|---|---|---|---|---|---|---|
| HL:xyz:GOLD | cp_cup_handle | 8 | 0.875 | None | 2.65 | 1.5 | 0.667 |
| HL:xyz:GOLD | ew_r2_d2 | 5 | 1.0 | None | 2.16 | 1.5 | 0.875 |
| HL:xyz:GOLD | ma_cross | 219 | 0.172 | None | 1.66 | 0.265 | 0.099 |
| HL:xyz:GOLD | ohl_open | 282 | 0.072 | None | 1.62 | -0.076 | 0.18 |
| HL:xyz:GOLD | cp_bump_top | 17 | 0.324 | None | 1.46 | 0.25 | 0.346 |
| HL:xyz:SILVER | cp_flag_bear | 30 | 0.25 | None | 2.92 | 0.154 | 0.324 |
| HL:xyz:SILVER | wavec | 12 | 0.43 | None | 2.76 | 0.667 | 0.351 |
| HL:xyz:SILVER | sc_gann | 13 | 0.476 | None | 2.7 | 0.562 | 0.336 |
| HL:xyz:SILVER | cp_hs | 24 | 0.528 | None | 1.94 | 0.667 | 0.39 |
| HL:xyz:SILVER | cp_pennant_bull | 31 | 0.289 | None | 1.65 | 0.136 | 0.373 |
| HL:xyz:CL | cp_round_bottom | 11 | 0.591 | None | 2.19 | 0.25 | 1.0 |
| HL:xyz:CL | harm_vol_abcd | 8 | 0.48 | None | 1.87 | 0.25 | 0.557 |
| HL:xyz:CL | sess_amd | 51 | 0.225 | None | 1.83 | -0.022 | 0.429 |
| HL:xyz:CL | sc_gann | 8 | 0.562 | None | 1.57 | 1.5 | 0.0 |
| HL:xyz:CL | pa_inside | 29 | 0.466 | None | 1.57 | 0.458 | 0.471 |
| HL:xyz:BRENTOIL | ews_double_three | 4 | 0.875 | None | 1.73 | None | 0.875 |
| HL:xyz:BRENTOIL | po3 | 5 | 1.0 | None | 1.63 | 0.875 | 1.5 |
| HL:xyz:BRENTOIL | cp_dbl_bottom | 6 | 1.083 | None | 1.58 | 1.5 | 0.875 |
| HL:xyz:BRENTOIL | ew3 | 95 | 0.123 | None | 1.19 | 0.22 | 0.05 |
| HL:xyz:BRENTOIL | dbl | 42 | 0.201 | None | 1.09 | -0.062 | 0.364 |
| HL:xyz:EUR | ew5 | 13 | 0.439 | None | 1.76 | 0.5 | 0.401 |
| HL:xyz:EUR | cp_channel_dn | 29 | 0.062 | None | 1.34 | 0.562 | -0.128 |
| HL:xyz:EUR | ews_double_combo | 20 | 0.085 | None | 1.25 | -0.333 | 1.339 |
| HL:xyz:EUR | m2022 | 54 | 0.024 | None | 1.12 | 0.279 | -0.152 |
| HL:xyz:EUR | po3 | 7 | -0.286 | None | 1.0 | 0.667 | -1.0 |
| HL:xyz:JPY | sma1040 | 6 | 0.548 | None | 2.24 | 1.5 | 0.358 |
| HL:xyz:JPY | msb_ob | 185 | 0.243 | None | 1.92 | 0.198 | 0.28 |
| HL:xyz:JPY | ews_zigzag | 46 | 0.302 | None | 1.8 | 0.328 | 0.273 |
| HL:xyz:JPY | rsi_div | 77 | -0.064 | None | 1.55 | -0.117 | -0.02 |
| HL:xyz:JPY | cp_tl_resist | 81 | 0.227 | None | 1.14 | 0.116 | 0.288 |
| HL:xyz:GBP | ote | 46 | 0.106 | None | 3.39 | -0.118 | 0.238 |
| HL:xyz:GBP | cp_diamond_top | 4 | 1.5 | None | 3.0 | 1.5 | 1.5 |
| HL:xyz:GBP | cp_round_bottom | 5 | 1.0 | None | 2.45 | 0.875 | 1.5 |
| HL:xyz:GBP | cp_channel_dn | 14 | 0.607 | None | 2.28 | 0.25 | 0.667 |
| HL:xyz:GBP | harm_vol_abcd_tight | 3 | 0.667 | None | 2.0 | 1.5 | 0.25 |
| HL:xyz:SP500 | harm_vol_abcd | 5 | 1.0 | None | 2.45 | 1.5 | 0.875 |
| HL:xyz:SP500 | breaker | 37 | 0.419 | None | 1.87 | 0.346 | 0.458 |
| HL:xyz:SP500 | cp_tri_desc | 12 | 0.458 | None | 1.77 | 0.071 | 1.0 |
| HL:xyz:SP500 | ews_regular_flat | 5 | 0.0 | None | 1.63 | 0.25 | -0.167 |
| HL:xyz:SP500 | harm_abcd | 5 | 0.886 | None | 1.63 | -1.0 | 1.357 |
| HL:xyz:XYZ100 | wavec | 26 | 0.824 | None | 2.86 | 0.667 | 0.96 |
| HL:xyz:XYZ100 | cp_tl_resist | 97 | 0.3 | None | 1.88 | 0.357 | 0.268 |
| HL:xyz:XYZ100 | cp_bump_top | 11 | 0.364 | None | 1.79 | 0.25 | 0.429 |
| HL:xyz:XYZ100 | cp_hs | 19 | 0.488 | None | 1.62 | 0.5 | 0.475 |
| HL:xyz:XYZ100 | ew_r3_d2 | 6 | -0.302 | None | 1.49 | -1.0 | -0.163 |
| BTC-USDT | ohl_open | 296 | 0.168 | None | 3.69 | 0.154 | 0.18 |
| BTC-USDT | cp_flag_bear | 40 | 0.15 | None | 2.64 | -0.375 | 0.501 |
| BTC-USDT | wyck | 23 | 0.636 | None | 2.47 | 0.608 | 0.666 |
| BTC-USDT | ews_regular_flat | 8 | 0.875 | None | 2.38 | 0.25 | 1.5 |
| BTC-USDT | cp_diamond_bottom | 6 | 1.083 | None | 2.24 | 1.5 | 0.667 |
| ETH-USDT | cp_cup_handle | 8 | 0.788 | None | 4.48 | 0.875 | 0.701 |
| ETH-USDT | harm_abcd_tight | 6 | 0.667 | None | 2.24 | 0.875 | 0.25 |
| ETH-USDT | cp_hs | 37 | 0.351 | None | 2.09 | -0.167 | 0.6 |
| ETH-USDT | zombie | 73 | 0.222 | None | 2.08 | 0.36 | 0.108 |
| ETH-USDT | harm_vol_cypher | 4 | 0.875 | None | 1.73 | 1.5 | 0.667 |
| SOL-USDT | judas | 262 | 0.202 | None | 2.02 | 0.446 | -0.007 |
| SOL-USDT | cp_pennant_bear | 16 | 0.371 | None | 1.92 | 0.875 | 0.204 |
| SOL-USDT | ema_stack | 458 | 0.134 | None | 1.81 | 0.235 | 0.054 |
| SOL-USDT | cp_flag_bear | 43 | 0.279 | None | 1.8 | 0.111 | 0.4 |
| SOL-USDT | fvg | 255 | 0.145 | None | 1.77 | 0.114 | 0.167 |
