# Live audit 2026-12-07: the app as the owner sees it (read-only)

No code was changed for this audit. Every number below was measured locally on real data. Where a number comes from the code and not from a measurement, the row says so.

## Setup

- **Code**: GitHub `main` at `a37facaa`, which is the PR #360 merge. The baseline was measured earlier on `1aae3a1f`, before #360.
- **Server**: `PERF_LOG=1 streamlit run main.py` on localhost, Streamlit 1.66, macOS, Python 3.11.
- **Data**: real data. OKX REST and Hyperliquid answered with HTTP 200. Yahoo chart answered with HTTP 429, so Yahoo symbols were not covered. No Streamlit secrets were set locally, so the data store, Gemini and the recorder were off.
- **Browser**: Playwright with headless Chromium, viewport 1600×1000, and a fresh context for every run.
- **Runs**: every page ran about 130–175 s with auto-refresh OFF. It then ran again with auto-refresh ON at a 60 s interval. The harness turned the checkbox on in the sidebar and checked the result (`60 checked=True`).
- **Pages covered (16 specs × 2 modes)**:
  - Workspace (BTC) and Workspace `?cls=Metals`, which uses Hyperliquid.
  - Radar, Spot, Technical Office and Lab Summary.
  - Academy, Playbook, Stats (Journal) and Research Hub.
  - AI, Alerts, Prop Firms, Strategy Ledger and Preview.
- **Soak**: the Workspace ran 20 min with auto-refresh ON and 20 min with it OFF. See the soak section.
- **Measurements, injected into every frame**:
  - **Frame reloads**: iframe `load` and `framenavigated` events after the first paint.
  - **Layout shift**: `PerformanceObserver('layout-shift')`, plus the Workspace iframe's top-y sampled every 1 s.
  - **Canvas**: width/height resets, full-canvas `clearRect`, and a check for frames painted one uniform colour ("blank").
  - **Paints**: a `CandleChart.prototype.paint` counter. A paint counts as redundant when the data length, the last candle and the view are all unchanged.
  - **X77 and setups**: the X77 plan list and the top plan's side, sampled every 2 s and keyed on the last CLOSED candle. `readyList()` directions were sampled the same way.
  - **Bridge values**: `streamlit:setComponentValue` messages, counted per iframe.
  - **Errors and slow runs**: console errors and page exceptions; server `PERF` lines (a run over 1 s counts as slow); client run time from the status widget.
- **Positive controls**: each detector fired on a synthetic page. Blank: 1. Resize: 1. Same-size reset: 1. CLS: 0.089.

## Problems (one row per problem, most severe first)

| # | Page | Symptom the owner sees | Measured | Likely cause (file:line) | Severity | Covered by |
|---|------|------------------------|----------|--------------------------|----------|------------|
| 1 | Workspace (all) | The whole app reruns again and again with no input from the owner. The status line, the charts and the widgets keep refreshing, and clicks lag. | **BTC, auto ON**: the journal bridge sent 148 `setComponentValue` in 151 s (about 59/min), which caused **33 full reruns** (13/min); 9 of them took over 1 s, the longest 2.1 s. **BTC, auto OFF**: 38 reruns (15/min), longest 9.3 s. **Metals**: 70 and 63 bridge values, 24 and 20 reruns, 17 and 12 of them over 1 s. **Before #360**: 42 reruns (19/min), 21 over 1 s, longest 4.7 s. **20 min soak, auto OFF**: 2 147 bridge values, 334 reruns, 273 over 1 s, client runs up to 207 s. | `modules/ws/22p_ledger_of.js:10-13` pushes order-flow marks of the **forming** candle (`m.t >= d[n-2].t`) to `ledgerAdd`. The push goes `Ledger.add`, then `modules/journal_bridge/index.html:10-19`, where `flush()` sends again on every `streamlit:render` when the queue changed; the ack shrinks the queue, so a second value follows. Then `modules/journal_sync.py` `sync()` runs and the whole page reruns. | **High** | **No.** #360 does not touch this. #364 changes only `24g_x77_forecast.js`, so the ledger pushes stay. |
| 2 | Workspace, Radar charts | The X77 setup on a chart swaps long and short while the candle has not closed. | Top-plan side flipped while the closed candle stayed the same: **Workspace BTC** 5 of 36 samples (auto OFF) and 4 of 24 (ON). **Radar** 4 of 20 and 4 of 80. **Before #360**: 3 of 32. **20 min soak**: 70 of 592 (ON) and 67 of 616 (OFF). **Metals**: 0 of 80 and 0 of 108. Example: BTC 1D `pic_qm_top` short ↔ `st:orderflow` long. Example: DOT 1H `pic_spring` long ↔ `pic_ma_ribbon_short` short. | `modules/ws/24g_x77_forecast.js:36-47`: the cache is per closed candle, but strategy plans in `_x7reg` (order flow from the forming candle, see row 1) reset it and re-rank the list. | **High** | **#364** (open, "X77: one nominated scenario that does not flip"). It was not re-measured with #364 applied. |
| 3 | Stats (Journal), Strategy Ledger | On the **second** run of the page, the body is replaced by a red error. Any rerun triggers it, including an auto-refresh tick or a click. | Auto ON: `StreamlitValueAssignmentNotAllowedError: st.session_state['perf_csv'] is read-only` (Journal, 2 tracebacks). `... ['sc_now'] is read-only` on Strategy Ledger, which then shows only the error under System check. Screenshots: `img/audit/journal_perf_csv_error.png` and `img/audit/strategy_ledger_sc_now_error.png`. | `main.py:453-461` writes back every key that starts with `perf_` or `sc_` at the top of every run. `perf_csv` is a `file_uploader` (`modules/page_journal.py:71`). `sc_now` is a button (`modules/ledger_page.py:212`) that is missing from `_BUTTON_KEYS`. Streamlit refuses both. | **High** (page broken) | **No** |
| 4 | Radar | The page stays empty for more than a minute on first open. | Server page run: **37–53 s** (`PERF page 1`: 52 934, 53 192, 36 527 and 39 068 ms). First content in the browser after **78–103 s**. A background `scan worker 31 symbols` took 109–145 s at the same time. In the auto-ON run the sidebar did not answer within 15 s, so auto-refresh could not be switched on. | `modules/page_radar.py:273` `_page_1` builds the scan inside the page run. | **High** | **No** |
| 5 | Workspace (cold open) | On first open, the page is short with step captions for 16–27 s. Then the Workspace, journal and guide frames all mount at once and the page jumps down. | Client first run **27.4 s** (BTC, auto OFF) and 16.5 s (Metals). `render_workspace build (lite)` took 5.3–15.2 s on the server. The mount at t≈20–30 s gives **CLS 0.93–0.97**: the `ws_lite_main` iframe moves dy=+169 and the `journal_bridge` container moves dy=−214. Once per session; it did not happen again in the runs. | `modules/page_workspace.py` `_page_0`, then `modules/workspace.py` `render_workspace` (the build is synchronous on a cold cache). The hidden bridges sit above or below the frame and take their height late. | Medium | **No** (#360 fixed the 28 px status jump, not the cold mount) |
| 6 | Workspace (Metals), guide | A red error appears at the bottom of the Workspace. | 1 `StreamlitInvalidLayoutContextError: scope="fragment" can only be specified from @st.fragment-decorated functions during fragment reruns` in 150 s (Metals, auto ON). | `modules/guide_ai.py:272`: `st.rerun(scope="fragment")` runs when the bridge value arrives during a **full** app run (row 1 makes full runs frequent), not a fragment rerun. | Medium | **No** |
| 7 | Workspace, Radar | Charts repaint even when nothing changed (CPU and battery cost; it can look like flicker on slow machines). | Redundant paints: **Workspace BTC** 293 of 772 (38%) and 232 of 694 (33%). **Radar** 1 122 of 1 298 (86%) and 2 536 of 3 002 (84%). **Metals** 802 of 821 (98%) and 1 153 of 1 167 (99%). There were 919–1 346 full-canvas `clearRect` per frame per 150 s. **No blank frame** was caught (blank=0), and no canvas size reset with the same size (`sameReset`=0). | `modules/ws/20_chart_canvas.js:302`: `draw()` schedules `paint()` on every tick without checking whether the data or the view changed. | Low–Medium | Partly **#348** (open; blink on `applyCfg`). The idle repaint is not covered. |
| 8 | Journal, Strategy Ledger, Prop Firms, Playbook (auto ON); Workspace Metals (auto ON) | Every auto-refresh tick moves the page up and down. | 3 shifts per tick: **+47/48, −56, +9 px**, CLS 0.036–0.069. The header iframe reloaded once on Playbook, Journal and Ledger. Metals Workspace: 4 shifts inside `st-key-ws_lite_main` with the same +48/−56/+8 pattern. Workspace BTC: 0 shifts with auto ON. | `main.py:208-209` `st_autorefresh(...)`: the rerun inserts and removes elements above the content (header block). Not traced further. | Low–Medium | Partly **#360** (BTC Workspace was clean in 150 s, but ±27 px came back in the 20 min soak; Metals and the other pages were not clean) |
| 9 | Every page with charts | The open-interest data is missing; the console shows a red CORS error. | 2 console errors per run on Workspace and Radar, and 12 on Radar with auto ON (that run also had one HTTP 429). | `modules/ws/12_news_filters_context.js:111` and `modules/ws/22_panels.js:1290-1291` call OKX `/rubik/stat/contracts/open-interest-volume` from the browser, which OKX blocks by CORS. (CLAUDE.md records the same CORS block for `/rubik/stat/taker-volume`.) | Low | **No** |

### Already fixed by #360 (measured)

- **The 27–28 px Workspace jump (partly fixed).** Before #360, Workspace with auto OFF showed 19 shifts after load, CLS 0.326, all in `st-key-ws_lite_main` at dy ±27; the frame top moved 142 ↔ 169 px. After #360, Workspace BTC with auto ON showed **0 shifts after load**, and the frame top stayed at 169 px in all 13 samples. With auto OFF, the only shifts were the one-time cold mount in row 5. **But in the 20 min soak the ±27 px shift came back in both modes** (see the soak section), so #360 reduces it but does not remove it.
- **Frame reloads with auto ON.** The Workspace frame was reloaded 0 times in the 151 s auto-ON run.

### Not problems

- **Prop Firms** shows "Ignite 1 Step 100K, Phoenix 2 Step LEGACY 100K — nearing inactivity limit!". This is the page's own alert on real local data, not an error.
- **Spot, Technical Office, Lab Summary, Academy, Playbook, Research Hub, AI, Alerts and Preview**: no exceptions, no console errors and no reloads in either mode. Technical Office's first run took 2.7–4.3 s; Lab Summary's took 2.2 s with auto ON.
- **Setup Card / `readyList()` direction**: 0 changes. On BTC the list was empty (n_ready=0) for the whole run. On Metals 62 (auto OFF) and 17 (auto ON) setups stayed stable. Row 2 is about X77 plans, not the ready list.

## Workspace soak (20 min auto ON, 20 min auto OFF)

Workspace BTC, no user input. The auto-ON run lasted 1 262 s; the auto-OFF run lasted 1 220 s.

| Measure | Auto ON (60 s) | Auto OFF |
|---|---|---|
| Journal-bridge `setComponentValue` | **1 796** (about 85/min) | **2 147** (about 106/min) |
| Server full reruns (`PERF page 0`) | 45, of which 44 took over 1 s (median 2.9 s, longest 15.0 s) | **334** (16.6/min), of which 273 took over 1 s (median 1.7 s, longest 15.6 s) |
| `render_workspace build (lite)` over 1 s | 9 | 61 |
| Client runs over 1 s (status widget) | 7, up to **33.6 s** | 37, up to **206.8 s**; 6 runs took over 50 s |
| Layout shifts after load | 5 (1 cold mount, the rest **±27 px** inside `st-key-ws_lite_main`) | 12 (2 cold mount, the rest include **±27 px** inside `st-key-ws_lite_main`) |
| Frame reloads after load | 3 (only the cold mount at t≈44 s) | 3 (only the cold mount at t≈26 s) |
| New canvas elements created | 0 | **12** (panels rebuilt; possible visible blink) |
| Blank frames / same-size canvas reset | 0 / 0 | 0 / 0 |
| Paints, of them redundant | 9 698, 4 907 redundant (51%) | 10 392, 5 278 redundant (51%) |
| X77 top-plan side flips within one closed candle | **70 of 592** samples (12%) | **67 of 616** samples (11%) |
| Exceptions | 0 | 1 (`scope="fragment"`, row 6) |

What the soak adds to the short runs:

- **Row 1 gets worse with time.** The bridge sent 85–106 values per minute. With auto OFF the server never rested: one rerun about every 3.6 s, most of them over 1 s. Client runs piled up behind each other, the longest to 207 s.
- **The ±27 px jump is not fully gone after #360.** It came back inside `st-key-ws_lite_main` during the soak, in both modes. The 150 s runs were too short to show it.
- **X77 flips are steady at about 11–12% of samples**, which is roughly one flip every 17 s.
- **With auto OFF, 12 new canvases appeared.** The panels were rebuilt during the session, and that is a likely source of the "chart blinks" the owner reports. The rebuild path (`applyCfg` versus re-create) was not traced.

## Not tested / limits

- **The deployed app (Streamlit Cloud or Render) was not driven.** Everything ran on localhost. The cloud adds network latency and a shared CPU, so the run times there are likely longer, not shorter.
- **Yahoo (`Y:` symbols)**: HTTP 429 from this machine, so not covered.
- **No secrets locally**: the GitHub data store, Gemini (guide answers and voice), the footprint recorder and the Finnhub WS were off. Rows 1 and 6 may behave differently when they are on.
- **Browser and machine**: headless Chromium on macOS only. Safari, Firefox and mobile were not tested, and neither was the owner's real browser or screen size.
- **Measurement gaps**:
  - Blink was checked as blank frames and same-size canvas resets. A partial repaint that only *looks* like a flash is not detected.
  - Tabs inside pages were clicked only where the harness found `button[role=tab]`.
  - Owner workflows (adding trades, uploading a CSV, asking the guide) were not exercised.
- **PRs not tested**: #364 and #348 were not merged into the tested code, so their effect is not measured here.
- **Sample size**: each run is one sample. Shift and rerun numbers may vary from run to run, and the counts are not statistics.
