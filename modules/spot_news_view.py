"""Spot news as a dense list (owner 2026-12-11): one row per headline with source, relevance chip and time.
Read-only; the account list and its add / delete controls stay in spot_page.py. Pure HTML."""
from __future__ import annotations

import html as _h

from modules.spot_library_view import A, BG, D, L, P, RED, T

CSS = f"""<style>*{{box-sizing:border-box}}html,body{{margin:0;background:{BG};color:{T};font-family:Inter,Segoe UI,Tahoma,Arial,sans-serif;font-size:12px}}
.top{{display:flex;gap:10px;flex-wrap:wrap;padding:8px;border-bottom:1px solid {L}}}
.st{{background:{P};border:1px solid {L};border-radius:4px;padding:6px 10px;min-width:130px}} .st b{{display:block;font-size:17px;color:{A};font-variant-numeric:tabular-nums}}
.st span{{font-size:10px;color:{D};letter-spacing:.05em;text-transform:uppercase}}
.row{{display:grid;grid-template-columns:120px 1fr auto;gap:8px;align-items:center;padding:6px 8px;border-bottom:1px solid {L}}}
.row:hover{{background:{P}}} .src{{color:{D};font-size:11px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.ttl{{color:{T};text-decoration:none;font-size:13px;line-height:1.5}} .ttl:hover{{color:{A}}}
.chip{{border:1px solid {A};color:{A};border-radius:10px;padding:1px 7px;font-size:10px;white-space:nowrap}}
.chip.dim{{border-color:{L};color:{D}}} .when{{color:{D};font-size:10px;direction:ltr;white-space:nowrap}}
.empty{{padding:14px 8px;color:{D}}}</style>"""


def _rel(i: dict, keys) -> bool:
    text = (str(i.get("title", "")) + " " + str(i.get("summary", ""))).lower()
    return any(k in text for k in keys)


def render(items: list[dict], keys, labels: dict, note: str = "") -> str:
    """items: rss_news.fetch rows. keys: the page's KEYWORDS. labels: short Arabic / English strings for the page language."""
    rel = [i for i in items if _rel(i, keys)]
    shown = (rel or items)[:15]
    srcs = len({i.get("source", "") for i in items if i.get("source")})
    stats = "".join(f'<div class="st"><b>{v}</b><span>{_h.escape(k)}</span></div>' for k, v in [
        (labels["total"], len(items)), (labels["rel"], len(rel)), (labels["sources"], srcs)])
    if not items:
        body = f'<div class="empty">{_h.escape(labels["none"])}</div>'
    else:
        rows = []
        for i in shown:
            link = _h.escape(str(i.get("link") or i.get("url") or "#"), quote=True)
            chip = f'<span class="chip">{_h.escape(labels["rel_chip"])}</span>' if _rel(i, keys) else f'<span class="chip dim">{_h.escape(labels["other_chip"])}</span>'
            when = _h.escape(str(i.get("published") or i.get("date") or "")[:16])
            rows.append(f'<div class="row"><div class="src">{_h.escape(str(i.get("source", "")))}</div>'
                        f'<a class="ttl" href="{link}" target="_blank" rel="noopener">{_h.escape(str(i.get("title", "")))}</a>'
                        f'<div>{chip} <span class="when">{when}</span></div></div>')
        body = "".join(rows)
    tail = f'<div style="padding:6px 8px;color:{D};font-size:10px">{_h.escape(note)}</div>' if note else ""
    return f'<html dir="rtl"><head><meta charset="utf-8">{CSS}</head><body><div class="top">{stats}</div>{body}{tail}</body></html>'
