"""Spot ledger as a dense desk (owner 2026-12-11): holdings as cards and the records as one compact list. Pure HTML from rows
the page already computed (positions, totals, records). No network; the forms and the invoice / delete controls stay in
spot_page.py."""
from __future__ import annotations

import html as _h

from modules.spot_library_view import A, BG, D, L, P, RED, T

CSS = f"""<style>*{{box-sizing:border-box}}html,body{{margin:0;background:{BG};color:{T};font-family:Inter,Segoe UI,Tahoma,Arial,sans-serif;font-size:12px}}
.top{{display:flex;gap:10px;flex-wrap:wrap;padding:8px;border-bottom:1px solid {L}}}
.st{{background:{P};border:1px solid {L};border-radius:4px;padding:6px 10px;min-width:130px}} .st b{{display:block;font-size:18px;color:{A};font-variant-numeric:tabular-nums;direction:ltr}}
.st span{{font-size:10px;color:{D};letter-spacing:.05em;text-transform:uppercase}}
.grid{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;padding:8px}}
.card{{background:{P};border:1px solid {L};border-radius:4px;padding:7px 9px;min-width:0}}
.card .h{{display:flex;justify-content:space-between;align-items:baseline}} .card .n{{font-weight:800;font-size:13px}} .card .q{{font-size:10px;color:{D};direction:ltr}}
.card .v{{font-size:17px;font-weight:800;direction:ltr;font-variant-numeric:tabular-nums;margin-top:3px}}
.card .l{{font-size:11px;color:{D};direction:ltr;margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.pos{{color:{A}}} .neg{{color:{RED}}}
.list{{padding:0 8px 8px}} .list h4{{margin:6px 0;font-size:11px;color:{D};letter-spacing:.05em;text-transform:uppercase;font-weight:600}}
table{{width:100%;border-collapse:collapse;font-size:11px}} td,th{{padding:3px 5px;border-bottom:1px solid {L};white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:160px}}
th{{color:{D};font-weight:600;font-size:10px;text-align:start}} .num{{direction:ltr;text-align:end;font-variant-numeric:tabular-nums}} .dim{{color:{D}}}
.side{{font-size:10px;padding:1px 5px;border-radius:3px;border:1px solid {L};color:{D}}} .side.buy{{color:{A};border-color:{A}}} .side.sell{{color:{RED};border-color:{RED}}}
.empty{{padding:20px;color:{D}}}
@media(max-width:1100px){{.grid{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}</style>"""


def _f(x, nd=2) -> str:
    try:
        return f"{float(x):,.{nd}f}"
    except (TypeError, ValueError):
        return "—"


def _sgn(x, nd=2, suffix="") -> str:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return '<span class="dim">—</span>'
    return f'<span class="{"pos" if v >= 0 else "neg"}">{v:+,.{nd}f}{suffix}</span>'


def render(pos: list[dict], totals: dict, k: str, records: list[dict], labels: dict, cur: str = "USD", note: str = "") -> str:
    """pos: C.positions rows; totals: C.totals; k: 'usd' or 'egp'; records: rows built by the page (already formatted values)
    with keys: date, side, asset, qty, unit, price, usd, costs, invoice, party, status."""
    stats = "".join(f'<div class="st"><b>{_f(v)}</b><span>{lab} ({cur})</span></div>' for lab, v in [
        (labels["cost"], totals.get(f"cost_{k}")), (labels["value"], totals.get(f"value_{k}")),
        (labels["unreal"], totals.get(f"unreal_{k}")), (labels["realized"], totals.get(f"realized_{k}"))])
    cards = []
    for p in pos:
        upct = p.get("unreal_pct")
        cards.append(f'<div class="card"><div class="h"><span class="n">{_h.escape(str(p.get("asset", "")))}</span>'
                     f'<span class="q">{_f(p.get("qty"), 4)}</span></div>'
                     f'<div class="v">{_f(p.get(f"value_{k}"))}</div>'
                     f'<div class="l">{labels["avg"]} {_f(p.get(f"avg_{k}"))} · {labels["cost"]} {_f(p.get(f"cost_{k}"))}</div>'
                     f'<div class="l">{labels["open"]} {_sgn(p.get(f"unreal_{k}"))} ({_sgn(upct, 1, "%") if upct is not None else "—"})</div></div>')
    pos_html = f'<div class="grid">{"".join(cards)}</div>' if cards else '<div class="empty">مفيش مراكز مفتوحة.</div>'
    rows = []
    for r in records:
        rows.append(f'<tr><td class="dim">{_h.escape(str(r.get("date", "")))}</td><td><span class="side {_h.escape(str(r.get("side", "")))}">{_h.escape(str(r.get("side", "")))}</span></td>'
                    f'<td>{_h.escape(str(r.get("asset", "")))}</td><td class="num">{_f(r.get("qty"), 4)} {_h.escape(str(r.get("unit", "")))}</td>'
                    f'<td class="num">{_f(r.get("price"))}</td><td class="num">{_f(r.get("usd"))}</td><td class="num">{_f(r.get("costs"))}</td>'
                    f'<td class="dim">{_h.escape(str(r.get("invoice", "") or ""))}</td><td class="dim">{_h.escape(str(r.get("party", "") or ""))}</td>'
                    f'<td class="dim">{_h.escape(str(r.get("status", "") or ""))}</td></tr>')
    rec_html = (f'<table><tr><th>{labels["date"]}</th><th>{labels["side"]}</th><th>{labels["asset"]}</th><th class="num">{labels["qty"]}</th>'
                f'<th class="num">{labels["price"]}</th><th class="num">USD</th><th class="num">{labels["costs"]}</th><th>{labels["invoice"]}</th>'
                f'<th>{labels["party"]}</th><th>{labels["status"]}</th></tr>{"".join(rows)}</table>') if rows else '<div class="empty">مفيش تسجيلات.</div>'
    return (f'<html dir="rtl"><head><meta charset="utf-8">{CSS}</head><body>'
            f'<div class="top">{stats}<div class="st" style="flex:1"><span>ملاحظة</span><b style="font-size:12px;color:{T};font-weight:500">{_h.escape(note)}</b></div></div>'
            f'{pos_html}<div class="list"><h4>{labels["records"]} ({len(rows)})</h4>{rec_html}</div></body></html>')
