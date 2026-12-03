"""modules/taker_flow.py: OKX taker buy / sell per period for the CVD pane. Fake fetch only (no network). Mock data only.
Run: PYTHONPATH=. python3 tests/test_taker_flow.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules import taker_flow as T  # noqa: E402

assert T.coin_of("BTC-USDT") == ("BTC", "SPOT") and T.coin_of("ETH-USDT-SWAP") == ("ETH", "CONTRACTS")
assert T.coin_of("BTC-USD-251226") == ("BTC", "CONTRACTS") and T.coin_of("HL:xyz:GOLD") is None and T.coin_of("Y:EURUSD") is None and T.coin_of("") is None
# OKX rows [ts, sellVol, buyVol] newest first, strings -> [[ts, buy, sell]] oldest first; bad rows dropped
rows = T.parse([["1700000600000", "3", "5"], ["1700000300000", "2.5", "1"], ["bad", "1", "1"], ["1700000000000", "-1", "2"], [1]])
assert rows == [[1700000300000, 1.0, 2.5], [1700000600000, 5.0, 3.0]], rows

calls = []
def fetch(ccy, inst, period):
    calls.append((ccy, inst, period))
    if ccy == "SOL":
        raise RuntimeError("down")
    return [["1700000600000", "3", "5"], ["1700000300000", "2", "1"]]

T._CACHE.update({"t": 0.0, "data": {}})
n = T.refresh(["BTC-USDT", "ETH-USDT-SWAP", "BTC-USDT", "SOL-USDT", "HL:xyz:GOLD"], fetch=fetch, now=1000.0, sleep=lambda s: None)
assert n == 6 and len(calls) == 9, (n, calls)   # 3 coins x 3 periods; SOL failed (kept nothing), duplicates and HL skipped
assert set(T._CACHE["data"]) == {"BTC|SPOT", "ETH|CONTRACTS"}
assert T.refresh(["BTC-USDT"], fetch=fetch, now=1100.0, sleep=lambda s: None) == 0 and len(calls) == 9   # inside the 5-min TTL: no request
# a failed refresh keeps the old rows
T.refresh(["BTC-USDT"], fetch=lambda *a: (_ for _ in ()).throw(RuntimeError("x")), now=2000.0, sleep=lambda s: None)
assert T._CACHE["data"]["BTC|SPOT"]["5m"] == [[1700000300000, 1.0, 2.0], [1700000600000, 5.0, 3.0]]
c = T.cfg()["BTC|SPOT"]
assert c["5m"] == {"t0": 1700000300000, "dt": 300000, "i": [0, 1], "b": [1.0, 5.0], "s": [2.0, 3.0]}, c["5m"]
assert c["1H"]["dt"] == 3_600_000 and c["1D"]["dt"] == 86_400_000
assert T._sig(123456.789) == 123500.0 and T.MAX_COINS * len(T.PERIODS) <= 24
# the worker cap: only the first MAX_COINS coins are fetched
T._CACHE.update({"t": 0.0, "data": {}})
calls.clear()
T.refresh(["C%d-USDT" % i for i in range(20)], fetch=fetch, now=5000.0, sleep=lambda s: None)
assert len({c_[0] for c_ in calls}) == T.MAX_COINS
print("ok taker flow")
