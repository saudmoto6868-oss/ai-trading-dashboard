"""Spot brain screen - a mosaic of small tiles like the owner's reference picture (2026-11-06): charcoal tiles, amber line
charts, amber rings and a solid amber disc, big numbers, amber bars on the right, a row of small tiles at the bottom.
render(brain) / render_key(brain) -> HTML. Pure SVG + CSS; no data access."""
from __future__ import annotations

import html as _h
import math
from datetime import datetime, timezone

import numpy as np

A, A2, BG, T, D, L, P, BL, RED = "#ffc21a", "#ffdf73", "#0d0e10", "#eceef1", "#7f8590", "#24262b", "#141518", "#5b8cff", "#e05a5a"
HZ = [("day", "يوم-3"), ("week", "أسبوع-4"), ("month", "شهر-3"), ("year", "6-12 شهر")]
CSS = f"""<style>*{{box-sizing:border-box}}body{{margin:0;background:{BG};color:{T};font-family:Inter,Segoe UI,Tahoma,Arial,sans-serif}}
svg{{direction:ltr}} .m{{display:grid;grid-template-columns:2.15fr 1fr;gap:10px;padding:12px;max-width:1600px;margin:auto}}
.col{{display:grid;gap:10px;align-content:start}} .row{{display:grid;gap:10px}} .t{{background:{P};border:1px solid {L};border-radius:4px;padding:10px;min-width:0;position:relative}}
.h{{font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:{D};display:flex;justify-content:space-between;margin-bottom:6px}} .h b{{color:{A}}}
.n{{font-size:28px;font-weight:800;line-height:1.05;unicode-bidi:plaintext}} .s{{font-size:11px;color:{D}}} .a{{color:{A}}} .r{{color:{RED}}}
.disc{{width:118px;height:118px;border-radius:50%;background:{A};color:#111;display:flex;flex-direction:column;align-items:center;justify-content:center;margin:auto;font-weight:800;text-align:center}}
.bar{{background:{A};color:#111;border-radius:3px;padding:9px 10px;font-weight:800;display:flex;justify-content:space-between;margin-top:6px;font-size:13px}}
.bar.o{{background:transparent;color:{A};border:1px solid {A}}} .bar.x{{background:{RED};color:#fff}}
table{{width:100%;border-collapse:collapse;font-size:11px}} td{{padding:4px 3px;border-bottom:1px solid {L}}} .dot{{display:inline-block;width:9px;height:9px;border-radius:50%}}
.g2{{display:grid;grid-template-columns:1fr 1fr;gap:10px}} .g4{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}} .g6{{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}}
.ln{{font-size:12px;line-height:1.65}} @media(max-width:1000px){{.m{{grid-template-columns:1fr}}.g4,.g6{{grid-template-columns:1fr 1fr}}}}</style>"""


def e(s) -> str:
    return _h.escape(str(s))


def f(x):
    if x is None or (isinstance(x, float) and not math.isfinite(x)):
        return "—"
    ax = abs(x)
    return f"{x:,.0f}" if ax >= 1000 else f"{x:,.2f}" if ax >= 1 else f"{x:.4f}"


def ring(score, size=96, label="", fill=False):
    r = size / 2 - 8
    c = 2 * math.pi * r
    col = A if score > 0 else D if score == 0 else "#a7adb8"
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}"><circle cx="{size / 2}" cy="{size / 2}" r="{r}" fill="none" stroke="{L}" stroke-width="8"/>'
            f'<circle cx="{size / 2}" cy="{size / 2}" r="{r}" fill="none" stroke="{col}" stroke-width="8" stroke-dasharray="{c * min(1, abs(score) / 100):.1f} {c:.1f}" '
            f'transform="rotate(-90 {size / 2} {size / 2})" stroke-linecap="round"/><text x="50%" y="{size / 2 + 4}" text-anchor="middle" fill="{T}" font-size="{size * .22:.0f}" font-weight="800">{score:+d}</text>'
            f'<text x="50%" y="{size / 2 + size * .2:.0f}" text-anchor="middle" fill="{D}" font-size="{size * .11:.0f}">{e(label)}</text></svg>')


def line(vals, W=420, H=150, levels=None, dots=True, col=A, area=True):
    v = np.asarray([x for x in vals if x is not None and math.isfinite(x)], float)
    if len(v) < 3:
        return '<div class="s">مفيش داتا</div>'
    lv = [x for x in (levels or []) if x[0] is not None]
    lo, hi = min(v.min(), *[x[0] for x in lv]) if lv else v.min(), max(v.max(), *[x[0] for x in lv]) if lv else v.max()
    pad = (hi - lo) * .08 or 1
    lo, hi = lo - pad, hi + pad
    X = lambda i: 4 + i * (W - 58) / (len(v) - 1)
    Y = lambda p: 6 + (hi - p) / (hi - lo) * (H - 14)
    s = [f'<line x1="4" x2="{W - 54}" y1="{Y(lo + (hi - lo) * k / 4):.1f}" y2="{Y(lo + (hi - lo) * k / 4):.1f}" stroke="{L}" stroke-width=".6"/>' for k in range(5)]
    for val, lab, c2, dash in lv:
        y = Y(val)
        s.append(f'<line x1="4" x2="{W - 54}" y1="{y:.1f}" y2="{y:.1f}" stroke="{c2}" stroke-width="1" stroke-dasharray="{dash}"/><text x="{W - 52}" y="{y + 3:.1f}" fill="{c2}" font-size="9">{e(lab)}</text>')
    pts = " ".join(f"{X(i):.1f},{Y(p):.1f}" for i, p in enumerate(v))
    if area:
        s.append(f'<polygon points="4,{H - 4} {pts} {X(len(v) - 1):.1f},{H - 4}" fill="{col}" opacity=".07"/>')
    s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="1.6"/>')
    if dots:
        idx = sorted(set([int(np.argmax(v)), int(np.argmin(v)), len(v) - 1]))
        s += [f'<circle cx="{X(i):.1f}" cy="{Y(v[i]):.1f}" r="3" fill="{col}"/>' for i in idx]
    return f'<svg viewBox="0 0 {W} {H}" width="100%" preserveAspectRatio="none" height="{H}">{"".join(s)}</svg>'


def hbars(profile, mids, poc, px, W=260, H=150):
    if not profile:
        return '<div class="s">مفيش بروفايل</div>'
    p = np.asarray(profile, float)
    n = len(p)
    bh = H / n
    mx = p.max() or 1
    s = []
    for i, (v, m) in enumerate(zip(p[::-1], list(mids)[::-1])):
        w = v / mx * (W - 60)
        col = A if abs(m - poc) / max(poc, 1e-9) < 0.004 else "#3a3d44"
        s.append(f'<rect x="0" y="{i * bh:.1f}" width="{w:.1f}" height="{max(1, bh - 1):.1f}" fill="{col}"/>')
    lo, hi = min(mids), max(mids)
    if lo < px < hi:
        y = (hi - px) / (hi - lo) * H
        s.append(f'<line x1="0" x2="{W - 60}" y1="{y:.1f}" y2="{y:.1f}" stroke="{T}" stroke-dasharray="3 2"/><text x="{W - 56}" y="{y + 3:.1f}" fill="{T}" font-size="9">{f(px)}</text>')
    s.append(f'<text x="{W - 56}" y="12" fill="{A}" font-size="9">POC {f(poc)}</text>')
    return f'<svg viewBox="0 0 {W} {H}" width="100%" height="{H}">{"".join(s)}</svg>'


def _tile(head, body, right=""):
    return f'<div class="t"><div class="h"><span>{e(head)}</span><b>{e(right)}</b></div>{body}</div>'


def render(br: dict) -> str:
    b = br["bundle"]
    R = b["reads"]
    px = br["price"]
    hz = br["horizons"]
    fl = br.get("raw_flow") or {}
    ct = br.get("raw_cot") or {}
    st = br.get("stats") or {}
    now = br.get("at") or datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    best = max(hz.values(), key=lambda h: h["score"])
    out = [f'<html dir="rtl"><head><meta charset="utf-8">{CSS}</head><body>']
    out.append(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:12px 14px 0;max-width:1600px;margin:auto">'
               f'<div><span style="font-size:13px;letter-spacing:.2em;color:{D}">SPOT BRAIN</span> <span class="a" style="font-weight:800">· العقل المدبر للسبوت</span></div>'
               f'<div class="s">{e(br["name"])} · {e(b.get("source", ""))} · {now}</div></div>')
    out.append('<div class="m"><div class="col">')
    # row 1: price + decision + plan levels from the brain bundle
    w1 = R.get("1w") or {}
    plan = b.get("plan") or {}
    wl = [(plan.get("invalidation"), "إلغاء", RED, "4 3")] + [(x, f"شراء{i + 1}", A, "2 3") for i, x in enumerate(plan.get("buys", [])[:3])] + \
         [(x, f"T{i + 1}", A2, "6 3") for i, x in enumerate(plan.get("sells", [])[:2])]
    wkchg = (float(w1["c"][-1] / w1["c"][-2] - 1) * 100) if w1.get("ok") else None
    out.append('<div class="row" style="grid-template-columns:.9fr 1.6fr">'
               + f'<div class="col">{_tile("السعر", f"<div class=n dir=ltr>{f(px)}</div><div class=s dir=ltr>{(wkchg or 0):+.2f}% أسبوع</div>")}'
               f'<div class="t"><div class="disc"><div style="font-size:11px">القرار</div><div style="font-size:19px">{e(best["verdict_ar"])}</div>'
               f'<div style="font-size:11px">{e(best["label"])}</div></div></div></div>'
               + _tile("الأسبوعي - مستويات الخطة", line(list(w1.get("c", []))[-104:], 520, 205, wl), e(br["head"])[:48]) + "</div>")
    # row 2: four horizon rings with verdict + levels
    cells = []
    for k, lab in HZ:
        if k not in hz:
            continue
        h = hz[k]
        ent = h.get("entry")
        targets = h.get("targets") or ([h["target"]] if h.get("target") is not None else [])
        target_text = " / ".join(f"T{i + 1} {f(x)}" for i, x in enumerate(targets)) or "—"
        lv = (f'<div class="s" dir="ltr">دخول {f(ent[0])}-{f(ent[1])} · وقف {f(h.get("stop"))} · أهداف {target_text}' + (f' · {h["rr"]:.1f}R' if h.get("rr") else "") + "</div>") if ent else ""
        rs = "".join(f'<div class="ln">• {e(x)}</div>' for x in h["reasons"][:3])
        cells.append(f'<div class="t"><div class="h"><span>{e(lab)}</span><b>{e(h["verdict_ar"])}</b></div><div style="display:flex;gap:8px;align-items:center">'
                     f'{ring(h["score"], 84, h["tf"])}<div style="min-width:0">{lv}{rs}</div></div></div>')
    out.append('<div class="row" style="grid-template-columns:1fr 1fr">' + "".join(cells) + "</div>")
    # row 3: charts only for the timeframes requested by the brain
    tk, tp, vp = fl.get("taker") or {}, fl.get("tape") or {}, fl.get("vp") or {}
    chart_tiles = []
    for key, label in HZ:
        if key not in hz:
            continue
        tf = hz[key]["tf"]
        rd = R.get(tf) or {}
        chart_tiles.append(_tile(f"{label} · {tf}", line(list(rd.get("c", []))[-120:], 360, 150),
                                 f'{hz[key]["score"]:+d}'))
    cvd = tk.get("cvd") if tk.get("ok") else tp.get("cvd") if tp.get("ok") else []
    if fl:
        chart_tiles.append(_tile("CVD دلتا تراكمي",
                                 line(cvd[-300:], 260, 150, [(0.0, "0", D, "2 3")], dots=False,
                                      col=A2 if (cvd and cvd[-1] >= 0) else "#a7adb8"),
                                 "24س" if tk.get("ok") else "آخر صفقات"))
        chart_tiles.append(_tile("الفوت برينت - بروفايل 7 أيام",
                                 hbars(vp.get("profile"), vp.get("mids", []), vp.get("poc", 0), px or 0)
                                 if vp.get("ok") else f'<div class="s">{e(vp.get("why", "—"))}</div>', "POC"))
    out.append('<div class="row" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">'
               + "".join(chart_tiles) + "</div>")
    # row 4: only requested school timeframes and live setups
    tf_horizon = {"1mo": "year", "1w": "month", "1d": "week", "4h": "day"}
    votes = []
    for tf, nm in (("1mo", "شهري"), ("1w", "أسبوعي"), ("1d", "يومي"), ("4h", "4س")):
        if tf_horizon[tf] not in hz:
            continue
        rd = R.get(tf) or {}
        if not rd.get("ok"):
            continue
        dots = "".join(f'<span title="{k}" class="dot" style="background:{A if v > 0 else "#a7adb8" if v < 0 else L};margin:0 2px"></span>'
                       for k, v in rd["votes"].items())
        votes.append(f"<tr><td>{nm}</td><td>{dots}</td></tr>")
    asked_tfs = {h["tf"] for h in hz.values()}
    pats = ", ".join(sorted({i["title"] for i in br.get("ideas", [])})) or "—"
    live = [x for x in (br.get("setups") or []) if x.get("tf") in asked_tfs]
    out.append('<div class="row" style="grid-template-columns:1fr 1fr">'
               + _tile("المدارس المطلوبة", f"<table>{''.join(votes)}</table>" if votes else '<div class="s">لا توجد قراءة مدرسة متاحة للفترات المختارة</div>')
               + _tile("السيت أبات المطلوبة", "".join(
                   f'<div class="ln">{"🟢" if x["side"] == "buy" else "🔴"} <b>{e(x["tf"])}</b> {e(x["name"][:58])}<div class="s">{e(x["ev_label"])}</div></div>'
                   for x in live[:7]) or f'<div class="ln">{e(pats)}</div>', f"{len(live)}") + "</div>")
    out.append('</div><div class="col">')
    # right column: KPI tiles 2 cols + rings + amber bars
    d1 = R.get("1d") or {}
    dv = fl.get("deriv") or {}
    bk = fl.get("book") or {}
    pr = fl.get("premium") or {}
    k = [("التمويل", f'{dv["funding"]:+.4f}%' if dv.get("funding") is not None else "—", "لونج زحمة لو عالي"),
         ("OI أسبوع", f'{dv["oi_chg_7d"]:+.1f}%' if dv.get("oi_chg_7d") is not None else "—", "فلوس داخلة / خارجة"),
         ("لونج/شورت", f'{dv["ls_ratio"]:.2f}' if dv.get("ls_ratio") else "—", "عدد الحسابات"),
         ("بريميوم كوين بيس", f'{pr["premium_pct"]:+.3f}%' if pr.get("ok") else "—", "طلب أمريكي"),
         ("الدفتر ±1%", f'{bk["imbalance"] * 100:+.0f}%' if bk.get("ok") else "—", "شراء − بيع"),
         ("مشتري بالسوق", f'{tp["buy_share"] * 100:.0f}%' if tp.get("ok") else "—", f'{tp.get("n", 0)} صفقة'),
         ("مضاعف ماير", f(st.get("mayer")), "<1 رخيص · >2.4 سخن"), ("عن 200 أسبوع", f'{st["dist_200w"]:+.0f}%' if "dist_200w" in st else "—", "القيمة"),
         ("من القمة", f'{st["dd_ath"]:+.0f}%' if "dd_ath" in st else "—", "أعلى سعر تاريخي"), ("ADX يومي", f(d1.get("adx")), "قوة الترند")]
    out.append('<div class="g2">' + "".join(_tile(a, f'<div class="n" style="font-size:22px" dir="ltr">{e(v)}</div><div class="s">{e(c)}</div>') for a, v, c in k) + "</div>")
    if ct.get("ok"):
        out.append('<div class="g2">' + _tile("COT التجار", ring(round(ct["comm_idx"] * 2 - 100), 92, "فلوس ذكية"), f'{ct["comm_idx"]:.0f}%')
                   + _tile("COT المضاربين", ring(round(ct["spec_idx"] * 2 - 100), 92, "صناديق"), f'{ct["spec_idx"]:.0f}%') + "</div>")
        out.append(_tile("صافي المضاربين (سنتين)", line(ct.get("spec_series", []), 380, 90, dots=False), ct.get("date", "")))
    else:
        out.append(_tile("المؤسسات COT", f'<div class="s">{e(ct.get("why", "مش متاح للسوق ده"))}</div>'))
    g = br.get("guard") or []
    bars = "".join(f'<div class="bar{" x" if x["action"] in ("exit", "reduce") else " o" if x["action"] == "protect" else ""}"><span>{e(x["action_ar"])} · {e(x["why"])[:40]}</span>'
                   f'<span dir="ltr">{(x.get("pnl_pct") or 0):+.1f}%</span></div>' for x in g)
    out.append(_tile("اللي معانا - الحماية", bars or '<div class="s">مفيش مركز متسجل للسوق ده في السجل</div>'))
    buys = "".join(f'<div class="bar"><span>{e(h["label"])} · {e(h["verdict_ar"])}</span><span dir="ltr">{f((h["entry"][0] + h["entry"][1]) / 2) if h.get("entry") else "—"}</span></div>'
                   for h in sorted(hz.values(), key=lambda h: -h["score"]) if h["score"] >= 15)
    out.append(_tile("أفضل دخول", buys or '<div class="bar o"><span>مفيش مدة فيها ميزة</span><span>استنى</span></div>'))
    out.append("</div></div>")
    # bottom row: news + flow lines
    nws = (br.get("news") or {}).get("items", [])[:4]
    tiles = [_tile("خبر", f'<div class="ln">{e(x["title"][:95])}</div><div class="s">{e(" · ".join(x["why"][:1]) or "ذكر السوق")}</div>',
                   "▲" if x["push"].get(br["asset"], 0) > 0 else "▼" if x["push"].get(br["asset"], 0) < 0 else "•") for x in nws]
    tiles += [_tile("الأوردر فلو", "".join(f'<div class="ln">• {e(x)}</div>' for x in br["flow"]["lines"][:3]))]
    tiles += [_tile("المؤسسات", "".join(f'<div class="ln">{e(x)}</div>' for x in br["inst"]["lines"][:3]))]
    out.append('<div style="max-width:1600px;margin:auto;padding:0 12px 12px"><div class="g6">' + "".join(tiles[:6]) + "</div>"
               '<div class="s" style="margin-top:8px">قواعد من المدارس والأوردر فلو وتقارير COT، لسه من غير باك تيست لكل مدة. السبوت شراء بس - «بيع» هنا يعني تخرج من اللي معاك. مفيش أي أمر بيتنفذ.</div></div>')
    out.append("</body></html>")
    return "".join(out)


# ---------------------------------------------------------------- key view (one screen, no page scroll)
KEY_CSS = f"""<style>*{{box-sizing:border-box}}html,body{{margin:0;height:100%;overflow:hidden;background:{BG};color:{T};font-family:Inter,Segoe UI,Tahoma,Arial,sans-serif}}
.kg{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-template-rows:auto auto minmax(0,1fr) minmax(0,1fr);gap:8px;padding:8px;height:100vh;overflow:hidden}}
.kc{{background:{P};border:1px solid {L};border-radius:4px;padding:7px 9px;min-width:0;min-height:0;overflow:hidden}}
.kt{{font-size:11px;color:{D};letter-spacing:.04em;margin-bottom:4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.kl{{font-size:12px;line-height:1.5;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.kbar{{height:5px;background:{L};border-radius:3px;margin:4px 0 6px;overflow:hidden}} .kbar i{{display:block;height:100%;background:{A}}}
.kn{{font-size:17px;font-weight:800;direction:ltr}} svg{{width:100%;height:auto;max-height:100%;direction:ltr}}
.kfoot{{grid-column:1/-1;font-size:10px;color:{D};align-self:end}}
@media(max-width:1000px){{html,body{{overflow:auto}}.kg{{height:auto;grid-template-columns:1fr 1fr}}}}</style>"""


KEY2_CSS = f"""<style>*{{box-sizing:border-box}}html,body{{margin:0;height:100%;overflow:hidden;background:{BG};color:{T};font-family:Inter,Segoe UI,Tahoma,Arial,sans-serif;font-size:12px}}
.kg{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:44px 330px 74px minmax(0,1fr);gap:8px;padding:8px;height:100vh;overflow:hidden}}
.horizon-stack{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr));gap:8px}}
.kc{{background:{P};border:1px solid {L};border-radius:4px;padding:7px 9px;min-width:0;min-height:0;overflow:hidden}}
.kt{{font-size:10px;color:{D};letter-spacing:.06em;text-transform:uppercase;margin-bottom:4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:flex;justify-content:space-between;gap:6px}}
.kt b{{color:{A};font-weight:700}} .kl{{font-size:11.5px;line-height:1.45;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.kn{{font-size:18px;font-weight:800;direction:ltr;font-variant-numeric:tabular-nums}} .kbig{{font-size:20px;font-weight:800;direction:ltr;font-variant-numeric:tabular-nums}}
.kbar{{height:5px;background:{L};border-radius:3px;margin:4px 0 5px;overflow:hidden}} .kbar i{{display:block;height:100%;background:{A}}}
.pos{{color:{A}}} .neg{{color:{RED}}} .dim{{color:{D}}}
.chip{{display:inline-block;padding:1px 6px;border-radius:3px;font-size:10.5px;font-weight:700;border:1px solid {L};color:{D};margin-inline-end:3px}}
.chip.g{{color:{A};border-color:{A}}} .chip.r{{color:{RED};border-color:{RED}}}
table{{width:100%;border-collapse:collapse;font-size:11px}} td,th{{padding:3px 4px;border-bottom:1px solid {L};text-align:start;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:0}} th{{color:{D};font-weight:600;font-size:10px}}
.num{{direction:ltr;text-align:end;font-variant-numeric:tabular-nums}}
details{{margin-top:3px}} summary{{cursor:pointer;color:{D};font-size:10.5px}} summary:hover{{color:{T}}}
.scroll{{overflow:hidden;height:100%}}
.updated{{display:inline-block;width:7px;height:7px;border-radius:50%;background:{A};margin-inline-end:5px;box-shadow:0 0 0 3px rgba(255,194,26,.18)}}
.kfoot{{grid-column:1/-1;font-size:10px;color:{D};align-self:end}}
@media(max-height:700px) and (min-width:1001px){{.kg{{grid-template-rows:36px 230px 56px minmax(0,1fr);gap:6px;padding:6px}}.kc{{padding:5px 7px}}.kt{{margin-bottom:2px}}.kl{{font-size:10.5px;line-height:1.2}}.kbig{{font-size:16px}}.kbar{{margin:2px 0 3px}}.kfoot{{font-size:9px}}}}@media(max-width:1000px){{html,body{{height:auto;min-height:100%;overflow:auto}}.kg{{display:flex;flex-direction:column;height:auto;min-height:100vh;overflow:visible}}.kg>*{{width:100%;flex:0 0 auto}}.kc{{overflow:visible;min-height:auto}}.chart-card{{min-height:320px}}.chart-area{{height:260px!important;min-height:260px!important;flex:0 0 260px!important}}.horizon-stack{{display:grid!important;grid-template-columns:1fr 1fr;gap:8px}}.horizon-stack>.kc{{min-height:150px!important;flex:0 0 auto!important}}.kpis{{grid-template-columns:repeat(2,minmax(0,1fr))!important}}.setup-card{{overflow-x:auto}}.setup-card table{{min-width:620px}}}}</style>"""


def _pct(x, nd=2):
    return f"{x:+.{nd}f}%" if isinstance(x, (int, float)) else "—"


def _entry_text(value):
    """Render a numeric entry or an entry zone without assuming either shape."""
    if isinstance(value, (tuple, list)):
        vals = []
        for item in value:
            try:
                v = float(item)
                if math.isfinite(v):
                    vals.append(v)
            except (TypeError, ValueError):
                continue
        if not vals:
            return "—"
        vals.sort()
        return f"{f(vals[0])}–{f(vals[-1])}" if len(vals) > 1 else f(vals[0])
    try:
        return f(float(value))
    except (TypeError, ValueError):
        return "—"


def render_key(br: dict) -> str:
    """Spot brain key view, ONE screen 1440x900 (owner 2026-12-04: fuller, denser, more data and live-looking).
    Top strip (price, week move, decision, the four horizon scores), the chart with EMA / SMC / RSI / MACD, the four horizon
    cards with entry / stop / targets / R:R / reasons, a KPI row (funding, OI, L/S, COT, CVD, book, Mayer), setups table,
    flow + institutions reading, strategies and bots catalog, news. Same data as render(); no network here."""
    from modules import spot_bots_catalog, spot_dash, spot_strategies
    b = br["bundle"]
    R = b["reads"]
    px = br["price"]
    hz = br["horizons"]
    fl = br.get("raw_flow") or {}
    ct = br.get("raw_cot") or {}
    dv = fl.get("deriv") or {}
    asked = br.get("horizons_asked") or [k for k, _ in HZ]
    asked_tfs = {hz[k]["tf"] for k in asked if k in hz}
    best = max((hz[k] for k in asked if k in hz), key=lambda h: h["score"])
    w1 = R.get("1w") or {}
    d1 = R.get("1d") or {}
    wkchg = (float(w1["c"][-1] / w1["c"][-2] - 1) * 100) if w1.get("ok") and len(w1["c"]) > 1 else None
    dychg = (float(d1["c"][-1] / d1["c"][-2] - 1) * 100) if d1.get("ok") and len(d1["c"]) > 1 else None
    plan = b.get("plan") or {}
    stats = b.get("stats") or br.get("stats") or {}
    wl = [(plan.get("invalidation"), "إلغاء", RED, "4 3")] + [(x, f"شراء{i + 1}", A, "2 3") for i, x in enumerate(plan.get("buys", [])[:3])] + \
         [(x, f"T{i + 1}", A2, "6 3") for i, x in enumerate(plan.get("sells", [])[:2])]
    try:
        chart = spot_dash.chart(d1, "1d", True, W=980, H=300) if d1.get("ok") else ""
    except Exception:
        chart = ""
    if not chart and w1.get("ok"):
        chart = line(list(w1.get("c", []))[-104:], 980, 300, wl)
    out = [f'<html dir="rtl"><head><meta charset="utf-8">{KEY2_CSS}</head><body><div class="kg">']
    # 1. top strip: price, moves, decision, the four horizon scores
    hz_chips = "".join(f'<span class="chip {"g" if hz[k]["score"] >= 15 else ("r" if hz[k]["score"] <= -15 else "")}" dir="ltr">'
                       f'{e(lab)} {hz[k]["score"]:+d}</span>' for k, lab in HZ if k in asked and k in hz)
    out.append(f'<div class="kc" style="grid-column:1/-1;display:flex;gap:14px;align-items:center;flex-wrap:wrap">'
               f'<span class="updated"></span><span style="font-weight:800">العقل المدبر</span><span class="dim">{e(br["name"])}</span>'
               f'<span class="kbig" dir="ltr">{f(px)}</span>'
               f'<span class="kl {"pos" if (dychg or 0) >= 0 else "neg"}" dir="ltr">{_pct(dychg)} يوم</span>'
               f'<span class="kl {"pos" if (wkchg or 0) >= 0 else "neg"}" dir="ltr">{_pct(wkchg)} أسبوع</span>'
               f'<span class="dim" dir="ltr">{e(str(b.get("asof", ""))[:16])}</span>'
               f'<span style="margin-inline-start:auto;font-size:14px;font-weight:800">القرار: {e(best["verdict_ar"])}</span>'
               f'<span>{hz_chips}</span></div>')
    # 2. chart (spans 8) + four horizon cards (span 4, stacked)
    out.append(f'<div class="kc chart-card" style="grid-column:span 8;display:flex;flex-direction:column"><div class="kt"><span>يومي · شموع + EMA + SMC + RSI/MACD</span>'
               f'<span dir="ltr">{e("مستويات الخطة: " + ", ".join(lab for _, lab, _, _ in wl[:3]))}</span></div>'
               f'<div class="chart-area" style="flex:1;min-height:0;overflow:hidden">{chart or "<div class=kl>مفيش داتا</div>"}</div></div>')
    hc = []
    for k, lab in HZ:
        if k not in asked or k not in hz:
            continue
        h = hz[k]
        ent = h.get("entry")
        tg = h.get("targets") or ([h["target"]] if h.get("target") is not None else [])
        tgt = " / ".join(f"T{i + 1} {f(x)}" for i, x in enumerate(tg)) or "—"
        lv = f'دخول {_entry_text(ent)} · وقف {f(h.get("stop"))}' if ent is not None else "مفيش مستوى دخول"
        rr = f' · R:R {h["rr"]:.1f}' if h.get("rr") else ""
        cls = "pos" if h["score"] >= 15 else ("neg" if h["score"] <= -15 else "dim")
        hc.append(f'<div class="kc" style="flex:1;min-height:0"><div class="kt"><span>{e(lab)}</span><span class="{cls}" dir="ltr">{h["score"]:+d}</span></div>'
                  f'<div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:14px">{e(h["verdict_ar"])}</b></div>'
                  f'<div class="kbar"><i style="width:{max(0, min(100, (h["score"] + 100) / 2)):.0f}%"></i></div>'
                  f'<div class="kl" dir="ltr" title="{e(lv + rr)}">{e(lv + rr)}</div>'
                  f'<div class="kl" dir="ltr">{e(tgt)}</div>'
                  f'<div class="kl dim">{e(" · ".join(h["reasons"][:3]))}</div></div>')
    out.append(f'<div class="horizon-stack" style="grid-column:span 4;min-height:0">{"".join(hc)}</div>')
    # 3. KPI row: six data tiles
    dvs = [("التمويل", _pct(dv.get("funding"), 4) if dv.get("funding") is not None else "—"),
           ("OI 7 أيام", _pct(dv.get("oi_chg_7d"), 1) if dv.get("oi_chg_7d") is not None else "—"),
           ("لونج / شورت", f'{dv["ls_ratio"]:.2f}' if dv.get("ls_ratio") else "—"),
           ("COT التجار", f'{ct["comm_idx"]:.0f}%' if ct.get("ok") else "—"),
           ("Mayer", f'{stats["mayer"]:.2f}' if stats.get("mayer") else "—"),
           ("ADX يومي", f'{(d1.get("adx") or 0):.0f}' if d1.get("adx") else "—")]
    tiles = "".join(f'<div class="kc"><div class="kt">{e(a)}</div><div class="kbig" dir="ltr">{e(v)}</div></div>' for a, v in dvs)
    out.append(f'<div class="kpis" style="grid-column:1/-1;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px">{tiles}</div>')
    # 4. bottom row: setups table (span 5), flow + institutions (span 4), strategies + bots + news (span 3)
    live_setups = [x for x in (br.get("setups") or []) if x.get("tf") in asked_tfs][:8]
    rows = "".join(f'<tr><td>{"🟢" if x.get("side") == "buy" else "🔴"} {e(x.get("tf", ""))}</td><td>{e(str(x.get("name", ""))[:34])}</td>'
                   f'<td class="num">{e(_entry_text(x.get("entry"))) if x.get("entry") is not None else "—"}</td><td class="num">{f(x.get("stop"))}</td>'
                   f'<td class="num">{f(x.get("target"))}</td><td class="dim">{e(str(x.get("ev_label", ""))[:22])}</td></tr>' for x in live_setups)
    setup_tbl = (f'<table><tr><th>TF</th><th>setup</th><th class="num">دخول</th><th class="num">وقف</th><th class="num">هدف</th><th>دليل</th></tr>{rows}</table>'
                 if rows else '<div class="kl dim">مفيش setup دلوقتي</div>')
    out.append(f'<div class="kc setup-card" style="grid-column:span 5;min-height:0"><div class="kt"><span>آخر Setups (قواعد، مش باك تيست)</span><span>{len(live_setups)}</span></div>{setup_tbl}</div>')
    fr_lines = (br.get("flow") or {}).get("lines", [])[:5]
    in_lines = (br.get("inst") or {}).get("lines", [])[:3]
    flow_html = "".join(f'<div class="kl">{e(x.strip())}</div>' for x in fr_lines + in_lines) or '<div class="kl dim">مفيش فلو دلوقتي</div>'
    out.append(f'<div class="kc" style="grid-column:span 4;min-height:0"><div class="kt"><span>فلو ومؤسسات</span></div>{flow_html}</div>')
    cat = spot_bots_catalog.by_platform() or []
    strats = "".join(f'<span class="chip g" dir="ltr">{e(k)}</span>' for k in spot_strategies.REGISTRY)
    bots = "".join(f'<div class="kl"><b>{e(x.get("platform", ""))}</b> · {e(x.get("bot", ""))} <span class="dim">· {e(x.get("family", ""))} · {e(x.get("fits", "")[:46])}</span></div>' for x in cat)
    nws = (br.get("news") or {}).get("items", [])[:4]
    news = "".join(f'<div class="kl">• {e(x["title"][:70])}</div>' for x in nws) or '<div class="kl dim">مفيش خبر مرتبط</div>'
    guard = "".join(f'<div class="kl">{e(x.get("action_ar", ""))} · <span class="dim">{e(x.get("why", "")[:60])}</span></div>' for x in (br.get("guard") or [])[:3])
    out.append(f'<div class="kc" style="grid-column:span 3;min-height:0;overflow:hidden"><div class="kt"><span>استراتيجيات وبوتات</span><span>{len(spot_strategies.REGISTRY)} / {len(cat)}</span></div>'
               f'<div style="margin-bottom:5px">{strats}</div>{bots}'
               f'<div class="kt" style="margin-top:6px"><span>أخبار</span></div>{news}'
               f'<div class="kt" style="margin-top:6px"><span>الحماية (اللي معاك)</span></div>{guard or "<div class=kl dim>مفيش مركز</div>"}</div>')
    out.append(f'<div class="kfoot">قرارات وقواعد، مش أمر تنفيذ ومش وعد بربح · التفاصيل الكاملة في تبويب "التفاصيل" · {e(b.get("source", ""))}</div>')
    out.append("</div></body></html>")
    return "".join(out)
