# 6868 Hosted CI Provider Matrix

**Last checked:** 2026-12-04 (UTC)  
**Repository of record:** `6868-group/ai-trading-dashboard` on GitLab  
**Purpose:** Run the repository's deterministic hard-gate tests on vendor-hosted machines without keeping the owner's Mac/PC/VPS online.

## Executive decision

Keep GitLab as the only source-of-truth repository. Prepare several independent hosted CI providers so that the owner can connect them one at a time and compare real build results, latency, reliability, and monthly consumption. Do not activate all providers at once: that would multiply build usage on every push.

Recommended activation order:

1. **CircleCI** — easiest first comparison; native GitLab SaaS connection and a useful free monthly allowance.
2. **Semaphore Cloud** — native GitLab authorization and a separate free monthly credit pool.
3. **Google Cloud Build** — strong reserve with 2,500 monthly free build-minutes, but requires a Google Cloud billing account and a more involved GitLab host connection.
4. **Buildkite Hosted Agents** — native GitLab source integration and a free hosted-agent allowance; private repository checkout requires a separately configured SSH secret.
5. **GitLab Hosted Runners** — retain as the native fallback, but the namespace's quota exhaustion has already blocked jobs before they start.

Harness remains a research candidate until its account-specific hosted compute eligibility is confirmed. Azure Pipelines is not in the ready shortlist because a GitLab checkout bridge would need separate validation and maintenance.

## Comparison

| Provider | Free monthly compute | GitLab private repo | Hosted machine | Main condition | Current readiness |
|---|---:|---|---|---|---|
| CircleCI Free | 30,000 credits: up to 6,000 small Docker minutes; this template uses Medium, about 3,000 minutes | Yes | Yes | Owner authorizes GitLab SaaS connection | Config committed; account link pending |
| Semaphore Cloud | $15 credits; vendor estimates about 2,000 Ubuntu x64 2-vCPU minutes | Yes | Yes | Owner grants GitLab access | Config committed; account link pending |
| Google Cloud Build | 2,500 build-minutes per billing account on eligible default E2 machine | Yes, via Cloud Build repositories 2nd gen / Developer Connect | Yes | Billing account, APIs, regional GitLab connection, Secret Manager tokens | Config committed; account link pending |
| Buildkite Free | Up to 2,000 Linux vCPU-minutes | Yes | Yes | GitLab connection plus private checkout SSH secret | Config committed; account link pending |
| GitLab.com hosted runners | 400 compute minutes on Free namespace | Yes | Yes | Existing project namespace quota | Already configured; currently quota-blocked |
| Harness CI | Free plan exists; hosted compute entitlement must be verified | Connector exists | Account/plan dependent | Confirm business email and actual cloud-runner grant | Research only |
| Azure Pipelines | 1,800 hosted minutes, one parallel job for eligible private projects | No native GitLab connection assumed here | Yes | Custom GitLab webhook/checkout bridge | Not selected |

**Important:** minutes are not directly comparable. CircleCI uses credits and resource classes; Buildkite bills Linux vCPU-minutes; Semaphore's free balance is a dollar credit; Google Cloud Build counts build-minutes on eligible machine types. Do not add the allowances together as if they were interchangeable.

## What is already prepared in this repository

| File | Provider | Purpose |
|---|---|---|
| `scripts/ci/run_hosted_gates.sh` | Shared | One canonical list of blocking hard-gate tests |
| `.circleci/config.yml` | CircleCI | Cloud Linux Medium job |
| `.semaphore/semaphore.yml` | Semaphore | Cloud Ubuntu 24.04 F1 job |
| `.buildkite/pipeline.yml` | Buildkite | Hosted Linux job |
| `cloudbuild.yaml` | Google Cloud Build | E2 Standard 2 build |
| `data/ci_provider_matrix.json` | All | Machine-readable comparison and status ledger |

These files are dormant until the owner connects each provider and creates/enables its pipeline or trigger. No third-party account was authorized from this session.

## Test scope

The shared script runs the existing blocking gates only:

- V7 structure and browser/Python parity checks.
- Desk risk and horizon sizing tests.
- Desk JS and workspace parts synchronization checks.
- Streamlit iframe migration guard.

The GitLab full-suite job `mr_tests` remains separate and `allow_failure: true` in the existing GitLab configuration. This new hosted script does not silently promote the legacy full suite to a blocking gate. The existing `.gitlab-ci.yml` was not changed.

No test is skipped or marked passed artificially. A provider result is considered verified only after a real cloud run completes and its logs are inspected.

## Security and cost controls

- Never put GitLab tokens, SSH private keys, Google credentials, or provider secrets in the repository.
- Use each provider's encrypted secret store.
- Give providers only the repository permissions needed to clone and report status.
- Do not enable deployments, Telegram alerts, scheduled jobs, or production side effects in these external CI templates.
- Start with one provider at a time. Run one manual build, inspect the result and usage, then decide whether to enable push/MR triggers.
- Set billing alerts and hard quotas in Google Cloud before enabling Cloud Build. The free allowance does not prevent charges after the allowance is exhausted.
- Do not weaken GitLab's current gates or pretend a quota-blocked pipeline passed.

## Owner activation checklist

1. Connect GitLab SaaS to CircleCI and import `6868-group/ai-trading-dashboard`.
2. Confirm CircleCI detects `.circleci/config.yml`; run one manual pipeline.
3. Record run ID, status, duration, consumed credits, and log URL in the provider comparison ledger.
4. Repeat for Semaphore only after CircleCI is understood.
5. Add Google Cloud Build only after a billing budget and alert are configured, then create a GitLab 2nd-gen repository connection and trigger.
6. Add Buildkite after configuring hosted agents and a private checkout SSH secret.
7. Keep only the provider(s) that demonstrate reliable results and adequate remaining monthly quota.

## Current CI incident context

The previous GitLab MR pipeline was rejected before any job started with `ci_quota_exceeded`. That is an infrastructure quota event, not a test failure and not a passing test result. The hosted alternatives above are intended to provide independent compute, not to conceal or downgrade that failure.

## Official references

- CircleCI pricing: https://circleci.com/pricing/
- CircleCI GitLab integration: https://circleci.com/docs/guides/permissions-authentication/users-organizations-and-integrations-guide/
- Semaphore pricing: https://semaphore.io/pricing
- Semaphore GitLab connection: https://docs.semaphore.io/using-semaphore/connect-gitlab
- Semaphore pipeline YAML: https://docs.semaphore.io/reference/pipeline-yaml
- Google Cloud Build pricing: https://cloud.google.com/build/pricing
- Google Cloud Build repository providers: https://docs.cloud.google.com/build/docs/repositories
- Google Cloud Build GitLab host connection: https://docs.cloud.google.com/build/docs/automating-builds/gitlab/connect-host-gitlab
- Buildkite pricing: https://www.buildkite.com/pricing/
- Buildkite GitLab integration: https://buildkite.com/docs/pipelines/source-control/gitlab
- GitLab hosted runners: https://docs.gitlab.com/ci/runners/hosted_runners/
- GitLab compute minutes: https://docs.gitlab.com/ci/pipelines/compute_minutes/
- Harness pricing: https://www.harness.io/pricing/
- Azure hosted agents: https://learn.microsoft.com/en-us/vsts/pipelines/agents/hosted?view=vsts


## Merge status — 2026-12-04

MR !92 was merged into `main` at 02:09:33 UTC. Merge commit: `ba62ac68a9680d0cd99d55f3b3a3a0de4c5e77e9`.

The MR pipeline could not start its four jobs because the GitLab namespace compute quota was exhausted (`ci_quota_exceeded`; no runner started). This is not a passing test run. The provider configs are now on `main`, but remain dormant until the owner authorizes a provider account connection and creates/enables its trigger.

**Immediate next step:** connect CircleCI to the private GitLab project and run the first hosted job. The same shared hard-gate script is ready for the other providers.
