"""modules/system_check.py with fake network (no real calls). Mock data only.
Run: PYTHONPATH=. python3 tests/test_system_check.py"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["SIGNAL_LEDGER_PATH"] = os.path.join(tempfile.mkdtemp(), "s.json")
from modules import system_check as SC  # noqa: E402
from modules import gh_store as G  # noqa: E402
from modules import taker_flow as T  # noqa: E402
from modules import page_bg as PB  # noqa: E402

# GitHub store
os.environ["DATA_STORE_TOKEN"] = ""
r = SC.check_store()
assert r["ok"] is False and "DATA_STORE_TOKEN" in r["detail"]
os.environ["DATA_STORE_TOKEN"] = "t"


def gh(branch=True, fail=None):
    def req(method, path, body=None, raw=False):
        if fail:
            raise RuntimeError(fail)
        if path.endswith("/git/ref/heads/data-store"):
            return {"object": {"sha": "x"}} if branch else None
        return {"full_name": "o/r"}
    return req


assert SC.check_store(gh_req=gh(branch=False))["ok"] is None and "الفرع لسه" in SC.check_store(gh_req=gh(branch=False))["detail"]
assert SC.check_store(gh_req=gh())["ok"] is True
r = SC.check_store(gh_req=gh(fail="401 Client Error: Unauthorized"))
assert r["ok"] is False and "المفتاح غلط" in r["detail"]
assert "صلاحية كتابة" in SC.check_store(gh_req=gh(fail="403 Client Error"))["detail"]
G._state["err"] = "sync: HTTPError: 403 Client Error"
assert SC.check_store(gh_req=gh())["ok"] is False
G._state["err"] = ""


# recorder
class Resp:
    def __init__(self, j, code=200):
        self.j, self.status_code = j, code

    def json(self):
        return self.j


os.environ["FOOTPRINT_SERVER_URL"] = ""
assert SC.check_recorder()["ok"] is False and "FOOTPRINT_SERVER_URL" in SC.check_recorder()["detail"]
os.environ["FOOTPRINT_SERVER_URL"] = "https://six8fp.duckdns.org"
assert SC.check_recorder(get=lambda u: Resp({"ok": True, "symbols": ["BTC-USDT", "ETH-USDT"]}))["ok"] is True
assert "BTC-USDT" in SC.check_recorder(get=lambda u: Resp({"ok": True, "symbols": ["BTC-USDT"]}))["detail"]


def boom(msg):
    def f(u):
        raise ConnectionError(msg)
    return f


assert "البورتات" in SC.check_recorder(get=boom("Read timed out"))["detail"]
assert "DuckDNS" in SC.check_recorder(get=boom("Failed to resolve host"))["detail"]
assert "HTTPS" in SC.check_recorder(get=boom("SSL: CERTIFICATE_VERIFY_FAILED"))["detail"]
assert SC.check_recorder(get=lambda u: Resp({"error": "x"}, 502))["ok"] is False

# OKX taker
T._CACHE.update(ok_t=0.0, err="", tried=0, got=0, data={})
assert SC.check_taker()["ok"] is None
T._CACHE.update(err="BTC SPOT 5m: HTTPError: 403")
assert SC.check_taker()["ok"] is False and "403" in SC.check_taker()["detail"]
import time  # noqa: E402
T._CACHE.update(ok_t=time.time(), tried=24, got=20, err="ETH SPOT 1D: HTTPError: 429")
r = SC.check_taker()
assert r["ok"] is False and "20 من 24" in r["detail"], r
T._CACHE.update(ok_t=time.time(), tried=24, got=24, err="")
assert SC.check_taker()["ok"] is True and "24 من 24" in SC.check_taker()["detail"]

# a completed scan with errors must not be shown as fully healthy
old_scan = PB._scan_store
PB._scan_store = lambda: {"payload": {"built": time.time(), "errs": ["OKX timeout", "Yahoo 429"]}}
r = SC.check_scan()
assert r["ok"] is False and "2 خطأ" in r["detail"], r
PB._scan_store = lambda: {"payload": {"built": time.time(), "errs": []}}
assert SC.check_scan()["ok"] is True
PB._scan_store = old_scan

# all together never raises, one row per check
# code version vs GitHub main (modules/version_check.py): merged but not running -> "Reboot"
from modules import version_check as V  # noqa: E402
S = "a" * 40
v = V.check(get=lambda u: Resp({"ahead_by": 3, "commits": [{"sha": "b" * 40}]}), run_sha=S)
assert v["ok"] is False and v["behind"] == 3 and "Reboot" in v["detail_ar"] and v["main"] == "bbbbbbb", v
assert V.cached()["behind"] == 3
v = V.check(get=lambda u: Resp({"ahead_by": 0, "commits": []}), run_sha=S)
assert v["ok"] is True and v["behind"] == 0
v = V.check(get=lambda u: Resp({}, 404), run_sha=S)
assert v["ok"] is False and "فرع" in v["detail_ar"]
def _boom(u):
    raise OSError("blocked")
assert V.check(get=_boom, run_sha=S)["ok"] is None
assert V.check(get=lambda u: 1 / 0, run_sha="")["ok"] is None   # unknown running sha: no call, no crash
from modules.version_check import banner  # noqa: E402
V._CACHE.update(t=__import__("time").time(), v={"behind": 2, "detail_ar": "x"})
assert banner() == "x"
V._CACHE.update(v={"behind": 0, "detail_ar": "ok"})
assert banner() == ""

rows = SC.run(get=lambda u: Resp({"ok": True, "symbols": []}), gh_req=gh(), ver_get=lambda u: Resp({"ahead_by": 0}))
assert len(rows) == 6 and all({"name", "ok", "detail"} <= set(x) for x in rows)
print("ok system check")
