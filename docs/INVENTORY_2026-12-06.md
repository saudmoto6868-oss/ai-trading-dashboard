# Inventory of leftovers, 2026-12-06 (read-only)

Scope: what is not yet on GitHub `main` (`6db4269d`), with a verdict for each item.
Verdicts: **KEEP** (bring it in), **ARCHIVE** (keep it, but outside git or as a tag), **DELETE-candidate** (proposal only).
Nothing was deleted. Owner rule: "never delete old Lab items". A deletion happens only after the owner's explicit yes, item by item.

## (a) GitLab-only commits (`origin/main..gitlab/main`, 17 non-merge commits, all 2026-12-01..04)

Finding: most of the code in these commits is **already on GitHub**, through squashed PRs with other SHAs.
`modules/own_orderflow.py`, `tests/test_own_orderflow.py`, `modules/h3_preview.py`, `modules/orderflow_panel.py`,
`modules/unwired_preview.py`, `research/strategies/2.6/h3_zones.py` and `docs/ORDERFLOW_REVIEW.md` are byte-identical
on both hosts. A trial merge of `gitlab/main` into `origin/main` has **no conflicts** and only adds these:

| Commit(s) | What is still missing on GitHub | Verdict | Reason |
|---|---|---|---|
| `8fe89263`, `8caf4386` | Hosted CI templates: `.circleci/config.yml`, `.semaphore/semaphore.yml`, `.buildkite/pipeline.yml`, `cloudbuild.yaml`, `scripts/ci/run_hosted_gates.sh`, `data/ci_provider_matrix.json`, `docs/CI_PROVIDER_MATRIX.md` | KEEP | CircleCI is already connected to the repo, so `.circleci/config.yml` will run on main after merge (owner decides; see PR #354). Others stay idle. They keep the hosts identical. |
| `c59f2468`, `e5af6c90` | `docs/sessions/2026-12-04-hosted-ci-options.md` + activity-log lines | KEEP | Session record (no secrets). |
| `7d89de8e`, `988c0b40`, `253cff31`, `fef979e5`, `2e2ba57f` | Code already on GitHub. Missing: `docs/sessions/2026-12-04-own-orderflow-core.md`, `...-orderflow-merge-and-free-ci.md`, PROJECT_STATUS / MEETING_ROOM / WHITEBOARD lines | KEEP | Records only. |
| `48a8fb83`, `ecf72430`, `9cbf4f05`, `106e9a40` | Code already on GitHub. Missing: PROJECT_STATUS row 30 (2.6 H3 zones) + activity line | KEEP | Status row. |
| `c803ff13`, `73f84798` | Already on GitHub (identical files) | KEEP (no-op) | Nothing to bring. |
| `4a96edf9`, `68a14657` | GeoIntelligence meeting-room note, added then removed (net zero) | KEEP (no-op) | Net change is nothing. |

Action: one merge PR of `gitlab/main` (a real merge, not cherry-picks), so that GitLab `main` becomes an ancestor of
GitHub `main`. After that, `.github/workflows/mirror-gitlab.yml` can fast-forward GitLab.

## (b) Untracked files in the owner's main checkout `/Users/M7/Documents/ai-trading-dashboard` (listed only; nothing changed there)

That checkout is on `main` at `1aab15ba`, which is already on GitHub (7 commits behind).
`e0958b78` is **on no branch**. Its patch is identical to `1aab15ba` (checked with a diff of both patches); only the
parent differs, so it is a pre-rebase copy. There is nothing unpushed to save. One tracked file has uncommitted edits,
`docs/MEETING_BOTS_JARVIS_HERMES.md` (+12 lines, section 7.7, 2026-12-06). Another session is writing it. Left alone.

| Path | Size | Verdict | Reason |
|---|---|---|---|
| `docs/AI_INTEGRATION_PLAN_2026-11-20.md`, `COMPETITOR_GAP_PLAN_…`, `DECISION_HTF_AND_RISK_…`, `FIBONACCI_SK_ELLIOTT_ENTRIES_…`, `ONE_MACHINE_INTEGRATION_…`, `PLATFORM_COMPARISON_AND_CONTINUOUS_BACKTEST_…`, `PREREG_2026-11-20_HTF_AND_RISK.md`, `SCHOOLS_GAP_ELLIOTT_GANN_HARMONIC_…`, `SCHOOLS_MISSING_…`, `THREE_PROJECTS_COMPARISON_…`, `TRADE_REVIEW_…` (11 plans) | 6-27 KB each | KEEP | Research and decisions that other docs refer to. The business plan builds on three of them. No secrets found. |
| `docs/RESEARCH_REMOTE_SENSING_2026-12-05.md` | 0 bytes | DELETE-candidate | Empty file. It also belongs to another subject (remote sensing), so not to this project. |
| `docs/img/setups/*.svg` (5) | 20 KB | KEEP | Setup diagrams (FVG, OB, sweep/CHoCH, VP, Wyckoff spring). |
| `docs/meeting_room/المحادثات/` | **210 MB** | ARCHIVE (local only) | Chat archives from several projects (sewage lift station, openclaw...). The repo is **public**, and chats never go in. Owner rule: one project = one folder, so the non-6868 folders should move to their own projects. Tell the owner; do not move them silently. |
| `tests/test_htf_arms.py`, `test_lab_card.py`, `test_mcp_6868.py`, `test_prop_firms_ssrf.py`, `test_trade_db.py` | small | KEEP | All pass against current `main` (run 2026-12-06). |
| `tests/test_social_analyzer.py` | small | KEEP | Fails here only because `yt_dlp` is not installed. It needs the tool's own deps. |
| `research/htf_arms/results.json` | 24 KB | KEEP | The result behind `DECISION_HTF_AND_RISK`. |
| `research/trade_db/build_db.py`, `research/trade_review/review_desk.py` | small | KEEP | Code behind the trade-review DB and the 6868-brain MCP. |
| `research/trade_db/trade_review.sqlite` | 21 MB | ARCHIVE (local) | Already git-ignored (`research/trade_db/*.sqlite`). Rebuilt by `build_db.py`. |
| `tools/mcp_6868/` | 12 KB | KEEP | The read-only "6868 brain" MCP server. Test passes. |
| `tools/social_analyzer/` (without `__pycache__`) | 52 KB | KEEP | Owner tool. No keys (reads the key from env). |
| `tools/voice_assistant/` | 96 KB | KEEP, with a note | Local Gemini Live companion. Binds `127.0.0.1` only. Security note: `server.py` sends the env `GEMINI_API_KEY` back to the browser (`/config`). That is safe only while it stays on localhost. Never expose it on a network. |
| `scripts/git_backup_sync.sh` | small | KEEP | Owner's local backup + fast-forward-only sync. No secrets (uses the credential helper). |
| `.claude-flow/` (4.9 MB), `.agents/`, `.claude/launch.json`, `.claude/proven-config*.json`, `.claude/.proven-config-version`, `.claude/skills/*`, `.mcp.json`, `.vscode/` | | ARCHIVE (local) | Per-machine agent and editor config. Not app code. `.mcp.json` may name local servers. |
| `Untitled-1.ipynb`, `Untitled-2.ipynb` | 255 B each | DELETE-candidate | Empty notebooks. |
| `.DS_Store` (root, data, docs, modules, research, tests, tools) | | DELETE-candidate | macOS junk. Could go in `.gitignore`. |

## (c) Open PRs and stale branches

Open PRs on GitHub (2026-12-06):

| PR | Branch | Last update | Verdict | Reason |
|---|---|---|---|---|
| #350 | `claude/ws-flicker-215ccd` | 12-05 | KEEP | The ws-flicker session is active on it. Waiting for the owner's "Merge it". |
| #348 (draft) | `claude/orderflow-ui-panel-ghills` | 12-05 | KEEP, check | Both touch `modules/ws/26_snap.js`; #348 also changes `22_panels.js` and `25_guide.js`. Ask the ws-flicker session whether #350 replaces it before closing. |
| #338 (draft) | `feat/spot-dense-views-mainline-2026-12-04` | 12-04 | KEEP, check | Spot dense views. Three sibling branches (`feat/spot-dense-views-*`, `claude/spot-polish-2026-12-04`): pick one and close the rest. |
| #241 (draft) | `ccr-d065c0b2-xezbbv` | 12-04 (opened 11-16) | KEEP, review | Opened 11-16, touches `main.py`, `modules/i18n.py`, lab modules: likely stale against today's main. Not checked whether the merged H3 work covers it. |

Branches: GitHub has **459**, GitLab **102**. The full list, with "commits not on main" and last-commit date, is in
`docs/inventory/branches_2026-12-06.tsv`.

| Group | Count | Verdict | Reason |
|---|---|---|---|
| GitHub, fully contained in `main` | 161 | DELETE-candidate | Nothing is lost: every commit is on `main`. |
| GitLab, fully contained in GitHub `main` | 50 | DELETE-candidate | Same. |
| Not contained, last commit before 2026-11-06 (older than 30 days) | 211 (both hosts) | ARCHIVE | Many PRs here are squash-merged, so a branch can look "not on main" while its content is there. **Assumption, not checked** (the patch-level scan was stopped: too slow on 561 branches). Proposal: tag each as `archive/<name>` first; delete only after the owner says yes. |
| Not contained, last 30 days | 139 (both hosts) | KEEP until reviewed | Includes `gitlab/feat/institutional-intelligence-*` (16-38 commits, active 12-05/06) and `gitlab/github-sync/2026-12-05`. |
| GitHub branches named `gitlab/*` | many | KEEP | Copies made by `scripts/git_backup_sync.sh`. These are backups by design. |

## (d) Stalled rows in `PROJECT_STATUS.md`

| Row | Item | State | Verdict | Reason |
|---|---|---|---|---|
| 4 | Finnhub + Unusual Whales keys | waiting on owner | KEEP (owner) | Needs keys in Secrets. Agents never touch keys. |
| 16 | Coinversa Pulse phase 2 | waiting on owner (approval + REST key) | KEEP (owner) | Same. |
| 18 | TradingView browser control | on hold | ARCHIVE | Owner's personal account. Only what he explicitly allows. |
| 19 | MT5 / Exness | on hold | ARCHIVE | Credentials: never. Revisit only on the owner's request. |
| 24 | Graphify, CMC Skill Hub, Loken V4, logo image, 2.6 video | marginal | ARCHIVE | Marked marginal by the owner. |
| 26 | Material themes from the owner's pictures | waiting for pictures | KEEP (owner) | Blocked on input. |
| 6 | Scanner vs Alerts definition | proposal since 2026-10-16 | KEEP (owner) | Needs the owner to confirm the definition. |
| 22 | Login gate | built, OFF by owner rule until launch | KEEP | Needed for any paid tier. See `docs/BUSINESS_PLAN_2026-12.md`. |
| 23 | Mr X voice presenter | OFF until launch (`MRX_LIVE=1`) | KEEP | Owner rule. |
| — | Server-side OKX proxy (2026-10-19 note) | "NOT done (needs a Streamlit route)" | KEEP | Still open. It would cut browser 429s. |

## What needs the owner's yes
1. Each DELETE-candidate above, item by item (branches, empty files, `.DS_Store`, empty notebooks).
2. Where the non-6868 chat folders in `docs/meeting_room/` should go (one project = one folder).
3. Which Spot dense-view branch survives (#338 and siblings), and whether to close #348 and #241.
