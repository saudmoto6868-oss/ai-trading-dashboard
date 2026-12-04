# Spot desk refactor plan (draft, not started)

Status: OWNER APPROVED 2026-12-04. Implementation in progress on `claude/spot-full-2026-12-03`; do not merge into main before final diff review and owner confirmation.
Branch: `claude/multi-asset-bot-plan-q8fhg8` (PR #297 is a draft: do not mark ready, do not merge). No GitLab push.

## Why
- `spot_brain.run()` calls news, flow, COT, ideas, and setups on every call, even when the brain or the page does not need them.
- `spot_learn.report_ar` is dead in production: only its test uses it. The learning job builds its own report (`spot_learn_job.report_text`).
- Owner direction (relayed 2026-11-27): only the brain decides; every other piece is a tool that runs on demand with a TTL cache; visuals re-render from brain output only; any timeframe can be chosen.

## Steps (each one: small change, tests run, commit, push)
1. **Remove dead code.** Delete `spot_learn.report_ar` and its two asserts in `tests/test_spot_learn.py`; keep `report_text` as the only report. No behaviour change in production.
2. **Lazy tools.** Split `spot_brain.run()` so each input is a tool with its own module and TTL cache: news (`spot_news`), flow (`spot_flow`), COT (`spot_inst`), ideas (`spot_ideas`), setups (`spot_setups`). The brain asks for a tool only when a selected horizon needs it. Unused tools are never imported.
3. **Timeframe skills.** A table of skills, each with a timeframe pair, its own entry/stop/target rules, and its own horizon key:
   - scalp 15m–1H · day 4H–1D · swing 1D–1W · monthly 1W–1M · yearly.
   The brain returns a verdict only for the skills the owner picks. The page shows only the picked horizons.
4. **Visuals from brain output only.** `render_key` / `render` take the brain result and nothing else; they never fetch. Refresh is a button that re-runs the brain.
5. **One-screen check.** Re-run the Playwright check (1440×900 and 1440×620, no scroll, no clipped card) after step 3, because the horizon count changes.
6. **Tests after each step:** `tests/test_spot_*.py` plus `tests/test_spot_key_view.py` and the Playwright check. Mark anything not run on live data as not tested.

## What this does NOT change
- No automatic weight changes (owner rule). The learning loop stays as it is.
- No live orders. Spot stays read-only and suggestion-only.
- Data sources unchanged (OKX / Yahoo / Hyperliquid / CFTC / news feeds).

## Decisions for the owner
1. OK to start steps 1–6 in this order?
2. Timeframe pairs above: keep as written, or change any?
3. Which horizons show by default on the key view (scalp, day, swing, monthly, yearly)?

## Progress (2026-11-27, branch `claude/multi-asset-bot-plan-q8fhg8`)
- Step 1 done: dead `report_ar` removed (`b19dd12`).
- Step 2 done (core): `spot_brain.run(horizons=...)` fetches only the inputs the asked horizons need; holdings = all inputs (`d36c4f0`). TTL cache for news 15 min, flow 5 min, COT 1 h (`1f932c6`). Setups are not cached (they depend on the bundle). Tools are still in shared modules, not one module per tool with lazy import: not done.
- Step 3 done (partial): `modules/spot_skills.py`, skill picker on the brain tab (defaults: day, swing, monthly, yearly), key view shows only the asked horizons. **Scalp is listed but unavailable**: the bundle has no 15m / 1H candles yet.
- Step 5 done: one-screen check re-run at 1440×900 and 1440×620, with 4 horizons and with 2. No scroll, no clipped card. Synthetic data only.
- Step 4 (visuals from brain output only) and step 6 (full test pass after each step) are not done as separate items. The full detail mosaic still shows all four horizons.
- Not tested: live data, real Streamlit chrome.

## Progress (2026-12-04, owner approved)
- Brain core: only requested horizons are scored; tool imports/fetches are horizon-gated; news/flow/COT and derived ideas/setups use TTL caches. Holdings no longer force every tool to run.
- Page: no price or FX fetch and no brain calculation on initial page render. The user must press Analyze; refresh is explicit. Static market choices live in pure `spot_universe.py`.
- Visuals: `render` and `render_key` now take only the brain result and omit unrequested horizon panels. Daily forecast tool imports were removed from the view.
- Skills: scalp is 5m–1H and explicitly unavailable until 5m candles are available; day, swing, monthly, yearly remain selectable.
- Learning review: `report_ar` is already absent; setup evidence now groups by detector ID + timeframe. Weights remain fixed.
- Still outstanding: run the full plain-script test suite after the latest fixes; Playwright 1440×900 / 1440×620 with saved screenshots; complete the plan/checklist review; GitLab feature-branch sync; final PR diff review. No live data access.
