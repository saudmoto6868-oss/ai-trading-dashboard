"""Plain-script test (PYTHONPATH=. python3 tests/test_h3_preview.py). Uses synthetic candles only."""
import sys
import pandas as pd
from modules.h3_preview import zones_from_df

KEYS = [110, 90, 130, 120, 128]


def build_df():
    closes, key_idx = [KEYS[0]], [0]
    for a, b in zip(KEYS, KEYS[1:]):
        for k in range(1, 6):
            closes.append(a + (b - a) * k / 5)
        key_idx.append(len(closes) - 1)
    rows = []
    for i, c in enumerate(closes):
        o = closes[i - 1] if i else c
        rows.append([o, max(o, c) + 0.2, min(o, c) - 0.2, c])
    for j in range(1, len(KEYS) - 1):
        idx = key_idx[j]
        if KEYS[j] > KEYS[j - 1] and KEYS[j] > KEYS[j + 1]:
            rows[idx][1] += 1.0
        elif KEYS[j] < KEYS[j - 1] and KEYS[j] < KEYS[j + 1]:
            rows[idx][2] -= 1.0
    for _ in range(60):
        rows.append([128, 128.2, 127.8, 128])
    idx = pd.date_range("2026-01-01", periods=len(rows), freq="h", tz="UTC")
    return pd.DataFrame(rows, index=idx, columns=["open", "high", "low", "close"])


def main():
    rows = zones_from_df(build_df(), atr_k=0.0)
    up = [r for r in rows if r["side"] == "BUY" and abs(r["leg start"] - 90) < 2]
    assert up, "expected the 90->130 up leg in preview rows"
    r = up[0]
    rng = r["leg end"] - r["leg start"]
    assert abs(r["inside (38.5%)"] - (r["leg end"] - rng / 2.6)) < 0.01, r
    assert abs(r["outside (138.5%)"] - (r["leg end"] + rng / 2.6)) < 0.01, r
    for key in ("state", "trend", "role", "trade side", "band +/-"):
        assert key in r
    print("ok", len(rows), "rows")


if __name__ == "__main__":
    sys.exit(main())
