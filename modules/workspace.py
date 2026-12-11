"""
FREE-FORM WORKSPACE (Streamlit tab)
Embeds modules/workspace_app.html - a self-contained, client-side trading
workspace: draggable / resizable / minimisable / maximisable widgets (chart,
DOM, Time & Sales, Limit Tracking, watchlist, news, video, notes), our own
canvas candlestick chart with working zoom / pan / timeframes, and an
English / Arabic switch.

It talks to OKX's public REST API straight from the viewer's browser, so it
updates by itself without Streamlit reruns. No API key, no login, nothing
stored on a server (layout is kept in the browser's localStorage).
"""

from __future__ import annotations
import functools
import os
import time

import json
from pathlib import Path

_TEMPLATE = Path(__file__).with_name("workspace_app.html")


def _smt_pairs():
    try:
        from modules.smt import SMT_PAIRS
        return SMT_PAIRS
    except Exception:
        return []


def _gann_oos() -> dict:
    """Out-of-sample Gann zone result per timeframe from the weekly lab (data/strategy_lab.json); {} if missing."""
    import numpy as np
    path = Path(__file__).resolve().parent.parent / "data" / "strategy_lab.json"
    try:
        mt = path.stat().st_mtime
        if _OOS_CACHE.get("mt") == mt:
            return _OOS_CACHE["v"]
        gz = json.loads(path.read_text()).get("gzone") or {}
    except Exception:
        return {}
    out = {}
    for tf, rs in gz.items():
        a = np.asarray(rs, float)
        if a.ndim != 2 or len(a) < 2:
            continue
        d = a[:, 0] - a[:, 1]; sd = d.std(ddof=1)
        out[str(tf).lower()] = {"n": int(len(a)), "win": round(100 * float((a[:, 0] > 0).mean()), 1), "avg": round(float(a[:, 0].mean()), 3),
                                "rnd": round(float(a[:, 1].mean()), 3), "t": round(float(d.mean() / (sd / np.sqrt(len(d)))), 2) if sd > 0 else 0.0}
    _OOS_CACHE.update(mt=mt, v=out)
    return out


_OOS_CACHE: dict = {}

UI_THEMES = [("classic", "Classic"), ("lux", "1 · Less is More"), ("hud", "2 · Orbit HUD"), ("ember", "3 · Ember"), ("sunset", "4 · Sunset"),
             ("emerald", "5 · Emerald"), ("neon", "6 · Neon"), ("mono", "7 · Mono Data"), ("grafana", "8 · Grafana"), ("blueprint", "9 · Blueprint"),
             ("slate", "10 · Slate Mint"), ("frost", "11 · Frost Glass"), ("gold", "12 · Black Gold"), ("amber", "13 · Amber Cockpit"), ("dusk", "14 · Dusk"),
             ("cyber", "15 · Cyber"), ("nogray", "16 · No Gray"), ("deerflow", "17 · DeerFlow Dot Matrix")]
# themes 3-9 (owner pictures 2026-10-18) share one engine: a palette -> CSS variables for the page, the top bar and the Workspace (+ chart colours).
# keys: bg page, panel/panel2 cards (see-through over the blurred picture), solid = card in front, line, txt, mut, acc accent, ink text on accent,
# up/dn candles, rad corner radius px, font, tt text-transform of titles, ls letter-spacing, glow card shadow
UI_PALETTES = {
    "ember":     dict(bg="#0f0f10", panel="rgba(28,28,30,.84)", panel2="rgba(44,44,47,.88)", solid="rgba(24,24,26,.97)", line="rgba(255,255,255,.08)", txt="#ececec", mut="#8e8e93",
                      acc="#ff5a36", ink="#1a0b06", up="#d9d9d9", dn="#ff5a36", rad=16, font="", tt="none", ls="0", glow="0 10px 30px rgba(0,0,0,.45)"),
    "sunset":    dict(bg="#22252b", panel="rgba(36,39,46,.84)", panel2="rgba(48,52,61,.88)", solid="rgba(32,35,41,.97)", line="rgba(255,255,255,.07)", txt="#ece8e2", mut="#9a958e",
                      acc="#f08a4b", ink="#1d0f06", up="#3fd0c9", dn="#f0784b", rad=14, font="", tt="none", ls="0", glow="0 12px 32px rgba(0,0,0,.4)"),
    "emerald":   dict(bg="#131516", panel="rgba(24,27,28,.82)", panel2="rgba(34,38,39,.86)", solid="rgba(20,22,23,.97)", line="rgba(45,224,185,.16)", txt="#dfe7e5", mut="#7d8a87",
                      acc="#2de0b9", ink="#03201a", up="#2de0b9", dn="#ff5c6c", rad=4, font="", tt="uppercase", ls=".08em", glow="0 0 18px rgba(45,224,185,.10)"),
    "neon":      dict(bg="#050505", panel="rgba(9,9,9,.9)", panel2="rgba(18,18,18,.92)", solid="rgba(6,6,6,.98)", line="rgba(255,255,255,.06)", txt="#f2f2f2", mut="#8a8a8a",
                      acc="#39ff7a", ink="#022b10", up="#39ff7a", dn="#ff3b3b", rad=18, font="", tt="none", ls="0", glow="0 0 24px rgba(57,255,122,.10)"),
    "mono":      dict(bg="#0a0a0a", panel="rgba(10,10,10,.9)", panel2="rgba(18,18,18,.92)", solid="rgba(8,8,8,.98)", line="rgba(255,255,255,.26)", txt="#e6e6e6", mut="#8c8c8c",
                      acc="#ffffff", ink="#000000", up="#e6e6e6", dn="#6f6f6f", rad=0, font="ui-monospace,Menlo,Consolas,monospace", tt="uppercase", ls=".1em", glow="none"),
    "grafana":   dict(bg="#111217", panel="rgba(24,27,31,.96)", panel2="rgba(32,36,41,.98)", solid="#181b1f", line="#2c3235", txt="#d8d9da", mut="#8e8e8e",
                      acc="#5794f2", ink="#ffffff", up="#73bf69", dn="#f2495c", rad=3, font="Inter,Roboto,'Segoe UI',sans-serif", tt="none", ls="0", glow="none"),
    "blueprint": dict(bg="#000000", panel="rgba(3,4,8,.86)", panel2="rgba(10,12,20,.9)", solid="rgba(2,3,6,.98)", line="rgba(150,175,255,.20)", txt="#e8ecff", mut="#8790b0",
                      acc="#9db8ff", ink="#05081a", up="#8fd3ff", dn="#c08fff", rad=2, font="", tt="uppercase", ls=".12em", glow="none"),
    # themes 10-16 (owner's second picture set, 2026-10-18)
    "slate":     dict(bg="#1f272b", panel="rgba(44,54,58,.84)", panel2="rgba(56,68,73,.88)", solid="rgba(38,47,51,.97)", line="rgba(126,232,214,.14)", txt="#e6eeee", mut="#8fa1a3",
                      acc="#6fe3cf", ink="#062220", up="#6fe3cf", dn="#ff7a7a", rad=10, font="", tt="uppercase", ls=".14em", glow="0 10px 28px rgba(0,0,0,.35)"),
    "frost":     dict(bg="#1a2233", panel="rgba(255,255,255,.08)", panel2="rgba(255,255,255,.13)", solid="rgba(28,34,48,.93)", line="rgba(255,255,255,.18)", txt="#f3f5fa", mut="#aab3c5",
                      acc="#b9a6ff", ink="#160e33", up="#4fd6b0", dn="#ff8a8a", rad=18, font="", tt="none", ls="0", glow="0 8px 32px rgba(0,0,0,.28)"),
    "gold":      dict(bg="#0b0b0b", panel="rgba(17,16,14,.9)", panel2="rgba(26,24,20,.92)", solid="rgba(12,11,10,.98)", line="rgba(201,169,97,.24)", txt="#efe6d2", mut="#9b927f",
                      acc="#c9a961", ink="#1c1406", up="#d8be82", dn="#e06c5a", rad=2, font="", tt="none", ls=".02em", glow="0 12px 30px rgba(0,0,0,.55)"),
    "amber":     dict(bg="#0c0d0f", panel="rgba(20,21,24,.9)", panel2="rgba(30,31,35,.92)", solid="rgba(14,15,17,.98)", line="rgba(255,196,0,.16)", txt="#f1f1ee", mut="#8f8f8a",
                      acc="#ffc400", ink="#241a00", up="#ffd23f", dn="#ff5a5a", rad=6, font="", tt="uppercase", ls=".06em", glow="0 0 22px rgba(255,196,0,.10)"),
    "dusk":      dict(bg="#241c26", panel="rgba(46,34,44,.84)", panel2="rgba(60,44,56,.88)", solid="rgba(40,30,38,.97)", line="rgba(255,170,130,.14)", txt="#f5e6dc", mut="#a8928c",
                      acc="#f4a07a", ink="#2a1208", up="#ffc29a", dn="#b97cff", rad=16, font="", tt="none", ls="0", glow="0 12px 32px rgba(0,0,0,.4)"),
    "cyber":     dict(bg="#071216", panel="rgba(8,22,27,.88)", panel2="rgba(12,32,38,.9)", solid="rgba(6,16,20,.98)", line="rgba(0,229,255,.16)", txt="#dff9ff", mut="#6f9aa4",
                      acc="#00e5ff", ink="#001a20", up="#00e5ff", dn="#ff9f1c", rad=2, font="", tt="uppercase", ls=".1em", glow="0 0 20px rgba(0,229,255,.10)"),
    # theme 17 (owner picture 2026-10-24, "DeerFlow AIoT dashboard"): warm peach-to-charcoal page, near-black rounded cards, off-white text, ONE vivid orange-red accent, mono labels with dot-matrix numbers.
    # `extra` = raw CSS appended after the palette stylesheet (Streamlit page + Workspace): the dot-matrix display font for big numbers / titles, numbered small caps labels, a glowing status dot.
    "deerflow":  dict(bg="#1c1a18", panel="rgba(20,19,18,.93)", panel2="rgba(32,30,28,.95)", solid="rgba(15,14,13,.98)", line="rgba(255,255,255,.07)", txt="#ededed", mut="#8d8a86",
                      acc="#ff4a1c", ink="#1a0600", up="#e9e9e9", dn="#ff4a1c", rad=18, font="'JetBrains Mono','Space Mono','DotGothic16',ui-monospace,Menlo,Consolas,monospace", tt="uppercase", ls=".07em",
                      glow="0 16px 36px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.05)",
                      extra="@import url('https://fonts.googleapis.com/css2?family=Doto:wght@500;800&family=JetBrains+Mono:wght@400;600&display=swap');"
                            ".uk-val,.uk-sv,[data-testid='stMetricValue'],.stApp h1{font-family:'Doto','DotGothic16',ui-monospace,monospace!important;font-weight:800!important;letter-spacing:.04em}"
                            ".uk-card,.uk-strip,.uk-panel{border-radius:18px!important}.uk-lbl,.uk-sl{color:#8d8a86!important}"
                            ".uk-card.up,.uk-card.down,.uk-card.warn{box-shadow:0 14px 30px rgba(0,0,0,.5)!important}"
                            ".uk-sv[style*='0ecb81'],.uk-val[style*='0ecb81']{color:#ededed!important}"
                            "button[data-variant='pills'],button[data-variant='segmented_control']{background:#1a1918!important;border:1px solid rgba(255,255,255,.12)!important}"
                            "button[data-variant='pills'] p,button[data-variant='pills'] span,button[data-variant='segmented_control'] p,button[data-variant='segmented_control'] span{color:#ededed!important}"
                            "button[data-variant='pills'][aria-checked='true'],button[data-variant='segmented_control'][aria-checked='true']{background:rgba(255,74,28,.14)!important;border-color:#ff4a1c!important}"
                            "button[data-variant='pills'][aria-checked='true'] p,button[data-variant='segmented_control'][aria-checked='true'] p{color:#ff4a1c!important}"
                            "[data-testid='stSelectbox'] [role='group'],[data-testid='stNumberInputContainer']{background:#1a1918!important;border:1px solid rgba(255,255,255,.12)!important;border-radius:12px!important}"
                            "[data-testid='stSelectbox'] [role='group'] *,[data-testid='stNumberInputContainer'] *{color:#ededed!important}"
                            "body.ui-deerflow .logo,body.ui-deerflow .chip{font-family:'Doto','DotGothic16',ui-monospace,monospace}"),
    "nogray":    dict(bg="#000000", panel="rgba(10,10,10,.92)", panel2="rgba(20,20,20,.94)", solid="rgba(5,5,5,.98)", line="rgba(255,255,255,.14)", txt="#ffffff", mut="#9a9a9a",
                      acc="#19e6c1", ink="#00231d", up="#19e6c1", dn="#f2f2f2", rad=0, font="", tt="uppercase", ls=".08em", glow="0 14px 30px rgba(0,0,0,.6)"),
}


def ui_vars(theme: str) -> dict:
    """Palette of an engine theme (themes 3-16), {} for Classic / 1 / 2 (they have their own hand-made CSS)."""
    return dict(UI_PALETTES.get(theme, {}))


_UI_BG = {"lux": "lux_bg.jpg", "hud": "hud_bg.jpg", **{k: k + "_bg.jpg" for k in ("ember", "sunset", "emerald", "neon", "mono", "grafana", "blueprint",
                                                                                     "slate", "frost", "gold", "amber", "dusk", "cyber", "nogray", "deerflow")}}


@functools.lru_cache(maxsize=1)
def presenter_faces() -> dict:
    """Small copies of static/mrx/*.jpg as data URIs: a fallback when the browser cannot reach Streamlit's static files (cloud paths)."""
    import base64, io
    out = {}
    d = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static", "mrx")
    for k in ("photo", "mid", "open", "blink"):
        f = os.path.join(d, k + ".jpg")
        if not os.path.exists(f):
            continue
        try:
            from PIL import Image
            im = Image.open(f).convert("RGB")
            im = im.resize((round(im.width * 620 / im.height), 620))
            buf = io.BytesIO()
            im.save(buf, "JPEG", quality=78, optimize=True)
            out[k] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
        except Exception:
            pass
    return out if "photo" in out else {}


def ui_theme_bg(theme: str) -> str:
    """Pre-blurred background picture of a dashboard theme as a data URI ('' if none)."""
    import base64
    f = _UI_BG.get(theme)
    if not f:
        return ""
    try:
        return "data:image/jpeg;base64," + base64.b64encode((Path(__file__).resolve().parent / "themes" / f).read_bytes()).decode()
    except Exception:
        return ""


# Mr X (the presenter) is in development: off by default. Set MRX_LIVE=1 in the environment / Secrets only when we launch officially.
MRX_LIVE = os.environ.get("MRX_LIVE", "").strip() == "1"


def _spot_snapshot() -> dict:
    try:
        from modules import spot_snapshot
        return spot_snapshot.load()
    except Exception:
        return {}


def workspace_cfg(symbols: list, news: list | None = None, lang: str = "en",
                         api_base: str = "https://www.okx.com", alerts: list | None = None,
                         ws_base: str = "wss://ws.okx.com/ws/v5", seed: dict | None = None, scan: dict | None = None, links: list | None = None,
                         filters: dict | None = None, ready: list | None = None, smt: list | None = None, scanning: bool = False,
                         asset_cls: str = "Crypto", meme: list | None = None, world: list | None = None, tfstats: dict | None = None, cmc: dict | None = None, macrof: dict | None = None, stockf: dict | None = None, world_errs: list | None = None, yf: dict | None = None,
                         fh_token: str = "", cal: list | None = None, ui_theme: str = "", ui_bg: str = "", ui_mat: str = "", solo: str = "", radar: dict | None = None) -> str:
    news = list(news or [])
    status = [str(n.get("headline", "")) for n in news if n.get("status")]   # placeholder rows from the news fetcher = status lines, not headlines
    if world_errs:
        status.append("World feeds failed: " + ", ".join(str(e) for e in world_errs[:6]))
    cfg = {
        "symbols": list(symbols),
        "feedStatus": status,
        "news": [
            {
                "headline": str(n.get("headline", "")),
                "source": str(n.get("source", "")),
                "url": str(n.get("url", "")),
                "summary": str(n.get("summary", "")),
                "datetime": str(n.get("datetime", "")),
            }
            for n in news if not n.get("status")
        ],
        "alerts": list(alerts or []),
        "lang": lang if lang in ("en", "ar") else "en",
        "apiBase": api_base,
        "wsBase": ws_base,
        "seed": seed,
        "scan": scan or {},
        "links": links or [],
        "filters": filters or {},
        "ready": list(ready or []),
        "smtx": list(smt or []),   # intermarket SMT events (the existing "smt" key holds the pair list for the chart indicator) (modules/intermarket.chips): shown on the strip / ribbon as their own chips
        "scanning": bool(scanning),
        "cls": asset_cls,
        "tfstats": tfstats or {},
        "smt": [list(x) for x in _smt_pairs()],
        "world": [{k: v for k, v in n.items() if k in ("headline", "source", "url", "summary", "datetime", "ts", "topic", "lang")} for n in (world or [])],
        "meme": list(meme or []),
        "cmc": cmc or {},
        "macrof": macrof or {},
        "stockf": stockf or {},
        "yf": yf or {},
        "fhToken": str(fh_token or ""),
        "fpServer": _fp_server(),
        "gannoos": _gann_oos(),
        "build": _build_id(),
        "ui": ui_theme or "", "uiBg": ui_bg or "", "mrxOn": MRX_LIVE, "mat": ui_mat or "", "uiVars": ui_vars(ui_theme or ""), "mrx": presenter_faces() if MRX_LIVE else {},   # dashboard theme from the top bar (+ its blurred background image as a data URI)
        "cal": [{k: e.get(k) for k in ("title", "country", "ts", "impact")} for e in (cal or [])][:120],   # economic calendar for the news check   # browser-visible on purpose (websocket from the viewer); empty = feature off
        "solo": solo if solo in ("chart", "radar", "spot") else "",   # "chart" = chart-only widget (RSI page); "radar" = the Radar page grid (modules/ws/24f_radar.js); empty = the full Workspace
        "radar": radar or {},   # {cols, h, items:[{sym, tf, tag, info, pts}]} for solo="radar" (main.py render_chart_scanner)
        "spot": _spot_snapshot(),
        "taker": _taker_cfg(),   # real taker buy / sell per candle from OKX (modules/taker_flow.py, fetched by the background worker) for the CVD pane
        "ledger": _ledger_cfg(),   # per-strategy track record from the signal ledger (modules/signal_ledger.py) for the chart's "what is this?" card
        "strat": _strat_cfg(),   # per-strategy setup boxes (modules/strategy_marks.py, precomputed by scripts/build_strat_marks.py)
        "x77": _x77_cfg(),   # X77 widget: detector key -> school, Arabic names + explanations (modules/x77_detect.py)   # Spot desk snapshot (docs/spot/snapshot.json, written daily; owner 2026-11-15)
    }
    return cfg


def build_workspace_html(*args, **kw) -> str:
    """The full page: the template with the page data (workspace_cfg) baked in."""
    # "</" inside a <script> block would end it early
    payload = json.dumps(workspace_cfg(*args, **kw), ensure_ascii=False).replace("</", "<\\/")
    return _template_text().replace("__CONFIG__", payload, 1)


_TPL_CACHE: dict = {}


def _template_text() -> str:
    """The 1.15 MB template was re-read from disk on every Streamlit rerun; cache it, reload only when the file changes."""
    mt = _TEMPLATE.stat().st_mtime_ns
    if _TPL_CACHE.get("mt") != mt:
        _TPL_CACHE["mt"] = mt
        _TPL_CACHE["text"] = _TEMPLATE.read_text(encoding="utf-8")
    return _TPL_CACHE["text"]


def _strat_cfg() -> dict:
    """{'SYMBOL|tf': payload} of the precomputed strategy setup boxes; {} when none were built yet (the chart then shows nothing)."""
    try:
        from modules import strategy_marks as _sm
        raw = _sm.load_all()   # canonical keys only (no copies: the page embeds each payload once)
        alias = {}
        for key in raw:   # the chart names differ from the lab: BTC-USDT -> BTC-USDT-SWAP (OKX perp), 1h -> 1H
            sym, tf = key.split("|", 1)
            syms = {sym} | ({sym + "-SWAP"} if sym.endswith("-USDT") else set())
            tfs = {tf, tf.upper(), tf[:-1] + tf[-1].upper()}
            for sy in syms:
                for tt in tfs:
                    if f"{sy}|{tt}" not in raw:
                        alias[f"{sy}|{tt}"] = key
        out = {}
        for key, p in raw.items():   # compact form: a key table + one short array per setup (the page is ~10x smaller)
            keys = sorted({m["key"] for m in p.get("marks", [])})
            kidx = {k: i for i, k in enumerate(keys)}
            cols = [next(m["colour"] for m in p["marks"] if m["key"] == k) for k in keys]
            rows = [[kidx[m["key"]], 1 if m["side"] == "LONG" else -1, m["t"], m["te"],
                     float(f"{m['entry']:.6g}"), float(f"{m['stop']:.6g}"), float(f"{m['target']:.6g}"), round(m["r"], 2)]
                    for m in p["marks"]]
            out[key] = {"symbol": p["symbol"], "tf": p["tf"], "k": keys, "c": cols, "m": rows}
        out["_alias"] = alias
        return out
    except Exception:
        return {}


def _x77_cfg() -> dict:
    try:
        from modules.x77_detect import js_config
        return js_config()
    except Exception:   # the widget then says "no X77 map"; the Workspace must never fail on it
        return {}


def seed_from_df(symbol: str, tf: str, df, bars: int = 200) -> dict | None:
    """Snapshot of recent candles (from the server side) shown only if the
    browser cannot reach OKX directly, so the chart is never blank."""
    try:
        d = df.iloc[:-1].tail(bars)  # drop the forming candle so the page HTML stays stable between refreshes
        rows = [[int(t.timestamp() * 1000), float(o), float(h), float(l), float(c), float(v)]
                for t, o, h, l, c, v in zip(d["time"], d["open"], d["high"], d["low"], d["close"], d["volume"])]
        return {"sym": symbol, "tf": {"1h": "1H", "1d": "1D", "1w": "1W"}.get(tf, tf), "rows": rows}
    except Exception:
        return None


def _build_id() -> str:
    """Short git commit of the running code ('' when it cannot be read): shown in the Workspace bar so the owner can see at once which build is live (after a merge the app needs a few minutes + a Reboot)."""
    import re
    try:
        import subprocess
        r = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=str(Path(__file__).resolve().parent.parent), capture_output=True, text=True, timeout=3)
        v = r.stdout.strip()
        if r.returncode == 0 and re.fullmatch(r"[0-9a-f]{6,40}", v):
            return v
    except Exception:
        pass
    try:   # no git binary: read .git/HEAD (and the ref file it points to)
        g = Path(__file__).resolve().parent.parent / ".git"
        h = (g / "HEAD").read_text().strip()
        if h.startswith("ref:"):
            h = (g / h.split(" ", 1)[1].strip()).read_text().strip()
        if re.fullmatch(r"[0-9a-f]{40}", h):
            return h[:7]
    except Exception:
        pass
    return ""


def _taker_cfg() -> dict:
    try:
        from modules import taker_flow
        return taker_flow.cfg()
    except Exception:
        return {}


def _ledger_cfg() -> dict:
    """{strategy: {n, sig, lvl, win, avg, style}} from the signal ledger, for the chart card. Small; {} when there is no ledger or on any error."""
    try:
        from modules import signal_ledger as SL
        out = {}
        for k, r in list(SL.stats(by="src").items())[:60]:
            b = r.get(r.get("best_style") or "split") or {}
            out[k] = {"n": r.get("n", 0), "sig": r.get("signals", 0), "lvl": r.get("level"), "win": b.get("win_pct"), "avg": b.get("avg_r"), "style": r.get("best_style")}
        return out
    except Exception:
        return {}


def _fp_server() -> str:
    """FOOTPRINT_SERVER_URL (env or Streamlit Secrets): the base URL of the always-on footprint recorder (recorder/footprint_recorder.py). Empty = the page keeps its own browser store only.
    A URL is not a secret; only https (or localhost for tests) is accepted, a trailing slash is dropped."""
    import os
    v = os.environ.get("FOOTPRINT_SERVER_URL", "")
    if not v:
        try:
            import streamlit as st
            v = str(st.secrets.get("FOOTPRINT_SERVER_URL", "") or "")
        except Exception:
            v = ""
    v = v.strip().rstrip("/")
    return v if v.startswith("https://") or v.startswith("http://localhost") or v.startswith("http://127.0.0.1") else ""


def _fh_token() -> str:
    """FINNHUB_WS_TOKEN (env or Streamlit Secrets): a key the BROWSER uses for the live CFD websocket, so it is visible in the
    page source. Kept separate from FINNHUB_API_KEY on purpose - the server key is never sent to the browser."""
    import os
    v = os.environ.get("FINNHUB_WS_TOKEN", "")
    if not v:
        try:
            import streamlit as st
            v = str(st.secrets.get("FINNHUB_WS_TOKEN", "") or "")
        except Exception:
            v = ""
    return v.strip()


def render_workspace(symbols: list, news: list | None = None, lang: str = "en", height: int = 860,
                     alerts: list | None = None, seed: dict | None = None, scan: dict | None = None, links: list | None = None,
                     filters: dict | None = None, ready: list | None = None, smt: list | None = None, scanning: bool = False,
                     asset_cls: str = "Crypto", meme: list | None = None, world: list | None = None, tfstats: dict | None = None, cmc: dict | None = None, macrof: dict | None = None, stockf: dict | None = None, world_errs: list | None = None, yf: dict | None = None, cal: list | None = None, ui_theme: str = "", ui_bg: str = "", ui_mat: str = "", solo: str = ""):
    import streamlit as st

    # The page data is baked into the iframe HTML, so any change to it reloads the iframe (the blink). Reuse the last HTML
    # while the layout is the same and the data is fresh enough; the browser keeps its own live feeds in the meantime.
    # the template's mtime is part of the key: a new build (UI change) is shown at once, not after the 3-10 min reuse window
    lite = ws_lite()
    fp = (tuple(symbols), lang, asset_cls, ui_theme, ui_bg, ui_mat, height, solo, _TEMPLATE.stat().st_mtime_ns, lite)
    doc = _ws_html_reuse(fp, scanning)
    if doc is None:
        from modules.perf_log import timed
        with timed("render_workspace build (%s)" % ("lite" if lite else "html")):   # PERF_LOG=1 (M0 0.4)
            doc = (workspace_cfg if lite else build_workspace_html)(symbols, news, lang, alerts=alerts, seed=seed, scan=scan, links=links, filters=filters, ready=ready, smt=smt, scanning=scanning, asset_cls=asset_cls, meme=meme, world=world, tfstats=tfstats, cmc=cmc, macrof=macrof, stockf=stockf, world_errs=world_errs, yf=yf, fh_token=_fh_token(), cal=cal, ui_theme=ui_theme, ui_bg=ui_bg, ui_mat=ui_mat, solo=solo)
        if lite:
            doc = _lite_offload(doc)
        st.session_state["ws_html_sent"] = (fp, doc, time.time())
    if lite:   # same page data, but the 1.2 MB script comes from the browser's cache (M1 phase 2 / P4)
        _lite_component()(cfg=doc, stamp=str(st.session_state["ws_html_sent"][2]), js=_LITE.get("js", ""), height=height, key="ws_lite_" + (solo or "main"), default=None)
        return
    st.iframe(doc, height=height, alt="Live market workspace")


def ws_lite() -> bool:
    """WS_LITE (env or Streamlit Secrets; default ON since 2026-12-04): serve the Workspace as a component whose script the browser keeps.
    Owner 2026-12-04 "slow, data not right": the classic page re-sent 1.4 MB and rebuilt every chart on each data refresh (every 3-10 min),
    each rebuild re-loaded every chart's candles from OKX (rate limits -> old saved candles). WS_LITE=0 or ?ws_lite=0 = the classic page.
    A link with ?ws_lite=1 or ?ws_lite=0 overrides it, so the owner can compare both on the same app."""
    try:
        import streamlit as st
        q = str(st.query_params.get("ws_lite", "") or "")
        if q in ("0", "1"):
            return q == "1"
        v = os.environ.get("WS_LITE", "") or str(st.secrets.get("WS_LITE", "") or "")
    except Exception:
        v = os.environ.get("WS_LITE", "")
    return v.strip().lower() not in ("0", "false", "off", "no")


# Loader of the lite page: asks Streamlit for the page data, then runs the script from the browser's Cache API (Streamlit
# serves component .js with "Cache-Control: public" and no validator, so the plain HTTP cache does not keep it).
# New page data (a new stamp) is applied in place by Ws.applyCfg; a layout change reloads the frame, like a new st.iframe document did.
_LITE_LOADER = """<script>
(function(){
  const JS = "__JS__", send = (type, x) => window.parent.postMessage(Object.assign({isStreamlitMessage:true, type}, x || {}), "*");
  let stamp = null, CUR = JS;   // CUR: the script the server names now (args.js), JS: the one this index.html was written with
  const code = async () => { try { const c = await caches.open("xpix-ws-lite"); let r = await c.match(CUR);
      if (!r){ const f = await fetch(CUR); if (!f.ok) throw new Error("HTTP " + f.status); await c.put(CUR, f.clone()); r = f;
        (await c.keys()).forEach(k => { if (!k.url.endsWith("/" + CUR)) c.delete(k); }); }
      return await r.text(); }
    catch(e){ const f = await fetch(CUR); return await f.text(); } };   // no Cache API (plain http): normal fetch
  window.addEventListener("message", async ev => { const d = ev.data || {}; if (d.type !== "streamlit:render") return; const a = d.args || {};
    send("streamlit:setFrameHeight", {height: a.height || 860});
    if (a.js && /^app[.][0-9a-f]{8}[.]js$/.test(a.js)) CUR = a.js;   // the server names the current script: an index.html the browser kept from an older build still runs the new code
    if (stamp === null){ stamp = a.stamp; window.__WS_CFG__ = a.cfg || {}; const s = document.createElement("script"); s.textContent = await code(); document.body.appendChild(s); }
    else if (a.stamp !== stamp){ stamp = a.stamp; let ok = false;   // new page data: applied in place when only data changed (Ws.applyCfg), else a reload
      try { ok = typeof Ws !== "undefined" && !!Ws.applyCfg && Ws.applyCfg(a.cfg || {}); } catch(e){ console.error(e); }
      if (!ok) location.reload(); } });
  send("streamlit:componentReady", {apiVersion:1});
})();
</script>
"""
_LITE: dict = {}


def _lite_component():
    """Split the template once per build into index.html (style + boot + loader) and app.<sha8>.js (the script) and serve them as a component."""
    import hashlib
    import tempfile
    tpl = _template_text()
    if _LITE.get("mt") != _TPL_CACHE["mt"]:
        i = tpl.index("__CONFIG__")
        s, e = tpl.rindex("<script>", 0, i), tpl.rindex("</script>")
        js = tpl[s + len("<script>"):e].replace("__CONFIG__", "window.__WS_CFG__", 1)
        name = "app.%s.js" % hashlib.sha256(js.encode("utf-8")).hexdigest()[:8]
        d = _lite_dir()
        d.mkdir(exist_ok=True)
        # shortcut: old app.*.js files stay in the temp folder (a frame still on the old index may ask for one); fine until builds pile up
        for fn, text in ((name, js), ("index.html", tpl[:s] + _LITE_LOADER.replace("__JS__", name) + tpl[e + len("</script>"):])):
            tmp = d / (fn + ".tmp")
            tmp.write_text(text, encoding="utf-8")
            os.replace(tmp, d / fn)
        if "fn" not in _LITE:
            from streamlit.components.v1 import declare_component
            _LITE["fn"] = declare_component("xpix_ws_lite", path=str(d))
        _LITE["mt"], _LITE["js"] = _TPL_CACHE["mt"], name
    return _LITE["fn"]


def _lite_offload(doc: dict) -> dict:
    """Lite page data without the 2.3 MB strategy-box table (owner 2026-12-11 "slow, keeps updating, hangs"): component args
    ride on EVERY rerun (each click, each journal save), so the table becomes a file next to the app script (strat.<sha8>.json),
    fetched by the browser once, only when a chart shows the boxes (stratData in 21_drawing_tools.js). Unchanged doc on any error."""
    import hashlib
    if not isinstance(doc, dict) or not doc.get("strat"):
        return doc
    strat = doc["strat"]
    try:
        _lite_component()
        body = json.dumps(strat, separators=(",", ":"))
        name = "strat.%s.json" % hashlib.sha256(body.encode("utf-8")).hexdigest()[:8]
        d = _lite_dir()
        if not (d / name).exists():
            tmp = d / (name + ".tmp")
            tmp.write_text(body, encoding="utf-8")
            os.replace(tmp, d / name)
            for old in d.glob("strat.*.json"):   # keep the newest few: a frame still on older page data may ask for its file
                if old.name != name and time.time() - old.stat().st_mtime > 3600:
                    old.unlink(missing_ok=True)
        out = dict(doc)
        out["strat"] = None
        out["stratUrl"] = name
        return out
    except Exception:
        return doc


def _lite_dir() -> Path:
    import tempfile
    return Path(tempfile.gettempdir()) / "xpix_ws_lite"


WS_HTML_REFRESH_SECS = 180   # send new page data at most this often (when the scan is idle)
WS_HTML_MAX_SECS = 600       # ...and never keep data older than this, even while a scan is still running


def _ws_html_reuse(fp, scanning: bool):
    """Last iframe HTML if it is still good to show, else None (= build a fresh one). Same string = no iframe reload."""
    import streamlit as st
    last = st.session_state.get("ws_html_sent")
    if not last or last[0] != fp:
        return None
    age = time.time() - last[2]
    if age < WS_HTML_REFRESH_SECS or (scanning and age < WS_HTML_MAX_SECS):
        return last[1]
    return None
