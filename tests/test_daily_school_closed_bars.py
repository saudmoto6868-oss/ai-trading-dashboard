"""Daily school calls must ignore an unfinished UTC daily candle.
Run: PYTHONPATH=. python3 tests/test_daily_school_closed_bars.py
"""
import pandas as pd

from modules import daily_top as T
from modules import school_calls as SC


def main():
    start = pd.Timestamp("2026-10-05T00:00:00Z")
    times = pd.date_range(start=start, periods=61, freq="D")
    close = [100.0 + i for i in range(61)]
    frame = pd.DataFrame({
        "time": times,
        "open": close,
        "high": [x + 1 for x in close],
        "low": [x - 1 for x in close],
        "close": close,
    })
    # The last row opens on 2026-12-04 and is still forming at midday UTC.
    now = pd.Timestamp("2026-12-04T12:00:00Z")
    seen = []
    original = SC.calls

    def fake_calls(rows):
        seen.append(rows[-1]["c"])
        px = rows[-1]["c"]
        return {"candles": {"side": "long", "entry": px, "stop": px - 1, "target": px + 1, "why": "closed-bar fixture"}}

    SC.calls = fake_calls
    try:
        first = T.school_calls_for(lambda _s, _tf: frame, ["X"], now_utc=now)
        # Change only the still-open candle: the daily school call must not change.
        changed = frame.copy()
        changed.loc[changed.index[-1], ["open", "high", "low", "close"]] = [9000, 9500, 8500, 9200]
        second = T.school_calls_for(lambda _s, _tf: changed, ["X"], now_utc=now)
        assert first == second, (first, second)
        assert seen[-2:] == [close[-2], close[-2]], seen

        # At the exact next UTC midnight, the former live candle is now closed and may be used.
        after_close = T.school_calls_for(lambda _s, _tf: changed, ["X"], now_utc=pd.Timestamp("2026-12-05T00:00:00Z"))
        assert after_close["X"]["candles"]["entry"] == 9200, after_close
        assert seen[-1] == 9200, seen

        # No timestamp means we cannot prove a daily candle is closed: fail closed.
        no_time = changed.drop(columns=["time"])
        assert T.school_calls_for(lambda _s, _tf: no_time, ["X"], now_utc=now) == {}
    finally:
        SC.calls = original

    print("ok daily school closed bars: unfinished OHLC changes cannot repaint calls")


if __name__ == "__main__":
    main()
