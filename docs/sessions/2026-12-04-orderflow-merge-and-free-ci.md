# Order Flow core — merge and free verification handoff (2026-12-04)

## Merge confirmation
- Project: `6868-group/ai-trading-dashboard` (GitLab only).
- Merge request: !91 — https://gitlab.com/6868-group/ai-trading-dashboard/-/merge_requests/91
- Status: merged.
- Merge commit on `main`: `9a407ddffd6ac547f8cf575104c756a5e156507c`.
- Source head merged: `fef979e5198174ece653447262eb15b515d4a147`.
- GitLab branch lookup confirms `main` points to the merge commit; MR state is `merged`.
- Source branch was retained.
- Scope remained limited to the independent Order Flow core and its tests/documentation. No Workspace rendering or Footprint files were changed; no live trade-signal integration was made.

## CI truth
- Latest MR pipeline at merge: `3151503868`.
- All four jobs were rejected before starting: `failure_reason=ci_quota_exceeded`, `started_at=null`, and no runner assigned.
- This is a shared CI quota failure, not a test result. It must not be described as a code/test failure or as a passing pipeline.
- The project does not require a successful pipeline for merge (`only_allow_merge_if_pipeline_succeeds=false)); the MR was mergeable, had no conflicts, and GitLab confirmed the merge.

## Verification already completed
- A temporary isolated replay of the submitted module and fixtures passed 12/12 synthetic tests.
- This was not a full checkout test, not GitLab CI, and not a live-data or browser test.
- Not verified: live OKX prints/order book, real-time integration, Streamlit UI, strategy-lab performance, or trading edge.

## Free CI options (no paid CI minutes)
1. **GitLab project/group self-managed Runner (recommended):** install the free GitLab Runner on the owner's always-on Mac/PC/VPS and register it to this private project. Existing jobs have no runner tags, so a runner configured to accept untagged jobs can pick them up. Use a dedicated low-privilege machine/account, do not expose secrets to untrusted branches, and keep the runner online only when needed. Shell executor runs commands directly on that machine; a Docker executor offers better isolation if Docker is already available.
2. **Local test command:** run the repository's existing plain-script tests locally with the project's documented Python environment; this costs no CI minutes and is useful for quick checks, but does not create a GitLab green pipeline.
3. **Avoid changing the production CI workflow just to hide quota failures.** Do not mark the blocked jobs as passed or weaken required checks. Once a self-managed runner is registered, retry the same pipeline and inspect actual job results.

## Current state
- `main` contains the merge commit above.
- MR !91 is merged.
- The pipeline remains quota-blocked; no green CI claim is made.
- Follow-up should be free-runner setup and a real repository checkout test, then live data/browser validation only in the owner's environment.
