"""Permanent memory on GitHub (owner 2026-12-04: "one permanent place every strategy, idea, the brain and every agent can reach").

Where: branch `data-store` of this repo (DATA_STORE_REPO / DATA_STORE_BRANCH). Streamlit Cloud wipes the app's disk on every restart, so the
signal ledger, the trade journal and its lessons lived only until the next reboot. The background worker (modules/page_bg.py) now:
  * restore(): on the first pass after a (re)start, downloads every file it does not have locally from the branch;
  * sync():    at most every SYNC_S, writes ONE snapshot commit (no parent) with the current files + a per-strategy summary + INDEX.md.
Rules: a snapshot never deletes a file - entries missing locally keep their remote blob; nothing is pushed until restore() has run once
(so an empty disk after a reboot can never overwrite the store); no history is kept on that branch (one commit, force-updated), so the
repo does not grow by megabytes every 15 minutes. Readers: the brain job (GitHub Actions) and agents use `git show origin/data-store:<path>`.
Token: DATA_STORE_TOKEN (fine-grained, this repo, Contents: read and write) in Streamlit Secrets / env. Without it nothing happens."""
from __future__ import annotations

import base64
import hashlib
import json
import os
import threading
import time
from pathlib import Path

API = "https://api.github.com"
SYNC_S = 900
_lock = threading.Lock()
_state = {"restored": False, "last_push": 0.0, "last_hash": "", "err": ""}


def _secret(name: str, default: str = "") -> str:
    v = os.environ.get(name, "")
    if not v:
        try:
            import streamlit as st
            v = str(st.secrets.get(name, "") or "")
        except Exception:
            v = ""
    return v or default


def cfg() -> dict:
    return {"token": _secret("DATA_STORE_TOKEN"), "repo": _secret("DATA_STORE_REPO", "saudmoto6868-oss/ai-trading-dashboard"),
            "branch": _secret("DATA_STORE_BRANCH", "data-store")}


def files() -> dict:
    """store path -> local Path. Imported lazily so the module costs nothing when unused."""
    from modules import signal_ledger, trade_journal
    out = {"ledger/signals.json": Path(signal_ledger.PATH), "journal/trades.json": Path(trade_journal.PATH)}
    try:
        from modules import trade_learning
        out["journal/lessons.json"] = Path(trade_learning.LESSONS)
    except Exception:
        pass
    return out


class _Http:
    """Tiny GitHub REST client; `req` is swappable in tests."""

    def __init__(self, c: dict, req=None):
        self.c = c
        self.req = req or self._req

    def _req(self, method, path, body=None, raw=False):
        import requests
        h = {"Authorization": "Bearer " + self.c["token"], "Accept": "application/vnd.github.raw" if raw else "application/vnd.github+json",
             "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "ai-trading-dashboard-store"}
        r = requests.request(method, API + path, headers=h, json=body, timeout=30)
        if r.status_code == 404:
            return None
        r.raise_for_status()
        return r.content if raw else (r.json() if r.content else {})

    def r(self, method, path, body=None, raw=False):
        return self.req(method, f"/repos/{self.c['repo']}{path}", body, raw)


def _remote_tree(h: _Http):
    """({path: blob sha} of the branch's current snapshot, branch exists?)."""
    ref = h.r("GET", f"/git/ref/heads/{h.c['branch']}")
    if not ref:
        return {}, False
    commit = h.r("GET", f"/git/commits/{ref['object']['sha']}")
    tree = h.r("GET", f"/git/trees/{commit['tree']['sha']}?recursive=1") or {}
    return {e["path"]: e["sha"] for e in tree.get("tree", []) if e.get("type") == "blob"}, True


def merge(sp: str, remote: bytes, local: bytes):
    """Both copies exist: union by record id. Ledger: a graded / lost record beats a pending one (local wins a tie). Journal: local wins.
    Other files (lessons are rebuilt anyway): keep local. None = leave the local file as it is."""
    if sp not in ("ledger/signals.json", "journal/trades.json"):
        return None
    try:
        r, l_ = json.loads(remote or b"{}"), json.loads(local or b"{}")
    except Exception:
        return None
    if not isinstance(r, dict) or not isinstance(l_, dict):
        return None
    out = dict(r)
    for k, v in l_.items():
        if sp == "ledger/signals.json" and k in r and r[k].get("status") != "pending" and v.get("status") == "pending":
            continue
        out[k] = v
    return json.dumps(out, ensure_ascii=False, separators=(",", ":")).encode()


def restore(req=None, force: bool = False) -> int:
    """Download every store file missing on this disk. Returns how many were written. Marks the store safe to push only on success."""
    c = cfg()
    if not c["token"]:
        return 0
    with _lock:
        if _state["restored"] and not force:
            return 0
    h = _Http(c, req)
    n = 0
    try:
        remote, _ = _remote_tree(h)
        for sp, lp in files().items():
            if sp not in remote:
                continue
            data = h.r("GET", f"/contents/{sp}?ref={c['branch']}", raw=True)
            if not data:
                continue
            lp.parent.mkdir(parents=True, exist_ok=True)
            if lp.exists():   # something was written locally before the restore finished: merge record by record, never drop the remote history
                merged = merge(sp, data, lp.read_bytes())
                if merged is None:
                    continue
                data = merged
            lp.write_bytes(data)
            n += 1
        with _lock:
            _state["restored"] = True
            _state["err"] = ""
    except Exception as e:   # network / auth trouble: try again next pass; never push meanwhile
        with _lock:
            _state["err"] = f"restore: {type(e).__name__}: {e}"[:300]
    return n


def summary() -> dict:
    """Per-strategy conclusions for readers that do not want the raw ledger (the brain, agents)."""
    from modules import signal_ledger as SL
    st = SL.stats(by="src")
    return {"updated_utc": time.strftime("%Y-%m-%d %H:%M", time.gmtime()), "rules": "n<10 collecting, 10-29 lean (NOT evidence), >=30 evidence only if the "
            "lower bound stays positive after %.2fR costs; advice is a suggestion, never applied automatically" % SL.COST_R,
            "strategies": {k: {**{x: r.get(x) for x in ("n", "signals", "level", "best_style", "reach", "sl_pct", "mfe_avg", "mae_avg", "best_cell")},
                               "best": r.get(r.get("best_style") or "split"), "advice_en": SL.advice(r), "advice_ar": SL.advice(r, ar=True)} for k, r in st.items()},
            "ranking": [k for k, _ in SL.ranking()]}


INDEX = """# data-store: the permanent memory (read me first)

Written by the app's background worker (modules/gh_store.py) - one snapshot commit, replaced every ~15 min. Do not commit here by hand.
Read it from any clone: `git fetch origin data-store && git show origin/data-store:<path>`.

| path | what |
|---|---|
| ledger/summary.json | per strategy: trades, level (collecting / lean / evidence), best exit style, how often each target is reached, advice (EN + AR), ranking |
| ledger/signals.json | every strategy's plans with the candle replay (fill, targets / stop in order, MFE / MAE, stop hunt, best entry, stop x target grid, lessons) - modules/signal_ledger.py |
| journal/trades.json | the trade journal (modules/trade_journal.py) |
| journal/lessons.json | lesson candidates from the journal (modules/trade_learning.py) |

Rules: under 30 trades nothing is evidence; costs are taken off; nothing here changes a strategy by itself - a change goes through the lab and the owner.

# ذاكرة المشروع الدائمة (اقرأني الأول)
بيكتبها السيرفر كل ربع ساعة تقريبًا. ملخص كل استراتيجية في ledger/summary.json، والصفقات بتحليلها في ledger/signals.json، والجورنال في journal/.
تحت 30 صفقة مفيش دليل؛ التكاليف مخصومة؛ مفيش حاجة هنا بتغيّر استراتيجية لوحدها.
"""


def sync(req=None, now: float | None = None, force: bool = False) -> bool:
    """Push one snapshot when something changed and SYNC_S has passed. True when a commit was written."""
    c = cfg()
    now = time.time() if now is None else now
    if not c["token"]:
        return False
    with _lock:
        if not _state["restored"] or (not force and now - _state["last_push"] < SYNC_S):
            return False
    local = {sp: lp.read_bytes() for sp, lp in files().items() if lp.exists()}   # may be empty on a brand-new app: the branch is still created (INDEX + summary) so it visibly works
    try:
        local["ledger/summary.json"] = json.dumps(summary(), ensure_ascii=False, indent=1).encode()
    except Exception:
        pass
    local["INDEX.md"] = INDEX.encode()
    digest = hashlib.sha1(b"".join(k.encode() + hashlib.sha1(v).digest() for k, v in sorted(local.items()) if k != "ledger/summary.json")).hexdigest()
    with _lock:
        if digest == _state["last_hash"] and not force:
            _state["last_push"] = now
            return False
    h = _Http(c, req)
    try:
        remote, exists = _remote_tree(h)
        tree = dict(remote)   # never delete: start from the remote snapshot
        for sp, data in local.items():
            b = h.r("POST", "/git/blobs", {"content": base64.b64encode(data).decode(), "encoding": "base64"})
            tree[sp] = b["sha"]
        t = h.r("POST", "/git/trees", {"tree": [{"path": p, "mode": "100644", "type": "blob", "sha": s} for p, s in sorted(tree.items())]})
        cm = h.r("POST", "/git/commits", {"message": "data-store snapshot " + time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(now)), "tree": t["sha"], "parents": []})
        if exists:
            h.r("PATCH", f"/git/refs/heads/{c['branch']}", {"sha": cm["sha"], "force": True})
        else:
            h.r("POST", "/git/refs", {"ref": f"refs/heads/{c['branch']}", "sha": cm["sha"]})
        with _lock:
            _state.update(last_push=now, last_hash=digest, err="")
        return True
    except Exception as e:
        with _lock:
            _state["err"] = f"sync: {type(e).__name__}: {e}"[:300]
            _state["last_push"] = now   # do not hammer GitHub: next try after SYNC_S
        return False


def hint_ar(err: str) -> str:
    """The error in plain Arabic, with what to change."""
    e = str(err or "")
    if not e:
        return ""
    if "401" in e:
        return "المفتاح غلط أو انتهى: اعمل مفتاح جديد وحطه في DATA_STORE_TOKEN."
    if "403" in e:
        return "المفتاح مالوش صلاحية كتابة: في إعدادات المفتاح اختار Contents: Read and write، وتأكد إنه على ريبو ai-trading-dashboard."
    if "404" in e:
        return "الريبو مش ظاهر للمفتاح: تأكد إن المفتاح مختار له ريبو ai-trading-dashboard (Only select repositories)."
    if "422" in e:
        return "GitHub رفض الطلب (422): ابعت الرسالة دي لـ Claude."
    return "مشكلة اتصال بـ GitHub، هيحاول تاني لوحده: " + e[:120]


def status() -> dict:
    with _lock:
        st = {"configured": bool(cfg()["token"]), **dict(_state)}
    st["hint_ar"] = hint_ar(st.get("err"))
    return st
