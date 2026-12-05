# Institutional Intelligence — Agent Instructions

Before any task, read these files in order:
1. `RULES.md` — mandatory project constraints.
2. `docs/INSTITUTIONAL_INTELLIGENCE_MASTER_CONTEXT.md` — canonical project history/context, architecture, schools, tools, providers, research backlog, roadmap, and collaboration protocol.

Then inspect the actual branch and source files. The master context distinguishes implemented code from dashboard assets, plans, and unverified research leads; do not treat planned items as implemented.

Rules:
- Keep this project standalone. Reuse external project code through adapters; never copy modules.
- Standard library only unless the owner approves a dependency and its license.
- Lazy loading, explicit `as_of`, no lookahead, and Evidence for every analytical result.
- No order execution, trading actions, hard-coded credentials, or secrets in commits.
- Run `python3 -m unittest discover -s tests` and report exact output.
- Do not claim CI passed unless GitLab shows a successful pipeline.
- Do not merge, deploy, invite collaborators, enable paid services, or change permissions without owner approval.
- Make small, reviewable commits and report changed files, tests, risks, and next steps.
