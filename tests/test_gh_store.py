"""modules/gh_store.py against an in-memory fake GitHub (git data API + raw contents). No network. Mock data only.
Run: PYTHONPATH=. python3 tests/test_gh_store.py"""
import base64
import hashlib
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
tmp = tempfile.mkdtemp()
os.environ.update(SIGNAL_LEDGER_PATH=os.path.join(tmp, "l", "signals.json"), TRADE_JOURNAL_PATH=os.path.join(tmp, "j", "trades.json"),
                  TRADE_LESSONS_PATH=os.path.join(tmp, "j", "lessons.json"), DATA_STORE_TOKEN="t", DATA_STORE_REPO="o/r", DATA_STORE_BRANCH="data-store")
from modules import gh_store as G  # noqa: E402
from modules import signal_ledger as SL  # noqa: E402


class FakeGH:
    def __init__(self):
        self.objs, self.refs, self.calls, self.down = {}, {}, [], False

    def _sha(self, o):
        s = hashlib.sha1(json.dumps(o, sort_keys=True, default=str).encode()).hexdigest()
        self.objs[s] = o
        return s

    def req(self, method, path, body=None, raw=False):
        self.calls.append((method, path))
        if self.down:
            raise ConnectionError("github down")
        assert path.startswith("/repos/o/r"), path
        p = path[len("/repos/o/r"):]
        if method == "GET" and p.startswith("/git/ref/heads/"):
            s = self.refs.get(p.split("/git/ref/heads/")[1])
            return {"object": {"sha": s}} if s else None
        if method == "GET" and p.startswith("/git/commits/"):
            return {"tree": {"sha": self.objs[p.split("/")[-1]]["tree"]}}
        if method == "GET" and p.startswith("/git/trees/"):
            t = self.objs[p.split("/")[-1].split("?")[0]]
            return {"tree": [{"path": e["path"], "sha": e["sha"], "type": "blob"} for e in t["tree"]]}
        if method == "GET" and p.startswith("/contents/"):
            path_, ref = p[len("/contents/"):].split("?ref=")
            t = self.objs[self.objs[self.refs[ref]]["tree"]]
            e = next((e for e in t["tree"] if e["path"] == path_), None)
            return base64.b64decode(self.objs[e["sha"]]["content"]) if e else None
        if method == "POST" and p == "/git/blobs":
            return {"sha": self._sha({"content": body["content"]})}
        if method == "POST" and p == "/git/trees":
            return {"sha": self._sha({"tree": body["tree"]})}
        if method == "POST" and p == "/git/commits":
            assert body["parents"] == []   # one snapshot, no history
            return {"sha": self._sha({"tree": body["tree"], "m": body["message"]})}
        if method == "PATCH" and p.startswith("/git/refs/heads/"):
            b = p.split("/git/refs/heads/")[1]
            assert b in self.refs and body["force"] is True
            self.refs[b] = body["sha"]
            return {}
        if method == "POST" and p == "/git/refs":
            b = body["ref"].split("refs/heads/")[1]
            assert b not in self.refs
            self.refs[b] = body["sha"]
            return {}
        raise AssertionError((method, p))

    def file(self, path):
        t = self.objs[self.objs[self.refs["data-store"]]["tree"]]
        e = next((e for e in t["tree"] if e["path"] == path), None)
        return base64.b64decode(self.objs[e["sha"]]["content"]) if e else None


def reset():
    G._state.update(restored=False, last_push=0.0, last_hash="", err="")


gh = FakeGH()
F = G.files()
# 0) a brand-new app with no data yet still creates the branch (INDEX.md) once restore has run
gh0 = FakeGH()
G.restore(req=gh0.req)
assert G.sync(req=gh0.req, now=5000) is True and b"read me first" in gh0.file("INDEX.md") and gh0.file("ledger/signals.json") is None
reset()
# 1) no push before restore has run once (an empty disk after a reboot must never overwrite the store)
SL.record(dict(src="kzs", symbol="BTC-USDT", tf="1h", dir="long", entry=100, sl=98, tps=[102], t0=1_700_000_000_000))
assert G.sync(req=gh.req, now=1000) is False and not gh.refs
# 2) first start: nothing remote, restore marks safe, sync creates the branch with ledger + summary + INDEX
assert G.restore(req=gh.req) == 0 and G._state["restored"]
assert G.sync(req=gh.req, now=1000) is True and "data-store" in gh.refs
assert json.loads(gh.file("ledger/signals.json")) and b"read me first" in gh.file("INDEX.md")
summ = json.loads(gh.file("ledger/summary.json"))
assert "kzs" in summ["strategies"] and "rules" in summ and summ["strategies"]["kzs"]["advice_ar"]
# 3) unchanged / too soon: no new commit
n0 = len([c for c in gh.calls if c[1].endswith("/git/commits")])
assert G.sync(req=gh.req, now=1100) is False and G.sync(req=gh.req, now=1000 + G.SYNC_S + 1) is False
assert len([c for c in gh.calls if c[1].endswith("/git/commits")]) == n0
# 4) a journal file appears; the push keeps the ledger and adds the journal
F["journal/trades.json"].parent.mkdir(parents=True, exist_ok=True)
F["journal/trades.json"].write_text('{"t1": {"id": "t1"}}')
assert G.sync(req=gh.req, now=1000 + 3 * G.SYNC_S) is True   # 15 min after the last check
assert gh.file("journal/trades.json") == b'{"t1": {"id": "t1"}}' and gh.file("ledger/signals.json")
# 5) reboot: the disk is empty -> restore downloads both files, byte for byte
ledger_bytes = F["ledger/signals.json"].read_bytes()
for lp in F.values():
    if lp.exists():
        lp.unlink()
reset()
assert G.restore(req=gh.req) == 2
assert F["ledger/signals.json"].read_bytes() == ledger_bytes and F["journal/trades.json"].read_text() == '{"t1": {"id": "t1"}}'
# 6) never delete: the journal is gone locally, a push keeps the remote copy
F["journal/trades.json"].unlink()
SL.record(dict(src="gann", symbol="ETH-USDT", tf="1h", dir="short", entry=100, sl=102, tps=[97], t0=1_700_000_000_000))
assert G.sync(req=gh.req, now=10_000, force=True) is True
assert gh.file("journal/trades.json") == b'{"t1": {"id": "t1"}}' and b"gann" in gh.file("ledger/signals.json")
# 7) GitHub down during restore: not marked safe, so nothing is pushed
reset()
gh.down = True
assert G.restore(req=gh.req) == 0 and not G._state["restored"] and "restore" in G._state["err"]
gh.down = False
assert G.sync(req=gh.req, now=20_000, force=True) is False
# 8) no token: nothing at all
os.environ["DATA_STORE_TOKEN"] = ""
reset()
calls = len(gh.calls)
assert G.restore(req=gh.req) == 0 and G.sync(req=gh.req, now=30_000, force=True) is False and len(gh.calls) == calls
assert G.status()["configured"] is False
# 9) a record written locally BEFORE the restore finished is merged with the remote history (not skipped, not overwritten)
os.environ["DATA_STORE_TOKEN"] = "t"
reset()
remote_ids = set(json.loads(gh.file("ledger/signals.json")))
for lp in F.values():
    if lp.exists():
        lp.unlink()
SL.record(dict(src="harmonic", symbol="SOL-USDT", tf="4h", dir="long", entry=10, sl=9, tps=[12], t0=1_700_000_000_000))
G.restore(req=gh.req)
got = json.loads(F["ledger/signals.json"].read_text())
assert remote_ids <= set(got) and any(v["src"] == "harmonic" for v in got.values()), (remote_ids, list(got))
# graded beats pending on the same id
rid = next(iter(remote_ids))
m = json.loads(G.merge("ledger/signals.json", json.dumps({rid: {"status": "graded", "x": 1}}).encode(), json.dumps({rid: {"status": "pending"}}).encode()))
assert m[rid]["status"] == "graded"
assert G.merge("journal/lessons.json", b"{}", b"{}") is None
assert "صلاحية كتابة" in G.hint_ar("sync: HTTPError: 403 Client Error") and "غلط" in G.hint_ar("401 Unauthorized") and G.hint_ar("") == ""
print("ok gh store")
