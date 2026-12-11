"""Spot budget plan as a dense read-only desk (owner 2026-12-11): mode, the split amounts, the DCA schedule, the dip-buy ladder
and the sell ladder in one screen. Inputs stay in spot_page.py. Pure HTML from rows the budget module already returns."""
from __future__ import annotations

import html as _h

from modules.spot_library_view import A, BG, D, L, P, RED, T

CSS = f"""<style>*{{box-sizing:border-box}}html,body{{margin:0;background:{BG};color:{T};font-family:Inter,Segoe UI,Tahoma,Arial,sans-serif;font-size:12px}}
.top{{display:flex;gap:10px;flex-wrap:wrap;padding:8px;border-bottom:1px solid {L}}}
.st{{background:{P};border:1px solid {L};border-radius:4px;padding:6px 10px;min-width:130px}} .st b{{display:block;font-size:17px;color:{A};font-variant-numeric:tabular-nums;direction:ltr}}
.st span{{font-size:10px;color:{D};letter-spacing:.05em;text-transform:uppercase}}
.grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;padding:8px}}
.card{{background:{P};border:1px solid {L};border-radius:4px;padding:7px 9px;min-width:0;overflow:hidden}}
.card h4{{margin:0 0 4px;font-size:11px;color:{A};letter-spacing:.04em;font-weight:700}} .card h4 span{{color:{D};font-weight:500;font-size:10px}}
table{{width:100%;border-collapse:collapse;font-size:11px}} td,th{{padding:3px 5px;border-bottom:1px solid {L};white-space:nowrap}}
th{{color:{D};font-weight:600;font-size:10px;text-align:start}} .num{{direction:ltr;text-align:end;font-variant-numeric:tabular-nums}}
.warn{{color:{RED}}} .empty{{color:{D};font-size:11px;padding:8px 0}} .note{{font-size:10px;color:{D};margin-top:4px}}
@media(max-width:1100px){{.grid{{grid-template-columns:1fr 1fr}}}}</style>"""


def _cell(v) -> str:
    if isinstance(v, float):
        return f"{v:,.2f}"
    if isinstance(v, int):
        return f"{v:,}"
    return _h.escape(str(v if v is not None else "—"))


def table(rows: list[dict], empty: str) -> str:
    """Generic table from the rows the budget module returns (keys become the headers)."""
    if not rows:
        return f'<div class="empty">{_h.escape(empty)}</div>'
    cols = list(rows[0].keys())
    head = "".join(f'<th class="num">{_h.escape(str(c))}</th>' for c in cols)
    body = "".join("<tr>" + "".join(f'<td class="num">{_cell(r.get(c))}</td>' for c in cols) + "</tr>" for r in rows)
    return f'<table><tr>{head}</tr>{body}</table>'


def doc(rows: list[dict], empty: str, note: str = "") -> str:
    """One compact table desk (RTL, dark) for a budget section."""
    tail = f'<div class="note">{_h.escape(note)}</div>' if note else ""
    return f'<html dir="rtl"><head><meta charset="utf-8">{CSS}</head><body><div class="card" style="margin:6px">{table(rows, empty)}{tail}</div></body></html>'
