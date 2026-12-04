"""Spot signals board as a dense desk (owner 2026-12-04: same density as the key view). Pure HTML from the scan rows
(asset, school, name, side, tf, entry, stop, target, ev_label, why). No network; the caller does the scan."""
from __future__ import annotations

import html as _h
import math
from collections import defaultdict

from modules.spot_library_view import A, BG, D, L, P, RED, T

CSS = f"""<style>*{{box-sizing:border-box}}html,body{{margin:0;background:{BG};color:{T};font-family:Inter,Segoe UI,Tahoma,Arial,sans-serif;font-size:12px}}
.top{{display:flex;gap:10px;flex-wrap:wrap;padding:8px;border-bottom:1px solid {L}}}
.st{{background:{P};border:1px solid {L};border-radius:4px;padding:6px 10px;min-width:118px}} .st b{{display:block;font-size:18px;color:{A};font-variant-numeric:tabular-nums}}
.st span{{font-size:10px;color:{D};letter-spacing:.05em;text-transform:uppercase}}
.grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;padding:8px}}
.card{{background:{P};border:1px solid {L};border-radius:4px;padding:7px 9px;min-width:0}}
.card h4{{margin:0 0 4px;font-size:12px;color:{A};display:flex;justify-content:space-between;align-items:baseline}} .card h4 span{{color:{D};font-size:10px;font-weight:500;direction:ltr}}
.row{{display:flex;flex-direction:column;gap:3px;padding:6px 0;border-top:1px solid {L}}} .rl{{display:flex;gap:6px;align-items:center;min-width:0}}
.nm{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}} .sd{{font-size:10px;color:{D};white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.lv{{direction:ltr;text-align:start;font-size:11.5px;font-variant-numeric:tabular-nums;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}} .lv b{{color:{A};font-weight:600}}
.side{{font-size:10px;padding:1px 5px;border-radius:3px;border:1px solid {L};color:{D};white-space:nowrap}} .side.b{{color:{A};border-color:{A}}} .side.x{{color:{RED};border-color:{RED}}}
.c{{font-size:10px;padding:1px 5px;border-radius:3px;border:1px solid {L};color:{D};direction:ltr;white-space:nowrap}} .c.g{{color:{A};border-color:{A}}} .c.r{{color:{RED};border-color:{RED}}}
.empty{{padding:20px;color:{D}}}
@media(max-width:1100px){{.grid{{grid-template-columns:1fr 1fr}}}}</style>"""


def _n(x) -> str:
    if x is None:
        return "—"
    if isinstance(x, (tuple, list)):
        vals = []
        for item in x:
            try:
                v = float(item)
                if math.isfinite(v):
                    vals.append(v)
            except (TypeError, ValueError):
                continue
        vals.sort()
        return " – ".join(_n(v) for v in vals) if vals else "—"
    try:
        v = float(x)
    except (TypeError, ValueError):
        return "—"
    return f"{v:,.2f}".rstrip("0").rstrip(".") if math.isfinite(v) else "—"


def _lab(v: str) -> str:
    v = str(v or "")
    return "g" if v.startswith("اشتغل") else ("r" if v.startswith("كان أسوأ") else "")


def render(rows: list[dict], note: str = "") -> str:
    """rows: already filtered by the caller (strategy, timeframe, lab). Returns a standalone HTML page for st.iframe."""
    by: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by[r["asset"]].append(r)
    buys = sum(1 for r in rows if r["side"] == "buy")
    exits = sum(1 for r in rows if r["side"] != "buy")
    good = sum(1 for r in rows if str(r.get("ev_label", "")).startswith("اشتغل"))
    stats = "".join(f'<div class="st"><b>{v}</b><span>{k}</span></div>' for k, v in [
        ("إشارة حية", len(rows)), ("سوق", len(by)), ("شراء", buys), ("خروج", exits), ("اشتغلت (n≥30, t≥3)", good)])
    cards = []
    for asset in sorted(by, key=lambda a: -len(by[a])):
        items = sorted(by[asset], key=lambda r: (r["side"] != "buy", r["tf"]))
        body = []
        for r in items:
            side = r["side"]
            sc = "b" if side == "buy" else "x"
            lv = (f'<b>{_n(r.get("entry"))}</b>' if r.get("entry") is not None else "—") + f' · وقف {_n(r.get("stop"))} · هدف {_n(r.get("target"))}'
            body.append(f'<div class="row"><div class="rl"><span class="side {sc}">{"شراء" if side == "buy" else "خروج"}</span> '
                        f'<span class="nm">{_h.escape(str(r["name"]))}</span></div>'
                        f'<div class="sd">{_h.escape(str(r["school"]))} · <span dir="ltr">{_h.escape(str(r["tf"]))}</span> · {_h.escape(str(r.get("why", ""))[:70])}</div>'
                        f'<div class="lv">{lv}</div>'
                        f'<div><span class="c {_lab(r.get("ev_label"))}">{_h.escape(str(r.get("ev_label", ""))[:34])}</span></div></div>')
        cards.append(f'<div class="card"><h4>{_h.escape(asset)}<span>{len(items)} إشارة</span></h4>{"".join(body)}</div>')
    if not cards:
        cards.append('<div class="empty">مفيش إشارة حية مطابقة دلوقتي.</div>')
    return (f'<html dir="rtl"><head><meta charset="utf-8">{CSS}</head><body>'
            f'<div class="top">{stats}<div class="st" style="flex:1"><span>ملاحظة</span><b style="font-size:12px;color:{T};font-weight:500">{_h.escape(note)}</b></div></div>'
            f'<div class="grid">{"".join(cards)}</div></body></html>')
