"""Compact horizontal plan strip for Spot chart tab. Pure HTML; input is the existing spot_plan.plan() result."""
from __future__ import annotations

import html as _h

from modules.spot_plan import ACTION_TXT

A, BG, T, D, L, P, RED = "#ffc21a", "#0d0e10", "#eceef1", "#7f8590", "#24262b", "#141518", "#e05a5a"


def _n(value) -> str:
    if value is None:
        return "—"
    try:
        number = float(value)
    except (TypeError, ValueError):
        return "—"
    if number != number:
        return "—"
    return f"{number:,.2f}" if abs(number) >= 1 else f"{number:,.6f}"


def render(plan: dict, asset: str = "—") -> str:
    """Render the existing plan output without fetching data or implying a live quote."""
    if not plan or not plan.get("ok"):
        return ""
    score = max(-100, min(100, int(plan.get("score") or 0)))
    action = str(plan.get("action") or "wait")
    en, ar = ACTION_TXT.get(action, ACTION_TXT["wait"])
    action_label = ar
    buys = list(plan.get("buys") or [])[:3]
    sells = list(plan.get("sells") or [])
    rows = {str(r.get("tf")): r for r in plan.get("rows", [])}
    tf_labels = (("1d", "يومي"), ("1w", "أسبوعي"), ("1mo", "شهري"))
    tf_html = "".join(
        f'<span class="tf {"ok" if rows.get(tf, {}).get("available") else "miss"}">{label} '
        f'{"متاح" if rows.get(tf, {}).get("available") else "ناقص"}</span>'
        for tf, label in tf_labels
    )
    buy_html = "".join(
        f'<span class="level"><small>شراء {i + 1}</small><b dir="ltr">{_n(value)}</b></span>'
        for i, value in enumerate(buys)
    ) or '<span class="muted">لا توجد مستويات شراء</span>'
    target = _n(sells[0]) if sells else "—"
    invalidation = _n(plan.get("invalidation"))
    score_width = abs(score) / 2
    score_color = A if score >= 0 else RED
    return (
        f'<html dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<style>*{{box-sizing:border-box}}html,body{{margin:0;background:{BG};color:{T};font:12px Inter,Segoe UI,Tahoma,Arial,sans-serif}}'
        f'.wrap{{padding:9px;border:1px solid {L};border-radius:6px;background:{P}}}'
        f'.head{{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:8px}}'
        f'.asset{{font-size:15px;font-weight:800;color:{A}}}.muted,small{{color:{D}}}'
        f'.meta{{display:flex;gap:7px;align-items:center;flex-wrap:wrap}}'
        f'.pill{{border:1px solid {L};border-radius:4px;padding:4px 7px}}'
        f'.score{{min-width:130px}}.bar{{height:5px;background:{L};border-radius:8px;overflow:hidden;margin-top:4px}}'
        f'.fill{{height:100%;width:{score_width}%;background:{score_color}}}'
        f'.grid{{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:7px}}'
        f'.cell{{min-width:0;border:1px solid {L};border-radius:4px;padding:7px;background:{BG}}}'
        f'.label{{display:block;color:{D};font-size:10px;margin-bottom:5px}}'
        f'.value{{font-size:15px;font-weight:750;font-variant-numeric:tabular-nums;white-space:nowrap}}'
        f'.levels{{display:flex;gap:5px;flex-wrap:wrap}}.level{{display:flex;flex-direction:column;gap:2px;border:1px solid {L};padding:3px 5px;border-radius:3px}}'
        f'.level b{{font-variant-numeric:tabular-nums}}.tfrow{{display:flex;gap:5px;flex-wrap:wrap;margin-top:8px}}'
        f'.tf{{border:1px solid {L};border-radius:3px;padding:3px 6px;color:{D};font-size:10px}}'
        f'.tf.ok{{color:{A};border-color:{A}}}.tf.miss{{color:{RED};border-color:{RED}}}'
        f'.foot{{margin-top:7px;color:{D};font-size:10px}}'
        f'@media(max-width:900px){{.grid{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}'
        f'@media(max-width:520px){{.grid{{grid-template-columns:repeat(2,minmax(0,1fr))}}.value{{font-size:13px}}}}</style></head>'
        f'<body><section class="wrap"><div class="head"><div class="asset">{_h.escape(str(asset))} · خطة السبوت</div>'
        f'<div class="meta"><span class="pill">آخر إغلاق تاريخي: <b dir="ltr">{_n(plan.get("price"))}</b></span>'
        f'<span class="pill">الإجراء: <b>{_h.escape(action_label)}</b></span>'
        f'<span class="pill score">توافق المدارس: <b dir="ltr">{score:+d}/100</b>'
        f'<span class="bar"><span class="fill" style="display:block"></span></span></span></div></div>'
        f'<div class="grid"><div class="cell"><span class="label">مستويات الشراء</span><div class="levels">{buy_html}</div></div>'
        f'<div class="cell"><span class="label">الهدف الأول</span><div class="value" dir="ltr">{target}</div></div>'
        f'<div class="cell"><span class="label">إلغاء الخطة · قفلة أسبوعية</span><div class="value" dir="ltr">{invalidation}</div></div>'
        f'<div class="cell"><span class="label">الدرجة</span><div class="value" dir="ltr">{score:+d}/100</div></div>'
        f'<div class="cell"><span class="label">عدد مستويات الشراء</span><div class="value">{len(buys)}</div></div>'
        f'<div class="cell"><span class="label">مستويات الخطة</span><div class="value">{len(sells)} هدف</div></div></div>'
        f'<div class="tfrow">{tf_html}</div>'
        f'<div class="foot">السعر المعروض إغلاق تاريخي من مصدر الشموع، مش سعر لحظي. توافق المدارس قراءة منظمة وليس دليل أداء؛ التركيبة غير مختبرة كاستراتيجية. عرض فقط — لا ينفذ أوامر.</div>'
        f'</section></body></html>'
    )
