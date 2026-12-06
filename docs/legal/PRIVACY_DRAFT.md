# Privacy notice: DRAFT skeleton, needs a lawyer

What the app stores **today** (from the code, 2026-12-06; check again before launch):
- Login (`modules/auth.py`, OFF until launch): user name + a salted password hash in Secrets; session state in memory.
- Journal, signal ledger and Spot records: local files under `data/` and a snapshot on the GitHub branch `data-store`
  (`modules/gh_store.py`). With paying users this must move to per-user private storage. **Owner decision.**
- AI guide: the question and a short screen context go to the AI provider (Gemini by default). Say so to users.
- Telegram alerts: chat ids in Secrets.
- Browser: layout and settings in localStorage.

To fill in: controller identity, legal basis, retention, user rights (access / delete), processors (host, AI provider,
payment provider), transfers abroad, contact.
