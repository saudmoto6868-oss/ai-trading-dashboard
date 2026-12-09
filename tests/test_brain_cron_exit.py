"""brain_cron must exit 1 when Telegram rejects sends because TELEGRAM_CHAT_ID is a bot id (a config error that never
fixes itself); before 2026-12-09 every run was green while nothing was delivered. Network errors stay exit 0. No network.
Run: PYTHONPATH=. python3 tests/test_brain_cron_exit.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules import brain_cron as B  # noqa: E402

cfg = "ERR HTTP 403: Forbidden: the bot can't send messages to the bot -> TELEGRAM_CHAT_ID is a bot id; set it to YOUR chat id"
assert B.exit_code(["alert text", cfg]) == 1, "config error must turn the run red"
assert B.exit_code(["alert text", "ERR network: ConnectTimeout"]) == 0, "a network hiccup retries next run"
assert B.exit_code(["alert text"]) == 0 and B.exit_code([]) == 0
assert B.exit_code(["TELEGRAM_CHAT_ID is a bot id (quoted inside a news title)"]) == 0, "only ERR lines count"
print("ok brain_cron exit code")
print("ALL OK")
