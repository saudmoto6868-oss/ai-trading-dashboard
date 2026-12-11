"""Owner 2026-12-06 "the whole Workspace shifts, the charts flicker": the REAL app (main.py) in headless Chromium, outside network blocked,
with a 2 s server build (like a slow host). Turning auto-refresh on, two auto-refresh reruns and a sidebar click must not move the Workspace
frame (top / height), must not reload it, and must cause no layout shift. Causes found by measuring: the "⏳ Workspace:" line above the
frame was emptied after each build (28 px jump on every rerun), and the auto-refresh element was added above the page, which made Streamlit
remount every element below it (Workspace frame reloaded). MOCK-TESTED ONLY (not the deployed app)."""
import os
import socket
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    from playwright.sync_api import sync_playwright
    import streamlit_autorefresh  # noqa: F401
except ImportError as e:
    print("SKIP:", e)
    sys.exit(0)

tmpd = tempfile.mkdtemp()
wrap, runs_f = os.path.join(tmpd, "slow_main.py"), os.path.join(tmpd, "runs.txt")
open(wrap, "w").write("""import os, sys, time, runpy
open(%r, "a").write("run\\n")   # one line per script run (= rerun count)
ROOT = %r; sys.path.insert(0, ROOT); os.chdir(ROOT)
import modules.page_workspace as PW
_orig = PW.build_ws_payload
def slow(*a, **k):
    time.sleep(2); return _orig(*a, **k)
PW.build_ws_payload = slow
import modules.version_check as VC
VC.banner = lambda: ""   # the "server runs old code" line depends on GitHub vs this checkout (outside state); it is not what this test measures
import streamlit_autorefresh as AR
_ar = AR.st_autorefresh
AR.st_autorefresh = lambda interval=0, **k: _ar(interval=8000, **k)   # test only: refresh every 8 s
runpy.run_path(os.path.join(ROOT, "main.py"), run_name="__main__")
""" % (runs_f, ROOT))
s = socket.socket()
s.bind(("127.0.0.1", 0))
port = s.getsockname()[1]
s.close()
srv = subprocess.Popen([sys.executable, "-m", "streamlit", "run", wrap, "--server.port", str(port), "--server.headless", "true", "--browser.gatherUsageStats", "false"],
                       cwd=ROOT, env=dict(os.environ, PYTHONPATH=ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
base = "http://127.0.0.1:%d/" % port
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1500, "height": 1000})
        pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) or r.request.url[:5] in ("data:", "blob:") else r.abort())
        navs = []
        pg.on("framenavigated", lambda f: navs.append(f.url) if "xpix_ws_lite" in (f.url or "") else None)
        for _ in range(90):
            try:
                pg.goto(base + "?page=0", timeout=5000)
                break
            except Exception:
                time.sleep(1)
        for _ in range(240):
            if any("xpix_ws_lite" in f.url for f in pg.frames):
                break
            pg.wait_for_timeout(500)
        pg.wait_for_timeout(6000)
        pg.evaluate("""() => { window.__ls = []; new PerformanceObserver(l => l.getEntries().forEach(e => window.__ls.push(e.value))).observe({type: 'layout-shift'});
          const x = [...document.querySelectorAll('iframe')].find(i => (i.src || '').includes('xpix_ws_lite')); x.__tag = 1; x.contentWindow.__tag = 1;
          window.__ft = new Set(); const f = () => { const r = x.getBoundingClientRect(); window.__ft.add(Math.round(r.top + scrollY) + '/' + Math.round(r.height)); requestAnimationFrame(f); }; f();
        }""")
        navs.clear()
        runs0 = len(open(runs_f).read().split())
        pg.locator('input[aria-label="Auto-refresh (live data)"]').first.evaluate("e => e.click()")
        pg.wait_for_timeout(22000)   # >= 2 auto-refresh reruns (each with the 2 s build)
        pg.locator('input[aria-label="Play sound on NEW strong signals"]').first.evaluate("e => e.click()")
        pg.wait_for_timeout(5000)
        out = pg.evaluate("""() => { const x = [...document.querySelectorAll('iframe')].find(i => i.__tag); let win = false; try { win = !!(x && x.contentWindow.__tag); } catch (e) {}
          return {ft: [...window.__ft], ls: window.__ls, el: !!x, win}; }""")
        out["runs"] = len(open(runs_f).read().split()) - runs0
        b.close()
finally:
    srv.terminate()
assert out["runs"] >= 3, ("auto-refresh did not rerun", out)
assert out["el"] and out["win"] and not navs, ("the Workspace frame was remounted / reloaded", navs, out)
assert len(out["ft"]) == 1, ("the Workspace frame moved or changed height", out["ft"])
assert not out["ls"], ("layout shifts on the page", out["ls"])
print("ok ws no shift: %d reruns (auto-refresh on + 2 s build), frame %s fixed, 0 reloads, 0 layout shifts" % (out["runs"], out["ft"][0]))
