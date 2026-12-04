"""Spot alerts as a dense desk (owner 2026-12-04: same density as the key view). Pure HTML: one card per asset, every
alert with its level, the live distance to the price, and its state (armed / fired / off). No network; the caller
passes the alerts and the live prices it already has."""
from __future__ import annotations

import html as _h
from collections import defaultdict

from modules.spot_library_view import A, BG, D, L, P, RED, T

CSS = f"""<style>*{{box-sizing:border-box}}html,body{{margin:0;background:{BG};color:{T};font-family:Inter,Segoe UI,Tahoma,Arial,sans-serif;font-size:12px}}
.top{{display:flex;gap:10px;flex-wrap:wrap;padding:8px;border-bottom:1px solid {L}}}
.st{{background:{P};border:1px solid {L};border-radius:4px;padding:6px 10px;min-width:118px}} .st b{{display:block;font-size:18px;color:{A};font-variant-numeric:tabular-nums}}
.st span{{font-size:10px;color:{D};letter-spacing:.05em;text-transform:uppercase}}
.grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;padding:8px}}
.card{{background:{P};border:1px solid {L};border-radius:4px;padding:7px 9px;min-width:0}}
.card h4{{margin:0 0 4px;font-size:12px;color:{A};display:flex;justify-content:space-between;align-items:baseline}} .card h4 span{{color:{D};font-size:10px;font-weight:500;direction:ltr}}
.row{{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:8px;align-items:center;padding:5px 0;border-top:1px solid {L}}}
.k{{font-size:10px;padding:1px 6px;border-radius:3px;border:1px solid {L};color:{D};white-space:nowrap}} .k.buy{{color:{A};border-color:{A}}} .k.sell{{color:{T};border-color:{T}}} .k.stop{{color:{RED};border-color:{RED}}}
.lv{{direction:ltr;font-variant-numeric:tabular-nums;white-space:nowrap}} .nt{{font-size:10.5px;color:{D};white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.s{{font-size:10px;padding:1px 6px;border-radius:3px;white-space:nowrap}} .s.on{{background:{A};color:#111}} .s.fired{{color:{RED};border:1px solid {RED}}} .s.off{{color:{D};border:1px solid {L}}}
.dist{{direction:ltr;font-size:10.5px;color:{D};white-space:nowrap}}
.empty{{padding:20px;color:{D}}}
@media(max-width:1100px){{.grid{{grid-template-columns:1fr 1fr}}}}</style>"""

KIND = {"buy": "شراء ≤", "sell": "بيع ≥", "stop": "إلغاء ≤"}


def _num(x) -> str:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return "—"
    return f"{v:,.0f}" if abs(v) >= 1000 else f"{v:,.2f}".rstrip("0").rstrip(".")


def render(alerts: list[dict], prices: dict) -> str:
    """alerts: [{id, asset, kind, price, note, active, fired_at}], prices: {asset: live price or None}."""
    armed = sum(1 for a in alerts if a.get("active") and not a.get("fired_at"))
    fired = sum(1 for a in alerts if a.get("fired_at"))
    by: dict[str, list[dict]] = defaultdict(list)
    for a in alerts:
        by[a["asset"]].append(a)
    stats = "".join(f'<div class="st"><b>{v}</b><span>{k}</span></div>' for k, v in [
        ("تنبيه", len(alerts)), ("مفعّل", armed), ("اتنفذ", fired), ("أسواق", len(by))])
    cards = []
    for asset in sorted(by):
        px = prices.get(asset)
        rows = []
        for a in sorted(by[asset], key=lambda x: float(x.get("price") or 0)):
            lvl = float(a.get("price") or 0)
            dist = f"{(lvl / px - 1) * 100:+.2f}%" if px else "—"
            state = "fired" if a.get("fired_at") else ("on" if a.get("active") else "off")
            label = {"fired": "اتنفذ", "on": "مفعّل", "off": "موقوف"}[state]
            rows.append(f'<div class="row"><span class="k {a.get("kind", "")}">{KIND.get(a.get("kind"), _h.escape(str(a.get("kind", ""))))}</span>'
                        f'<div style="min-width:0"><div class="lv">{_num(lvl)}</div><div class="nt">{_h.escape(str(a.get("note", "")))}</div></div>'
                        f'<div style="text-align:end"><span class="s {state}">{label}</span><div class="dist">{dist}</div></div></div>')
        cards.append(f'<div class="card"><h4>{_h.escape(asset)}<span>{_num(px) if px else "سعر مش متاح"}</span></h4>{"".join(rows)}</div>')
    body = "".join(cards) or '<div class="empty">مفيش تنبيهات. ضيف تنبيه من الفورم فوق.</div>'
    return (f'<html dir="rtl"><head><meta charset="utf-8">{CSS}</head><body>'
            f'<div class="top">{stats}</div><div class="grid">{body}</div></body></html>')
