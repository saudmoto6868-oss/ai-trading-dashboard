# Structural stop test (pre-registered, not evidence on its own)

Rule frozen before results: stop beyond the nearest confirmed swing level, buffer 0.2 ATR, clipped to [0.5, 3.0] ATR, pivots of 3 bars each side inside the last 60 bars, target 1.5R x stop, cost 0.1R. Train = first half of the candles (shown, not used to pick anything). Test = second half.

| market | tf | signals | with structure | test base net | test base n | test struct net | test struct n | struct beats base on test |
|---|---|---|---|---|---|---|---|---|
| HL:xyz:GOLD | 1h | 1404 | 1373 | 0.061 | 742 | 0.098 | 742 | yes |
| HL:xyz:GOLD | 4h | 1093 | 1075 | 0.124 | 631 | 0.024 | 631 | no |
| HL:xyz:GOLD | 1d | 205 | 201 | 0.256 | 172 | 0.206 | 172 | no |
| BTC-USDT | 1h | 1410 | 1385 | 0.022 | 756 | 0.024 | 756 | yes |
| BTC-USDT | 4h | 1137 | 1117 | -0.144 | 638 | -0.142 | 638 | yes |
| BTC-USDT | 1d | 790 | 777 | -0.007 | 461 | -0.158 | 461 | no |
| HL:xyz:SP500 | 1h | 1390 | 1341 | -0.085 | 730 | -0.043 | 730 | yes |
| HL:xyz:SP500 | 4h | 1113 | 1090 | -0.125 | 653 | -0.289 | 653 | no |
| HL:xyz:XYZ100 | 1h | 1380 | 1334 | -0.135 | 716 | -0.046 | 716 | yes |
| HL:xyz:XYZ100 | 4h | 1127 | 1108 | -0.066 | 641 | -0.126 | 641 | no |
| HL:xyz:XYZ100 | 1d | 299 | 286 | -0.101 | 227 | -0.224 | 227 | no |

Rows passing the gate (test n >= 100, test net > 0, beats base on test): 2 of 11.

Not wired to any live signal. Owner decides whether to test this forward (ledger) before any change.
