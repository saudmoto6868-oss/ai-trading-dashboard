"""System check (owner 2026-12-04: "finish everything" - the sandbox cannot see the live server, so the app checks itself and says in
Arabic what works and what to fix). Shown on the Strategy Ledger page. Each check -> {name, ok (True / False / None = not yet), detail}.

  1. GitHub permanent memory (modules/gh_store.py): token set, the token can read the repo, the data-store branch exists, last save / error.
  2. Footprint recorder (FOOTPRINT_SERVER_URL): the server calls <url>/health and reports the symbols and since when it records.
  3. OKX taker buy / sell (modules/taker_flow.py): last good fetch, series held, last error.
  4. Background scan (modules/page_bg.py): when it last finished.
  5. Strategy ledger: signals, graded, waiting.
  0. Code version: the server's commit vs GitHub main (modules/version_check.py) - merged but not running = Reboot.
Network calls are injectable (get / gh_req) for tests. Read-only: nothing is written anywhere."""
from __future__ import annotations

import time


def _ago(ts: float) -> str:
    if not ts:
        return "—"
    m = int((time.time() - ts) / 60)
    return "من أقل من دقيقة" if m < 1 else f"من {m} دقيقة" if m < 120 else f"من {m // 60} ساعة"


def check_version(get=None) -> dict:
    from modules import version_check as V
    v = V.check(get)
    return {"name": "نسخة الكود اللي شغالة على السيرفر", "ok": v["ok"], "detail": v["detail_ar"]}


def check_store(gh_req=None) -> dict:
    from modules import gh_store as G
    name = "الذاكرة الدايمة على GitHub (فرع data-store)"
    c = G.cfg()
    if not c["token"]:
        return {"name": name, "ok": False, "detail": "DATA_STORE_TOKEN مش متحط في Streamlit Secrets. الخطوات في docs/DATA_STORE.md."}
    try:
        h = G._Http(c, gh_req)
        repo = h.r("GET", "")
        if repo is None:
            return {"name": name, "ok": False, "detail": G.hint_ar("404")}
        ref = h.r("GET", f"/git/ref/heads/{c['branch']}")
    except Exception as e:
        return {"name": name, "ok": False, "detail": G.hint_ar(f"{type(e).__name__}: {e}")}
    st = G.status()
    if st.get("err"):
        return {"name": name, "ok": False, "detail": "المفتاح بيقرا الريبو، بس آخر حفظ فشل: " + st.get("hint_ar", "")}
    if not ref:
        return {"name": name, "ok": None, "detail": "المفتاح شغال، والفرع لسه ماتعملش: دوس «احفظ على GitHub دلوقتي» تحت (أو استنى ربع ساعة)."}
    return {"name": name, "ok": True, "detail": "شغال. آخر حفظ من السيرفر ده " + _ago(st.get("last_push", 0)) + "."}


def check_recorder(get=None) -> dict:
    name = "مسجّل الفوت برينت (FOOTPRINT_SERVER_URL)"
    try:
        from modules.workspace import _fp_server
        url = _fp_server()
    except Exception:
        url = ""
    if not url:
        return {"name": name, "ok": False, "detail": "FOOTPRINT_SERVER_URL مش متحط (لازم يبدأ بـ https). الخطوات في docs/HOSTING_RECORDER.md."}
    if get is None:
        import requests
        get = lambda u: requests.get(u, timeout=8)  # noqa: E731
    try:
        r = get(url.rstrip("/") + "/health")
        j = r.json() if getattr(r, "status_code", 200) == 200 else None
    except Exception as e:
        msg = str(e)
        why = ("الاسم مش بيوصل لسيرفر (DuckDNS أو IP غلط)" if "Name or service" in msg or "resolve" in msg.lower() else
               "السيرفر مش بيرد (البورتات 80 / 443 مقفولة في Oracle، أو Caddy واقف)" if "timed out" in msg.lower() or "refused" in msg.lower() else
               "شهادة HTTPS لسه مااتعملتش (استنى دقيقة ونفّذ sudo systemctl restart caddy)" if "ssl" in msg.lower() or "certificate" in msg.lower() else msg[:120])
        return {"name": name, "ok": False, "detail": f"{url} مش بيرد: {why}."}
    if not j or not j.get("ok"):
        return {"name": name, "ok": False, "detail": f"{url}/health رد بحاجة غريبة: {str(j)[:120]}"}
    syms = ", ".join(j.get("symbols", [])[:8])
    return {"name": name, "ok": True, "detail": f"شغال. بيسجل: {syms}."}


def check_taker() -> dict:
    from modules import taker_flow as T
    name = "بيانات الشراء / البيع الحقيقية من OKX (لوحة CVD)"
    s = T.status()
    if s["last_ok"] and time.time() - s["last_ok"] < 1800:
        complete = s["tried"] > 0 and s["got"] == s["tried"] and not s["err"]
        if complete:
            return {"name": name, "ok": True, "detail": f"شغال: {s['got']} من {s['tried']} سلسلة اتجابت {_ago(s['last_ok'])}."}
        extra = f" · آخر غلط: {s['err']}" if s["err"] else ""
        return {"name": name, "ok": False, "detail": f"وصلت بيانات جزئية: {s['got']} من {s['tried']} سلسلة {_ago(s['last_ok'])}{extra}."}
    if s["err"]:
        return {"name": name, "ok": False, "detail": "OKX رفض الطلب: " + s["err"] + " - ابعت الرسالة دي لـ Claude."}
    return {"name": name, "ok": None, "detail": "لسه ماتجابتش: بتتجاب مع مسح الخلفية (افتح الـ Workspace واستنى دقيقتين)."}


def check_scan() -> dict:
    name = "مسح الخلفية (السكانر + الدفتر + الحفظ)"
    try:
        from modules.page_bg import _scan_store
        p = (_scan_store() or {}).get("payload") or {}
    except Exception:
        p = {}
    if not p.get("built"):
        return {"name": name, "ok": None, "detail": "لسه مااشتغلش على السيرفر ده: بيبدأ لما حد يفتح الـ Workspace."}
    errs = p.get("errs") or []
    if errs:
        return {"name": name, "ok": False, "detail": "آخر دورة خلصت " + _ago(p["built"]) + f" لكن فيها {len(errs)} خطأ: " + "; ".join(map(str, errs[:2]))}
    return {"name": name, "ok": True, "detail": "آخر دورة خلصت " + _ago(p["built"]) + " من غير أخطاء."}


def check_ledger() -> dict:
    from modules import signal_ledger as SL
    sigs = SL.all_signals()
    g = sum(1 for s in sigs if s.get("status") == "graded")
    w = sum(1 for s in sigs if s.get("status") == "pending")
    return {"name": "دفتر الاستراتيجيات", "ok": True if sigs else None,
            "detail": f"{len(sigs)} إشارة: {g} اتقيّمت، {w} مستنية." if sigs else "لسه فاضي: بيتملى من السكانر والشارت."}


def run(get=None, gh_req=None, ver_get=None) -> list:
    out = []
    for f in (lambda: check_version(ver_get), lambda: check_store(gh_req), lambda: check_recorder(get), check_taker, check_scan, check_ledger):
        try:
            out.append(f())
        except Exception as e:   # a check must never break the page
            out.append({"name": "فحص", "ok": False, "detail": f"{type(e).__name__}: {e}"[:160]})
    return out
