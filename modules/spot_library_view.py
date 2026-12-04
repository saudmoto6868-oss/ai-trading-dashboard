"""Spot setup library as a dense desk (owner 2026-12-04: same density as the brain key view). Pure HTML from
spot_setups.library() rows; no network. Evidence chips are coloured by the lab label (worked / worse / not evidence)."""
from __future__ import annotations

import html as _h
from collections import defaultdict

A, A2, BG, T, D, L, P, RED = "#ffc21a", "#ffdf73", "#0d0e10", "#eceef1", "#7f8590", "#24262b", "#141518", "#e05a5a"
TF_ORDER = ("1mo", "1w", "1d", "4h")

CSS = f"""<style>*{{box-sizing:border-box}}html,body{{margin:0;background:{BG};color:{T};font-family:Inter,Segoe UI,Tahoma,Arial,sans-serif;font-size:12px}}
.top{{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:8px;border-bottom:1px solid {L}}}
.st{{background:{P};border:1px solid {L};border-radius:4px;padding:6px 10px;min-width:118px}} .st b{{display:block;font-size:18px;color:{A};font-variant-numeric:tabular-nums}}
.st span{{font-size:10px;color:{D};letter-spacing:.05em;text-transform:uppercase}}
input{{background:{P};color:{T};border:1px solid {L};border-radius:4px;padding:6px 9px;font:inherit;min-width:200px}}
.grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;padding:8px}}
.card{{background:{P};border:1px solid {L};border-radius:4px;padding:7px 9px;min-width:0}}
.card h4{{margin:0 0 5px;font-size:11px;color:{A};letter-spacing:.04em;display:flex;justify-content:space-between}} .card h4 span{{color:{D};font-weight:500}}
.row{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px;align-items:center;padding:3px 0;border-top:1px solid {L}}}
.nm{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-weight:600}} .sd{{font-size:10px;color:{D}}}
.side{{font-size:10px;padding:1px 5px;border-radius:3px;border:1px solid {L};color:{D};white-space:nowrap}} .side.b{{color:{A};border-color:{A}}}
.ev{{display:flex;flex-wrap:wrap;gap:3px;margin-top:2px}}
.c{{font-size:10px;padding:1px 5px;border-radius:3px;border:1px solid {L};color:{D};white-space:nowrap;direction:ltr}}
.c.g{{color:{A};border-color:{A}}} .c.r{{color:{RED};border-color:{RED}}}
.hide{{display:none!important}}
@media(max-width:1100px){{.grid{{grid-template-columns:1fr 1fr}}}}</style>"""

JS = """<script>const q=document.getElementById('q');q.addEventListener('input',()=>{const s=q.value.trim().toLowerCase();
document.querySelectorAll('.row').forEach(r=>{r.classList.toggle('hide',!!s&&!r.dataset.k.includes(s))});
document.querySelectorAll('.card').forEach(c=>{c.classList.toggle('hide',!!s&&c.querySelectorAll('.row:not(.hide)').length===0)});});</script>"""


def _cls(v: str) -> str:
    v = str(v)
    if v.startswith("اشتغل"):
        return "g"
    if v.startswith("كان أسوأ"):
        return "r"
    return ""


def _short(v: str) -> str:
    return str(v).split(" (")[0]


def render(rows: list[dict], run: str = "—") -> str:
    """rows: spot_setups.library() output. Returns a standalone HTML page for st.iframe."""
    n_good = sum(1 for r in rows if any(str(v).startswith("اشتغل") for v in r["evidence"].values()))
    n_bad = sum(1 for r in rows if any(str(v).startswith("كان أسوأ") for v in r["evidence"].values()))
    n_buy = sum(1 for r in rows if "buy" in str(r.get("side", "")))
    schools: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        schools[r["school"]].append(r)
    cards = []
    for sch in sorted(schools, key=lambda s: -len(schools[s])):
        items = sorted(schools[sch], key=lambda r: r["name"])
        body = []
        for r in items:
            side = str(r.get("side", ""))
            ev = "".join(f'<span class="c {_cls(r["evidence"].get(tf, ""))}">{tf} · {_h.escape(_short(r["evidence"].get(tf, "—")))}</span>'
                         for tf in TF_ORDER if tf in r["evidence"])
            key = _h.escape(f'{r["name"]} {r["id"]} {sch}'.lower())
            body.append(f'<div class="row" data-k="{key}"><div><div class="nm">{_h.escape(r["name"])}</div>'
                        f'<div class="sd">{_h.escape(str(r.get("source", "")))} · {_h.escape(r["id"])}</div><div class="ev">{ev}</div></div>'
                        f'<span class="side{" b" if "buy" in side else ""}">{_h.escape(side)}</span></div>')
        cards.append(f'<div class="card"><h4>{_h.escape(sch)}<span>{len(items)}</span></h4>{"".join(body)}</div>')
    stats = "".join(f'<div class="st"><b>{v}</b><span>{k}</span></div>' for k, v in [
        ("سيت أب", len(rows)), ("مدرسة", len(schools)), ("فيها buy", n_buy), ("اشتغلت (n≥30, t≥3)", n_good), ("كانت أسوأ", n_bad)])
    return (f'<html dir="rtl"><head><meta charset="utf-8">{CSS}</head><body>'
            f'<div class="top">{stats}<div class="st" style="flex:1"><span>آخر معمل</span><b style="font-size:13px;color:{T}" dir="ltr">{_h.escape(run)}</b></div>'
            f'<input id="q" placeholder="بحث باسم السيت أب أو المدرسة"></div>'
            f'<div class="grid">{"".join(cards)}</div>{JS}</body></html>')
