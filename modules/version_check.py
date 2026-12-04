"""Is the running app the newest merged code? (owner 2026-12-04: "everything merges, but many merged indicators are not there").

After a merge to main, Streamlit Cloud needs a few minutes and sometimes a Reboot before the server runs the new code; until then every
merged feature is "missing". This compares the server's own commit with GitHub main (public repo, no key; one call cached 10 min) and
says it in Arabic, on the Workspace build label and in the System check. Read-only. Network call injectable (get) for tests."""
from __future__ import annotations

import re
import subprocess
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TTL_S = 600
_lock = threading.Lock()
_CACHE: dict = {"t": 0.0, "v": None}


def running() -> str:
    """Full commit sha of the running code ('' if unknown)."""
    try:
        r = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), capture_output=True, text=True, timeout=3)
        v = r.stdout.strip()
        if r.returncode == 0 and re.fullmatch(r"[0-9a-f]{40}", v):
            return v
    except Exception:
        pass
    try:
        g = ROOT / ".git"
        h = (g / "HEAD").read_text().strip()
        if h.startswith("ref:"):
            h = (g / h.split(" ", 1)[1].strip()).read_text().strip()
        return h if re.fullmatch(r"[0-9a-f]{40}", h) else ""
    except Exception:
        return ""


def _repo() -> str:
    try:
        from modules.gh_store import cfg
        return cfg()["repo"]
    except Exception:
        return "saudmoto6868-oss/ai-trading-dashboard"


def check(get=None, run_sha: str | None = None) -> dict:
    """{running, main, behind (int | None), ok (True / False / None), detail_ar}. behind = merged commits the server does not run yet.
    Always asks GitHub (use cached() / kick() from the page). The answer is stored for cached()."""
    sha = running() if run_sha is None else run_sha
    out = {"running": sha[:7], "main": "", "behind": None, "ok": None, "detail_ar": ""}
    if not sha:
        out["detail_ar"] = "مش عارف أقرا رقم النسخة اللي شغالة على السيرفر."
        return out
    if get is None:
        import requests
        get = lambda u: requests.get(u, timeout=5, headers={"Accept": "application/vnd.github+json"})  # noqa: E731
    try:
        r = get(f"https://api.github.com/repos/{_repo()}/compare/{sha}...main")
        if getattr(r, "status_code", 200) == 404:
            out.update(ok=False, detail_ar=f"النسخة الشغالة ({sha[:7]}) مش موجودة على main على GitHub: السيرفر شغال من فرع تاني. في Streamlit Cloud خلي الفرع main.")
        else:
            j = r.json()
            n = int(j.get("ahead_by", 0))
            out["main"] = ((j.get("commits") or [{}])[-1].get("sha") or "")[:7] if n else sha[:7]
            out["behind"] = n
            if n == 0:
                out.update(ok=True, detail_ar=f"السيرفر شغال آخر نسخة ({sha[:7]}).")
            else:
                out.update(ok=False, detail_ar=f"السيرفر شغال نسخة قديمة ({sha[:7]}): فيه {n} تعديل اتدمج ومش شغال لسه. "
                                                "افتح Streamlit Cloud ← Manage app ← Reboot app، واستنى دقيقتين، وبعدين Ctrl+Shift+R.")
    except Exception as e:
        out["detail_ar"] = f"مقدرتش أقارن بـ GitHub ({type(e).__name__})."
    with _lock:
        _CACHE.update(t=time.time(), v=out)
    return out


def cached() -> dict | None:
    """Last result without any network call (for building the page)."""
    with _lock:
        return _CACHE["v"]


def kick() -> None:
    """Refresh in a background thread when the stored answer is older than TTL_S (never blocks the page)."""
    with _lock:
        if time.time() - _CACHE["t"] < TTL_S:
            return
        _CACHE["t"] = time.time()   # one refresh at a time
    threading.Thread(target=check, daemon=True).start()


def banner() -> str:
    """Arabic warning for the top of the app when the server runs old code ('' otherwise). Starts a background refresh; never waits."""
    try:
        kick()
        v = cached() or {}
        return v.get("detail_ar", "") if v.get("behind") else ""
    except Exception:
        return ""
