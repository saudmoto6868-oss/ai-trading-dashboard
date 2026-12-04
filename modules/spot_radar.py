"""Spot Radar tab (owner 2026-12-04): trades and indicators inside the Spot page, like the Radar.
Nothing runs on page load: data is fetched only when you press Refresh. Read-only: no orders, no platform connection.
Each piece is a separate module; this file is the UI and the wiring only."""
from __future__ import annotations

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import streamlit as st

from modules import spot_backtest as B
from modules import spot_bots_catalog as K
from modules import spot_config as C
from modules import spot_data as D
from modules import spot_follow as F
from modules import spot_ideas as I
from modules import spot_strategies as S

CAIRO = ZoneInfo("Africa/Cairo")
SIG_TF = {"scalp_5m": "5m", "scalp_15m": "15m", "day_4h": "4h", "swing_1d": "1d", "monthly_1w": "1w"}
CTX_TF = {"scalp_5m": "15m", "scalp_15m": "1h", "day_4h": "1d", "swing_1d": "1w", "monthly_1w": None}
NEEDED = ("5m", "15m", "1h", "4h", "1d", "1w")
LIMITS = {"5m": 300, "15m": 300, "1h": 300, "4h": 300, "1d": 300, "1w": 200}


def _T(en, ar):
    from modules.spot_page import T
    return T(en, ar)


def universe(n: int) -> list[tuple[str, str, str]]:
    """(asset, history symbol, label): metals and energy first, then the biggest USDT pairs by volume to reach n."""
    n = C.clamp_universe(n)
    out = [(a, D.history_symbol(a), name) for a, cls, name in I.UNIVERSE if cls in ("metals", "energy")]
    taken = {a for a, _, _ in out}
    try:
        rows = D.crypto_tickers()
    except Exception:
        rows = []
    for r in rows:
        if len(out) >= n:
            break
        b = r["base"]
        if b in taken:
            continue
        taken.add(b)
        out.append((b, r["sym"], b))
    return out[:n]


def fetch_frames(sym: str) -> dict:
    """Closed-bar frames per timeframe for one symbol. A failing timeframe is simply missing (never guessed)."""
    frames = {}
    for tf in NEEDED:
        try:
            df = D.candles(sym, tf, LIMITS[tf])
            if df is not None and len(df):
                frames[tf] = df
        except Exception:
            pass
    return frames


def _to_bars(df):
    return [{"time": str(r["time"]), "high": float(r["high"]), "low": float(r["low"]), "close": float(r["close"])}
            for _, r in df.iterrows()]


def scan(assets: list[tuple[str, str, str]]) -> tuple[list[dict], dict]:
    """Build the setups for every asset. Returns (setups, frames_by_asset)."""
    setups, frames_by = [], {}
    for asset, sym, label in assets:
        fr = fetch_frames(sym)
        frames_by[asset] = fr
        for sid in S.REGISTRY:
            s = S.evaluate(sid, fr)
            if s:
                setups.append({**s, "asset": asset, "label": label, "sig_tf": SIG_TF[sid]})
    setups.sort(key=lambda x: -(x["t1"] - x["entry"]) / max(x["entry"] - x["stop"], 1e-12))
    return setups, frames_by


def update_follow(setups: list[dict], frames_by: dict, now_iso: str) -> list[dict]:
    """Add new ideas (no duplicates for the same asset, strategy and entry) and step every open idea on new closed bars."""
    rows = F.load()
    have = {(r["asset"], r["id"], round(r["entry"], 6)) for r in rows if r["state"] not in F.TERMINAL}
    for s in setups:
        key = (s["asset"], s["id"], round(s["entry"], 6))
        if key not in have:
            rows.append(F.new(s, now_iso))
            have.add(key)
    for r in rows:
        if r["state"] in F.TERMINAL:
            continue
        df = frames_by.get(r["asset"], {}).get(r["sig_tf"]) if r.get("sig_tf") else None
        if df is None:
            continue
        bars = [b for b in _to_bars(df) if b["time"] > r["opened_at"]]
        r.update(F.run(r, bars))
    F.save(rows)
    return rows


def render() -> None:
    st.markdown("#### " + _T("Spot Radar - trades and indicators", "رادار السبوت - صفقات ومؤشرات"))
    st.caption(_T("Read-only. Nothing is fetched until you press Refresh. Nothing is placed on any platform.",
                  "قراءة بس. مفيش داتا بتتسحب غير لما تضغط تحديث. ومفيش أي أمر بيتنفذ على أي منصة."))
    with st.expander(_T("Settings", "الإعدادات"), expanded=False):
        c1, c2, c3 = st.columns(3)
        n = c1.number_input(_T("Universe size (max 30)", "عدد العملات للقوايم (حد 30)"), 1, C.UNIVERSE_MAX, C.UNIVERSE_DEFAULT, key="sr_n")
        risk_opts = list(C.RISK_OPTIONS) + ["custom"]
        rp = c2.selectbox(_T("Risk per idea %", "نسبة المخاطرة لكل فكرة %"), risk_opts, index=risk_opts.index(C.RISK_DEFAULT), key="sr_risk")
        if rp == "custom":
            rp = c2.number_input(_T("Custom risk %", "نسبة مخصصة %"), 0.1, 10.0, 1.0, key="sr_risk_c")
        mo_opts = list(C.MAX_OPEN_RISK_OPTIONS) + ["custom"]
        mo = c3.selectbox(_T("Max open risk %", "أقصى مخاطرة مفتوحة %"), mo_opts, index=mo_opts.index(C.MAX_OPEN_RISK_DEFAULT), key="sr_maxrisk")
        if mo == "custom":
            mo = c3.number_input(_T("Custom max %", "أقصى مخصص %"), 0.5, 50.0, 5.0, key="sr_maxrisk_c")
        f1, f2, f3 = st.columns(3)
        preset = f1.selectbox(_T("Fee preset", "خطة الرسوم"), list(C.FEE_PRESETS), index=0, key="sr_fee",
                              format_func=lambda k: f"{k} - {C.FEE_PRESETS[k]['note']}")
        maker = f2.number_input(_T("Maker fee % (custom)", "رسوم الميكر % (مخصص)"), 0.0, 1.0, C.FEE_PRESETS["custom"]["maker"] * 100, step=0.01, key="sr_maker")
        taker = f3.number_input(_T("Taker fee % (custom)", "رسوم التيكر % (مخصص)"), 0.0, 1.0, C.FEE_PRESETS["custom"]["taker"] * 100, step=0.01, key="sr_taker")
        slip = st.number_input(_T("Slippage % per side", "الانزلاق % لكل جانب"), 0.0, 1.0, C.SLIPPAGE_DEFAULT * 100, step=0.01, key="sr_slip")
        C.FEE_PRESETS["custom"].update({"maker": maker / 100, "taker": taker / 100})
        st.session_state["sr_cfg"] = {"risk": float(rp), "max_risk": float(mo), "fee": preset, "slip": slip / 100}
        save_research = st.checkbox(_T("Keep the bots research as a file", "احفظ بحث البوتات كملف"), value=True, key="sr_save_research")
        K.save_research(save_research)

    if st.button(_T("Refresh", "تحديث"), key="sr_refresh", type="primary"):
        assets = universe(int(n))
        with st.spinner(_T("Loading candles and building ideas ...", "بسحب الشموع وبعمل الأفكار ...")):
            setups, frames_by = scan(assets)
            now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
            st.session_state["sr_setups"] = setups
            st.session_state["sr_frames"] = frames_by
            st.session_state["sr_open"] = update_follow(setups, frames_by, now)
            st.session_state["sr_at"] = now

    setups = st.session_state.get("sr_setups", [])
    st.caption(_T("Last refresh (UTC): ", "آخر تحديث (UTC): ") + str(st.session_state.get("sr_at", "—")))

    cfg = st.session_state.get("sr_cfg", {"risk": C.RISK_DEFAULT, "max_risk": C.MAX_OPEN_RISK_DEFAULT, "fee": "binance_base", "slip": C.SLIPPAGE_DEFAULT})
    t_lists, t_open, t_chart, t_lib, t_bots = st.tabs([
        _T("Ideas", "الأفكار"), _T("Open ideas", "الأفكار المفتوحة"), _T("Chart", "الشارت"),
        _T("Strategy library", "مكتبة الاستراتيجيات"), _T("Platform bots", "بوتات المنصات")])

    with t_lists:
        if not setups:
            st.info(_T("No ideas yet. Press Refresh.", "مفيش أفكار لسه. اضغط تحديث."))
        for s in setups:
            stop_pct = (s["entry"] - s["stop"]) / s["entry"] * 100
            size = min(cfg["risk"] / stop_pct * 100, 100.0) if stop_pct > 0 else 0.0
            st.markdown(
                f"**{s['label']}** · {REG_AR(s['id'])} · {s['side_ar']}  \n"
                f"دخول `{s['entry']}` · وقف `{s['stop']}` ({stop_pct:.2f}%) · هدف1 `{s['t1']}` · هدف2 `{s['t2']}`  \n"
                f"حجم مقترح ≈ {size:.1f}% من رأس المال عند مخاطرة {cfg['risk']}% · {s['reason']} · *{s['evidence']}*")
    with t_open:
        rows = st.session_state.get("sr_open", F.load())
        live = [r for r in rows if r["state"] not in F.TERMINAL]
        used = len(live) * cfg["risk"]
        st.write(_T(f"Open ideas: {len(live)} · risk used ≈ {used:.1f}% of {cfg['max_risk']}% max",
                    f"أفكار مفتوحة: {len(live)} · مخاطرة مستخدمة ≈ {used:.1f}% من أقصى {cfg['max_risk']}%"))
        if used > cfg["max_risk"]:
            st.warning(_T("Above the max open risk: do not open more.", "أعلى من أقصى مخاطرة مفتوحة: متفتحش أكتر."))
        for r in rows[-40:]:
            st.caption(f"{r['label']} · {REG_AR(r['id'])} · {r['state']} · {r['opened_at']}")
    with t_chart:
        frames_by = st.session_state.get("sr_frames", {})
        if setups:
            pick = st.selectbox(_T("Idea", "الفكرة"), list(range(len(setups))),
                                format_func=lambda i: f"{setups[i]['label']} · {REG_AR(setups[i]['id'])}", key="sr_pick")
            s = setups[pick]
            df = frames_by.get(s["asset"], {}).get(s["sig_tf"])
            if df is not None and len(df):
                from modules import chart_scan
                k = min(len(df), 80)
                st.markdown(chart_scan.mini_chart_svg(df.tail(k).reset_index(drop=True), bars=k, w=760, h=320,
                                                       lines=[(0, p, k - 1, p) for p in (s["entry"], s["stop"], s["t1"])]),
                            unsafe_allow_html=True)
            else:
                st.info(_T("No candles for this timeframe.", "مفيش شموع للفريم ده."))
        else:
            st.info(_T("Press Refresh first.", "اضغط تحديث الأول."))
    with t_lib:
        for sid, meta in S.REGISTRY.items():
            st.markdown(f"**{REG_AR(sid)}** · {meta['tfs']} · *{S.NOT_EVIDENCE}*")
        assets = [a for a, _, _ in universe(int(n))] if st.session_state.get("sr_frames") else []
        if assets and st.button(_T("Run backtests on the universe", "شغّل الباكتيست على القايمة"), key="sr_bt"):
            frames_by = st.session_state["sr_frames"]
            for sid in S.REGISTRY:
                sig_tf, ctx_tf = SIG_TF[sid], CTX_TF[sid]
                rs = []
                for a in assets:
                    fr = frames_by.get(a, {})
                    if fr.get(sig_tf) is None or (ctx_tf and fr.get(ctx_tf) is None):
                        continue
                    ctx = {ctx_tf: fr[ctx_tf]} if ctx_tf else {}
                    res = B.run(sid, fr[sig_tf], ctx, preset=cfg["fee"], slippage=cfg["slip"])
                    rs.append(res)
                n_tot = sum(r["n"] for r in rs)
                st.write(f"{REG_AR(sid)}: n={n_tot} · " + _T("pooled t is not computed in this view, so it stays 'not evidence'",
                                                           "t المجمّعة مش محسوبة في العرض ده، فبتفضل 'مش دليل'"))
    with t_bots:
        st.caption(_T("Awareness only: what each platform bot does, when it fits, and where it fails. Not connected to any platform.",
                      "معرفة بس: كل بوت على المنصة بيعمل إيه، ويناسب إمتى، وبيفشل فين. مش متوصل بأي منصة."))
        for b in K.CATALOG:
            flag = "" if b["verified"] else " · ⚠️ " + _T("unverified", "غير مؤكد")
            st.markdown(f"**{b['platform']} - {b['bot']}**{flag}  \n{b['how']}  \n*{_T('fits', 'يناسب')}:* {b['fits']} · *{_T('fails', 'يفشل لما')}:* {b['fails']} · *{_T('fees', 'الرسوم')}:* {b['fees']}  \n[{_T('source', 'المصدر')}]({b['source']})")
        st.markdown("---")
        st.markdown("**" + _T("Reminder for a bot at a time", "تذكير ببوت في وقت معين") + "**")
        a1, a2 = st.columns(2)
        plat = a1.selectbox(_T("Platform", "المنصة"), ["Binance", "OKX"], key="sr_bp")
        bots = [b["bot"] for b in K.by_platform(plat)]
        bot = a2.selectbox(_T("Bot", "البوت"), bots, key="sr_bb")
        sym = st.text_input(_T("Symbol", "الرمز"), "BTC", key="sr_bs").upper()
        d1, d2 = st.columns(2)
        day = d1.date_input(_T("Date (Cairo)", "التاريخ (القاهرة)"), key="sr_bd")
        tm = d2.time_input(_T("Time (Cairo)", "الوقت (القاهرة)"), key="sr_bt")
        note = st.text_input(_T("Note", "ملاحظة"), "", key="sr_bn")
        if st.button(_T("Set reminder", "ضبط التذكير"), key="sr_badd"):
            at = datetime.combine(day, tm, tzinfo=CAIRO).astimezone(timezone.utc).isoformat()
            K.add_alert(plat, bot, sym, at, note)
            st.success(_T("Reminder saved.", "التذكير اتحفظ."))
        now = datetime.now(timezone.utc)
        rows = K.load_alerts()
        for r in K.due(rows, now):
            st.warning(f"⏰ {r['platform']} · {r['bot']} · {r['symbol']} · {r['at_utc']} · {r.get('note', '')}")
            if st.button(_T("Done", "تم"), key=f"sr_done_{r['at_utc']}_{r['symbol']}_{r['bot']}"):
                rows = K.mark_fired(rows, r)
                K._save(rows, K.ALERTS)
                st.rerun()


_AR = {"scalp_5m": "سكالب 5م (15m)", "scalp_15m": "سكالب 15م (1h)", "day_4h": "يومي 4س (1ي)", "swing_1d": "سوينج 1ي (1أ)", "monthly_1w": "شهري 1أ"}


def REG_AR(sid: str) -> str:
    return _AR.get(sid, sid)
