"""Spot crypto list and metals prices as dense desks (owner 2026-12-11: same density as the key view). Pure HTML from rows
the page already has; no network. The plan, chart grid and scan controls stay in spot_page.py (they are interactive)."""
from __future__ import annotations

import html as _h

from modules.spot_library_view import A, BG, D, L, P, RED, T

CSS = f"""<style>*{{box-sizing:border-box}}html,body{{margin:0;background:{BG};color:{T};font-family:Inter,Segoe UI,Tahoma,Arial,sans-serif;font-size:12px}}
.top{{display:flex;gap:10px;flex-wrap:wrap;padding:8px;border-bottom:1px solid {L}}}
.st{{background:{P};border:1px solid {L};border-radius:4px;padding:6px 10px;min-width:118px}} .st b{{display:block;font-size:18px;color:{A};font-variant-numeric:tabular-nums}}
.st span{{font-size:10px;color:{D};letter-spacing:.05em;text-transform:uppercase}}
.grid{{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px;padding:8px}}
.tile{{background:{P};border:1px solid {L};border-radius:4px;padding:7px 9px;min-width:0}}
.tile .h{{display:flex;justify-content:space-between;align-items:baseline;gap:6px}} .tile .n{{font-weight:800;font-size:13px;letter-spacing:.03em}} .tile .r{{font-size:10px;color:{D};direction:ltr}}
.px{{font-size:17px;font-weight:800;direction:ltr;font-variant-numeric:tabular-nums;margin-top:4px}}
.ch{{font-size:11px;direction:ltr;font-variant-numeric:tabular-nums}} .pos{{color:{A}}} .neg{{color:{RED}}} .dim{{color:{D}}}
.sub{{font-size:10px;color:{D};direction:ltr;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:3px}}
.mgrid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;padding:8px}}
.card{{background:{P};border:1px solid {L};border-radius:4px;padding:7px 9px;min-width:0}}
.card h4{{margin:0 0 4px;font-size:12px;color:{A};display:flex;justify-content:space-between;align-items:baseline}} .card h4 span{{color:{D};font-size:10px;font-weight:500;direction:ltr}}
table{{width:100%;border-collapse:collapse;font-size:11px}} td,th{{padding:3px 4px;border-bottom:1px solid {L};white-space:nowrap}} th{{color:{D};font-weight:600;font-size:10px;text-align:start}}
.num{{direction:ltr;text-align:end;font-variant-numeric:tabular-nums}}
.empty{{padding:20px;color:{D}}}
@media(max-width:1100px){{.grid{{grid-template-columns:repeat(3,minmax(0,1fr))}} .mgrid{{grid-template-columns:1fr}}}}</style>"""


def _f(x, nd=2) -> str:
    if x is None:
        return "—"
    try:
        v = float(x)
    except (TypeError, ValueError):
        return "—"
    return f"{v:,.{nd}f}"


def _chg(x) -> str:
    if x is None:
        return '<span class="dim">—</span>'
    cls = "pos" if x >= 0 else "neg"
    return f'<span class="ch {cls}">{x:+.2f}%</span>'


def coins(rows: list[dict], fx: float | None = None, egp: bool = False, note: str = "") -> str:
    """rows: the crypto list as the page has it (base, last, chg24, vol_usd). Returns HTML for st.iframe."""
    up = sum(1 for r in rows if (r.get("chg24") or 0) > 0)
    down = sum(1 for r in rows if (r.get("chg24") or 0) < 0)
    vol = sum(float(r.get("vol_usd") or 0) for r in rows)
    stats = "".join(f'<div class="st"><b>{v}</b><span>{k}</span></div>' for k, v in [
        ("عملة", len(rows)), ("طالعة 24س", up), ("نازلة 24س", down), ("فوليوم (مليون $)", f"{vol / 1e6:,.0f}")])
    tiles = []
    for i, r in enumerate(rows):
        e_line = f' · {_f(float(r["last"]) * fx, 4)} ج' if egp and fx and r.get("last") else ""
        tiles.append(f'<div class="tile"><div class="h"><span class="n">{_h.escape(str(r.get("base", "")))}</span><span class="r">#{i + 1}</span></div>'
                     f'<div class="px">{_f(r.get("last"), 4 if (r.get("last") or 0) < 10 else 2)}</div>'
                     f'<div class="ch">{_chg(r.get("chg24"))}</div>'
                     f'<div class="sub">فوليوم {_f((r.get("vol_usd") or 0) / 1e6, 1)} م$' + _h.escape(e_line) + '</div></div>')
    body = "".join(tiles) or '<div class="empty">مفيش عملات مطابقة للبحث.</div>'
    return (f'<html dir="rtl"><head><meta charset="utf-8">{CSS}</head><body>'
            f'<div class="top">{stats}<div class="st" style="flex:1"><span>ملاحظة</span><b style="font-size:12px;color:{T};font-weight:500">{_h.escape(note)}</b></div></div>'
            f'<div class="grid">{body}</div></body></html>')


def metals(met: dict, fx: float | None, per_unit, names: dict, note: str = "") -> str:
    """met: {asset: {px, prev, src}}; per_unit(asset, px, fx) -> list of purity rows (usd_oz/usd_lb, usd_g, usd_kg, egp_*)."""
    cards = []
    for a, m in met.items():
        chg = (m["px"] / m["prev"] - 1) * 100 if m.get("prev") else None
        unit = "lb" if a == "COPPER" else "oz"
        body = []
        for r in per_unit(a, m["px"], fx):
            cells = (f'<td class="num">{_f(r.get(f"usd_{unit}"))}</td><td class="num">{_f(r.get("usd_g"), 3)}</td><td class="num">{_f(r.get("usd_kg"), 1)}</td>')
            if fx:
                cells += f'<td class="num">{_f(r.get(f"egp_{unit}"), 1)}</td><td class="num">{_f(r.get("egp_g"), 2)}</td>'
            body.append(f'<tr><td>{_h.escape(str(r.get("purity", "")))}</td>{cells}</tr>')
        head = f'<th>العيار</th><th class="num">$/{unit}</th><th class="num">$/g</th><th class="num">$/kg</th>'
        if fx:
            head += f'<th class="num">ج/{unit}</th><th class="num">ج/g</th>'
        cards.append(f'<div class="card"><h4>{_h.escape(names.get(a, a))}<span>{_chg(chg)} · {_h.escape(str(m.get("src", "")))}</span></h4>'
                     f'<table><tr>{head}</tr>{"".join(body)}</table></div>')
    body = "".join(cards) or '<div class="empty">أسعار المعادن مش متاحة دلوقتي.</div>'
    rate = f"{_f(fx, 3)} ج/$" if fx else "—"
    stats = f'<div class="st"><b dir="ltr">{rate}</b><span>سعر الدولار</span></div><div class="st"><b>{len(met)}</b><span>معدن</span></div>'
    return (f'<html dir="rtl"><head><meta charset="utf-8">{CSS}</head><body>'
            f'<div class="top">{stats}<div class="st" style="flex:1"><span>ملاحظة</span><b style="font-size:12px;color:{T};font-weight:500">{_h.escape(note)}</b></div></div>'
            f'<div class="mgrid">{body}</div></body></html>')
