"""Spot full view (owner 2026-12-11): ONE screen with five views (plan, setups, ideas, indicators, strategies),
one chart with a timeframe switch. Added as a new tab; the existing Spot tabs are not changed (owner rule: never remove tabs).

Data: live bars only after the user presses Refresh (spot_radar.fetch_frames); the page never fetches on its own.
Mock: MOCK=True (or SPOT_FULL_MOCK=1) uses a deterministic synthetic fixture - for screenshots and tests only, always labelled.
Evidence: every claim carries a label; 'not evidence' unless n >= 30 and |t| >= 3 (spot_backtest.evidence). No backtest runs here.
"""
from __future__ import annotations

import os
import random

import pandas as pd

TFS = ("5m", "15m", "1h", "4h", "1d", "1w")
DEFAULT_TF = "4h"
MOCK_ENV = "SPOT_FULL_MOCK"
VIEWS = ("plan", "setups", "ideas", "indicators", "strategies")
VIEW_AR = {"plan": "الخطة", "setups": "السيت أب", "ideas": "الأفكار", "indicators": "المؤشرات", "strategies": "الاستراتيجيات"}
TABLE_H = 200   # fixed height: a long table scrolls inside its own box, the page never scrolls
ACCENT = "#d4a548"   # the one accent colour
UP, DOWN, MUTED, BG, LINE = "#5fb38a", "#d9675c", "#8a8f98", "#15171c", "#2a2e36"


def is_mock() -> bool:
    return os.environ.get(MOCK_ENV, "").strip() in ("1", "true", "yes")


def fixture_frames(seed: int = 7, n: int = 120) -> dict:
    """Deterministic synthetic OHLC per timeframe. MOCK ONLY - never shown as market data."""
    out = {}
    for k, tf in enumerate(TFS):
        rnd = random.Random(seed * 31 + k)
        px, rows = 100.0, []
        for i in range(n):
            o = px
            c = max(1.0, o * (1 + rnd.gauss(0.0004, 0.012)))
            h = max(o, c) * (1 + abs(rnd.gauss(0, 0.004)))
            lo = min(o, c) * (1 - abs(rnd.gauss(0, 0.004)))
            rows.append({"open": o, "high": h, "low": lo, "close": c})
            px = c
        out[tf] = pd.DataFrame(rows)
    return out


def _levels(df: pd.DataFrame, look: int = 20) -> dict:
    s = df.tail(look)
    return {"high": float(s["high"].max()), "low": float(s["low"].min()), "last": float(df["close"].iloc[-1])}


def candle_svg(df: pd.DataFrame, width: int = 960, height: int = 200, bars: int = 80) -> str:
    """One SVG candle chart (own style, no chart library). Last `bars` rows; last close drawn as a line."""
    d = df.tail(bars).reset_index(drop=True)
    if d.empty:
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"></svg>'
    lo, hi = float(d["low"].min()), float(d["high"].max())
    span = (hi - lo) or 1.0
    pad_t, pad_b, pad_r = 12, 18, 64
    plot_h, plot_w = height - pad_t - pad_b, width - pad_r
    step = plot_w / max(len(d), 1)
    bw = max(1.0, step * 0.62)

    def y(v: float) -> float:
        return pad_t + (hi - v) / span * plot_h

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" '
             f'style="background:{BG};border-radius:6px">']
    last = float(d["close"].iloc[-1])
    for g in range(5):   # 4 quiet grid lines + price labels on the right
        gv = lo + span * g / 4
        gy = y(gv)
        parts.append(f'<line x1="0" x2="{plot_w}" y1="{gy:.1f}" y2="{gy:.1f}" stroke="{LINE}" stroke-width="1"/>')
        if abs(gy - y(last)) >= 14:   # the last-price tag has its own label
            parts.append(f'<text x="{plot_w + 6}" y="{gy + 4:.1f}" fill="{MUTED}" font-size="11">{gv:,.2f}</text>')
    for i, r in d.iterrows():
        x = i * step + step / 2
        col = UP if r["close"] >= r["open"] else DOWN
        parts.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y(r["high"]):.1f}" y2="{y(r["low"]):.1f}" stroke="{col}" stroke-width="1"/>')
        top, bot = y(max(r["open"], r["close"])), y(min(r["open"], r["close"]))
        parts.append(f'<rect x="{x - bw / 2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{max(bot - top, 1.0):.1f}" fill="{col}"/>')
    ly = y(last)
    parts.append(f'<line x1="0" x2="{plot_w}" y1="{ly:.1f}" y2="{ly:.1f}" stroke="{ACCENT}" stroke-dasharray="4 3" stroke-width="1"/>')
    parts.append(f'<rect x="{plot_w + 2}" y="{ly - 9:.1f}" width="{pad_r - 4}" height="18" rx="3" fill="{ACCENT}"/>')
    parts.append(f'<text x="{plot_w + 6}" y="{ly + 4:.1f}" fill="{BG}" font-size="11" font-weight="600">{last:,.2f}</text>')
    parts.append("</svg>")
    return "".join(parts)


# Indicators the brain / analyzer compute. Evidence stays 'not evidence' until a backtest says otherwise.
INDICATORS = [
    ("EMA 20 / 50 / 200", "اتجاه: السعر فوق المتوسطات وترتيبها صاعد", "متوسطات أسية"),
    ("RSI 14", "تشبع شراء فوق 70 / بيع تحت 30، والانحراف مع السعر", "مومنتم"),
    ("MACD", "تقاطع الخط مع الإشارة، والهيستوجرام بيتغير اتجاهه", "مومنتم"),
    ("ADX 14", "فوق 25 = اتجاه قوي؛ تحت 20 = رينج", "قوة الاتجاه"),
    ("ATR 14", "حجم الحركة؛ الوقف بيتحسب بيه", "تقلب"),
    ("BOS / CHoCH", "كسر قمة/قاع سابق = استمرار أو تغيير اتجاه", "هيكل السعر"),
    ("Order block / FVG", "منطقة الشراء/البيع الأخيرة وفجوة السعر", "SMC"),
]

# Plain one-line rules for the strategies in spot_strategies.REGISTRY (entry / stop logic is in that module).
STRATEGY_RULES = {
    "scalp_5m": "5م: إشارة على الإغلاق، والاتجاه مع الفريم الأكبر (15م)",
    "scalp_15m": "15م: إشارة على الإغلاق، والاتجاه مع الساعة",
    "day_4h": "4س: رجوع للمنطقة مع اتجاه اليوم، الوقف تحت آخر قاع",
    "swing_1d": "يومي: رجوع مع اتجاه الأسبوع، الوقف تحت القاع الأخير",
    "monthly_1w": "أسبوعي: كسر هيكل شهري، الوقف تحت القاع الأسبوعي",
}


def strategy_rows() -> list[dict]:
    from modules import spot_strategies as S
    from modules import spot_backtest as B
    rows = []
    for sid, meta in S.REGISTRY.items():
        rows.append({"id": sid, "horizon": meta["horizon_ar"], "tfs": meta["tfs"], "rule": STRATEGY_RULES.get(sid, ""),
                     "evidence": B.evidence(0, None)})   # no backtest result is stored for these rows yet
    return rows


def setups_for(frames: dict) -> list[dict]:
    from modules import spot_strategies as S
    out = []
    for sid in S.REGISTRY:
        s = S.evaluate(sid, frames)
        if s:
            out.append({**s, "sid": sid})
    return out


def plan_rows(frames: dict, tf: str) -> list[dict]:
    """Key levels on the chosen timeframe + the same on the higher ones (each is only what the bars say)."""
    rows = []
    for t in TFS[TFS.index(tf):]:
        df = frames.get(t)
        if df is None or df.empty:
            rows.append({"tf": t, "high": None, "low": None, "last": None})
            continue
        rows.append({"tf": t, **_levels(df)})
    return rows


def _asset_options() -> list[tuple[str, str, str]]:
    if is_mock():   # no network in mock mode
        return [("GOLD", "XAU-USD", "الذهب"), ("BTC", "BTC-USDT", "BTC")]
    try:
        from modules import spot_radar
        return spot_radar.universe(10)
    except Exception:
        return []


def render() -> None:
    import streamlit as st
    from modules import spot_radar

    mock = is_mock()
    opts = _asset_options()
    c1, c2, c4 = st.columns([3, 3, 1])
    with c1:
        labels = [o[2] for o in opts] or ["—"]
        pick = st.selectbox("الأصل", range(len(labels)), format_func=lambda i: labels[i], key="sf_asset",
                            label_visibility="collapsed", disabled=not opts)
    with c2:
        tf = st.segmented_control("الفريم", list(TFS), default=DEFAULT_TF, key="sf_tf", label_visibility="collapsed") or DEFAULT_TF
    with c4:
        refresh = st.button("تحديث", key="sf_refresh", use_container_width=True)

    if mock:
        frames, src = fixture_frames(), "MOCK - بيانات وهمية للاختبار، مش سعر حقيقي"
    else:
        if refresh and opts:
            sym = opts[pick][1]
            st.session_state["sf_frames"] = spot_radar.fetch_frames(sym)
        frames = st.session_state.get("sf_frames")
        src = "اضغط تحديث عشان يتحمل السعر" if not frames else "بيانات الشمعات من آخر تحديث"

    st.caption(src)
    if not frames or frames.get(tf) is None or frames[tf].empty:
        st.info("مفيش داتا لسه. اضغط تحديث.")
        return

    st.markdown(candle_svg(frames[tf]), unsafe_allow_html=True)
    view = st.segmented_control("العرض", list(VIEWS), default="plan", key="sf_view",
                                format_func=lambda v: VIEW_AR[v], label_visibility="collapsed") or "plan"

    if view == "plan":
        rows = plan_rows(frames, tf)
        st.dataframe(hide_index=True, height=170, data=pd.DataFrame(rows).rename(columns={"tf": "فريم", "high": "أعلى 20", "low": "أقل 20", "last": "آخر سعر"}))
        st.caption("مستويات من آخر 20 شمعة على كل فريم. مش توصية.")
    elif view == "setups":
        s = setups_for(frames)
        if not s:
            st.write("مفيش سيت أب شغال دلوقتي على الداتا دي.")
        else:
            st.dataframe(hide_index=True, height=TABLE_H, data=pd.DataFrame([{"استراتيجية": x["sid"], "دخول": x.get("entry"), "وقف": x.get("stop"),
                                    "هدف 1": x.get("t1"), "إثبات": "not evidence"} for x in s]))
    elif view == "ideas":
        st.write("الأفكار = السيت أب اللي شغال دلوقتي + المتابعة المفتوحة (تتحفظ في spot_follow).")
        try:
            from modules import spot_follow
            opened = spot_follow.load()
            st.caption(f"متابعة مفتوحة: {len(opened) if isinstance(opened, list) else len(opened.get('items', []))}")
        except Exception:
            st.caption("المتابعة مش متاحة دلوقتي.")
    elif view == "indicators":
        st.dataframe(hide_index=True, height=TABLE_H, data=pd.DataFrame([{"مؤشر": n, "قاعدة": r, "نوع": t, "إثبات": "not evidence"} for n, r, t in INDICATORS]))
    elif view == "strategies":
        st.dataframe(hide_index=True, height=TABLE_H, data=pd.DataFrame([{"أفق": r["horizon"], "فريمات": r["tfs"], "قاعدة": r["rule"], "إثبات": r["evidence"]}
                               for r in strategy_rows()]))
