# Hosted CI options — 2026-12-04

## Goal
Find more than one free online CI option for the private GitLab repository, so tests can run on provider-hosted compute without keeping a personal device online. Preserve GitLab as the source of truth and retain a comparable record of providers, configuration, usage, and outcomes.

## Repository state
- Project: `6868-group/ai-trading-dashboard` (GitLab project 88622818).
- Base branch: `main`.
- Base SHA: `2e2ba57f9b4f7ab13394c16c9445305ff51b4c97`.
- Work branch: `feature/hosted-ci-provider-hub-2026-12-04`.

## Research outcome
- CircleCI Free: 30,000 credits/month; up to 6,000 small Docker minutes or about 3,000 Linux Medium minutes. Native GitLab SaaS connection.
- Semaphore Cloud: $15 free credits/month; vendor estimates about 2,000 Ubuntu x64 2-vCPU minutes. Native GitLab connection.
- Google Cloud Build: 2,500 free build-minutes/month per billing account on eligible E2 machine; GitLab repository connection is supported through 2nd-gen repositories or Developer Connect. Requires billing account, APIs, regional GitLab host connection, and tokens securely stored in Secret Manager.
- Buildkite Free: up to 2,000 Linux vCPU-minutes/month; GitLab integration supported. Private GitLab checkout requires SSH key stored as a Buildkite secret.
- GitLab hosted runners: retain existing config; namespace currently quota-blocked.
- Harness: research only until account-specific cloud compute entitlement is confirmed.
- Azure Pipelines: not selected because this project would need a separately validated GitLab webhook/checkout bridge.

## Files added on the work branch
- `scripts/ci/run_hosted_gates.sh`
- `.circleci/config.yml`
- `.semaphore/semaphore.yml`
- `.buildkite/pipeline.yml`
- `cloudbuild.yaml`
- `data/ci_provider_matrix.json`
- `docs/CI_PROVIDER_MATRIX.md`

## Scope and safety
- Existing `.gitlab-ci.yml` was not changed.
- No Workspace, Footprint, trading logic, Telegram automation, or deployment config was changed.
- No secrets or tokens were added.
- Provider templates run deterministic hard-gate tests only; no production side effects.
- External OAuth connections and cloud triggers cannot be created from this repository session; owner authorization is still required.
- Do not enable all providers simultaneously; compare one at a time to avoid duplicate compute consumption.
- Do not merge or enable a provider workflow until its YAML/config is validated and the owner has reviewed the MR.

## Verification status
- Research checked against official vendor documentation linked in `docs/CI_PROVIDER_MATRIX.md`.
- Config files were authored but not yet executed on any provider.
- No real hosted CI run has passed.
- No provider account was connected.


## Merge completed
- MR !92 merged to main at 2026-12-04 02:09:33 UTC.
- Merge commit: `ba62ac68a9680d0cd99d55f3b3a3a0de4c5e77e9`.
- Provider templates and central matrix are now on main.
- GitLab MR pipeline was blocked before runner start by `ci_quota_exceeded`; no test result was produced.
- External providers remain inactive pending owner OAuth/account authorization.
