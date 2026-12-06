"""Chart flicker guard: a Streamlit rerun with unchanged data must NOT reload the chart iframes (header, Radar grid, RSI heatmap
board, Spot daily-ideas board). The 2.6 chart opens from a collapsed sidebar expander, so it is checked here as
byte-identical HTML (same HTML = the browser keeps the frame). A reload = the browser throws the frame away and rebuilds it = the flash the owner saw.

Real `streamlit run` + headless Chromium, network blocked, candles / symbols / spot desk mocked (MOCK-TESTED ONLY).
Each rerun moves a fake clock 3 minutes ahead (time stamps printed inside a frame must come from the data, not the render).
A frame counts as reloaded when a marker set on its window before the rerun is gone after it.
Run: python3 tests/test_chart_rerun_no_reload_browser.py  (SKIP when playwright / chromium is missing)."""
import os
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("SKIP: playwright not installed (CI installs it from requirements-dev.txt)")
    sys.exit(0)

WRAPPER = r'''
import os, sys, runpy
from datetime import datetime as _dt, timedelta as _td
ROOT = %r
sys.path.insert(0, ROOT)
import numpy as np, pandas as pd, requests, streamlit as st
def _fail(*a, **k): raise requests.exceptions.ConnectionError("blocked in test")
requests.get = _fail; requests.post = _fail; requests.Session.request = _fail
def _frame(seed, n=260):
    r = np.random.default_rng(seed); c = 100 * np.exp(np.cumsum(r.normal(0, 0.01, n))); o = np.concatenate([[c[0]], c[:-1]])
    t = np.arange(n) * 3600_000 + 1_700_000_000_000
    return pd.DataFrame({"time": t, "open": o, "high": np.maximum(o, c) * 1.002, "low": np.minimum(o, c) * 0.998, "close": c, "volume": 100 + r.random(n) * 50})
def _seed(s): return sum(map(ord, s)) %% 1000
from modules import market_cache as MC, rsi_heatmap as RH, spot_ideas as SI, spot_board as SB, spot_brain_view as SBV
MC.fetch_frames = lambda symbols, tfs, limit=300, workers=4, progress=None: ({s: {tf: _frame(_seed(s), max(limit, 260)) for tf in tfs} for s in symbols}, {})
MC.get_klines = lambda sym, tf, limit=300, *a, **k: _frame(_seed(sym), max(limit, 260))
RH._symbols = lambda cls, limit, offset=0: (["BTC-USDT", "ETH-USDT", "SOL-USDT"], "test")
_day = _frame(5, 2600); _day["time"] = pd.date_range("2018-01-01", periods=2600, freq="D")
def _get(sym, tf, limit=300):
    d = _day.set_index("time"); agg = {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
    if tf == "1mo": return d.resample("MS").agg(agg).dropna().reset_index()
    if tf == "1w": return d.resample("W").agg(agg).dropna().reset_index().tail(limit).reset_index(drop=True)
    return _day.tail(limit).reset_index(drop=True)
_real_desk = getattr(SI, "_flk_real", SI.desk); SI._flk_real = _real_desk
SI.desk = lambda *a, **k: _real_desk(_get, [], universe=[("GOLD", "metals", "GOLD")])
runs = st.session_state["_flk_runs"] = st.session_state.get("_flk_runs", -1) + 1
class _Clock(_dt):   # every rerun is 3 minutes later
    @classmethod
    def now(cls, tz=None): return _dt.now(tz) + _td(minutes=3 * runs)
SB.datetime = SBV.datetime = _Clock
q = st.query_params
if "page" not in st.session_state: st.session_state["page"] = int(q.get("pg", 0))
if "sp_tab" not in st.session_state and q.get("sp_tab"): st.session_state["sp_tab"] = int(q["sp_tab"])
os.chdir(ROOT)
runpy.run_path(os.path.join(ROOT, "main.py"), run_name="__main__")
''' % ROOT

CASES = [  # (query, iframe titles that must exist and must survive a rerun)
    ("pg=1", ["Dashboard header and market navigation", "Radar charts"]),
    ("pg=20", ["RSI heatmap map and setup board"]),
    ("pg=11&sp_tab=1", ["Spot market board"]),
]


def _port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close()
    return p


def check_two_six():
    import numpy as np, pandas as pd
    sys.path.insert(0, ROOT)
    from modules import two_six_chart as tc
    r = np.random.default_rng(3); c = 100 * np.exp(np.cumsum(r.normal(0, 0.01, 300))); o = np.r_[c[0], c[:-1]]
    df = pd.DataFrame({"time": pd.date_range("2024-01-01", periods=300, freq="h"), "open": o, "high": np.maximum(o, c) * 1.002,
                       "low": np.minimum(o, c) * 0.998, "close": c, "volume": 1.0})
    plays = tc.setups(tc.bars_from_df(df))[-6:]
    a = tc.chart_html(df, plays); time.sleep(1.1)
    assert a == tc.chart_html(df, plays), "2.6 chart HTML changes between reruns with the same data"


def main():
    check_two_six()
    tmp = tempfile.mkdtemp()
    app = os.path.join(tmp, "flicker_app.py")
    open(app, "w", encoding="utf-8").write(WRAPPER)
    port = _port()
    srv = subprocess.Popen([sys.executable, "-m", "streamlit", "run", app, "--server.headless", "true", "--server.port", str(port),
                            "--browser.gatherUsageStats", "false", "--server.fileWatcherType", "none"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env={**os.environ, "PYTHONPATH": ROOT})
    report, bad = [], []
    try:
        for _ in range(60):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{port}/_stcore/health", timeout=1); break
            except Exception:
                time.sleep(0.5)
        with sync_playwright() as pw:
            try:
                b = pw.chromium.launch()
            except Exception as e:
                print(f"SKIP: chromium not available ({type(e).__name__})"); return 0
            for query, titles in CASES:
                pg = b.new_page(viewport={"width": 1500, "height": 1000})
                pg.route("**/*", lambda r: r.continue_() if "127.0.0.1" in r.request.url or r.request.url.startswith(("data:", "about:", "blob:")) else r.abort())
                pg.goto(f"http://127.0.0.1:{port}/?{query}")
                sel = ",".join(f'iframe[title="{t}"]' for t in titles)
                try:
                    pg.wait_for_function(f"document.querySelectorAll('{sel}').length >= {len(titles)}", timeout=120_000)
                except Exception:
                    have = pg.evaluate("[...document.querySelectorAll('iframe')].map(f => f.title)")
                    bad.append(f"{query}: frames {titles} not shown (have {have})"); pg.close(); continue
                pg.wait_for_function("!document.querySelector('[data-testid=\"stStatusWidget\"] [data-testid=\"stStatusWidgetRunningIcon\"]')", timeout=120_000)
                pg.wait_for_timeout(1500)
                loads = {t: 0 for t in titles}
                for _ in range(2):   # two reruns, nothing changed but the (fake) clock
                    pg.evaluate("[...document.querySelectorAll('iframe')].forEach(f => { try { f.contentWindow.__keep = 1 } catch (e) {} })")
                    pg.keyboard.press("r")
                    pg.wait_for_timeout(800)
                    pg.wait_for_function("!document.querySelector('[data-testid=\"stStatusWidgetRunningIcon\"]')", timeout=120_000)
                    pg.wait_for_timeout(1500)
                    gone = pg.evaluate("""ts => ts.map(t => { const f = document.querySelector(`iframe[title="${t}"]`);
                        try { return !(f && f.contentWindow && f.contentWindow.__keep === 1) } catch (e) { return true } })""", titles)
                    for t, g in zip(titles, gone):
                        loads[t] += int(g)
                report.append(f"{query}: " + ", ".join(f"{t} reloads={n}/2" for t, n in loads.items()))
                bad += [f"{query}: '{t}' reloaded {n}x on a rerun with unchanged data" for t, n in loads.items() if n]
                pg.close()
            b.close()
    finally:
        srv.terminate()
    print("\n".join(report))
    assert not bad, bad
    print("PASS: chart iframes survive reruns with unchanged data (mock-tested only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
