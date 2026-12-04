"""Platform bots: awareness only (owner 2026-12-04). We KNOW what bots exist, how each works, when it fits, and where
it fails. We do NOT connect to any platform, do NOT place or simulate orders on a platform, and hold NO keys.
Alerts here are reminders that the owner set for a bot on a symbol at a time. Nothing executes.
Every entry carries a source and a 'verified' flag: only what a source page confirmed is marked verified."""
from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALERTS = ROOT / "data" / "spot" / "bot_alerts.json"
RESEARCH_MD = ROOT / "data" / "spot" / "bots_research.md"

CATALOG = [
    {"platform": "Binance", "bot": "Spot Grid", "family": "grid",
     "how": "Buy/sell orders at fixed levels inside a range you pick; buys low levels, sells high levels.",
     "fits": "sideways market inside a clear range", "fails": "a break below the range (you hold a falling bag) or above it (you sold early)",
     "fees": "every grid round trip pays fees; the step must exceed the round-trip cost",
     "source": "https://www.binance.com/en/academy/articles/your-guide-to-binance-trading-bots", "verified": True},
    {"platform": "Binance", "bot": "Spot DCA", "family": "dca",
     "how": "Buys in steps with safety orders on dips, with one exit (take profit).",
     "fits": "a dip inside an uptrend", "fails": "a long decline: it keeps buying lower",
     "fees": "more orders = more fees", "source": "https://www.binance.com/en/trading-bots/spot/dca-bot/BTCUSDT", "verified": True},
    {"platform": "Binance", "bot": "Auto-Invest (recurring buy)", "family": "dca",
     "how": "A fixed amount at a fixed frequency: hourly, daily, weekly, bi-weekly or monthly.",
     "fits": "long-term accumulation", "fails": "no exit rule; a long bear market means long losses",
     "fees": "few orders, small fee drag", "source": "https://www.binance.com/en/academy/articles/your-guide-to-binance-trading-bots", "verified": True},
    {"platform": "Binance", "bot": "Rebalancing", "family": "rebalance",
     "how": "Keeps a target allocation; sells the part that grew and buys the part that shrank.",
     "fits": "a basket of assets that move around each other", "fails": "one asset trends hard and you keep selling the winner",
     "fees": "time- or band-based triggers; frequent rebalancing costs more", "source": "https://www.binance.com/en/academy/articles/your-guide-to-binance-trading-bots", "verified": True},
    {"platform": "Binance", "bot": "Spot TWAP", "family": "execution",
     "how": "Splits a large order into smaller ones over time to reduce price impact.",
     "fits": "a large order you must fill", "fails": "not a strategy: it only executes a decision",
     "fees": "normal trading fees", "source": "https://www.binance.com/en/blog/futures/binance-trading-bots-characteristics-and-use-cases-4987930405804222569", "verified": False},
    {"platform": "OKX", "bot": "Spot Grid", "family": "grid",
     "how": "Price levels between a lower and upper limit; sells on the way up, buys on the way down.",
     "fits": "sideways market", "fails": "a break below the lower limit (the bot stops adding orders, you keep the position)",
     "fees": "bots are free, trades pay the same fees as manual trades", "source": "https://www.okx.com/en-us/help/what-are-okxs-crypto-trading-bots-and-how-do-i-utilize-it", "verified": True},
    {"platform": "OKX", "bot": "Spot DCA", "family": "dca",
     "how": "Buys at intervals with safety orders; entries can be triggered by indicators; take profit or stop loss ends the cycle.",
     "fits": "dip buying in a range or mild trend", "fails": "a long decline exhausts the capital; large averaged position",
     "fees": "same as manual trades; frequent orders add up in low liquidity", "source": "https://www.okx.com/en-us/help/whats-the-spot-dca-bot-and-how-to-use-it", "verified": True},
    {"platform": "OKX", "bot": "Signal bot", "family": "signal",
     "how": "UNVERIFIED: mechanics not confirmed from the sources reviewed.",
     "fits": "unknown", "fails": "unknown", "fees": "unknown",
     "source": "https://www.okx.com/en-us/help/what-are-okxs-crypto-trading-bots-and-how-do-i-utilize-it", "verified": False},
]

GENERAL_RULES = [
    "A bot is only a way to place orders. It does not make a strategy profitable.",
    "Fees and slippage apply on every fill; a grid whose step is smaller than round-trip cost loses money by design.",
    "A bot with no exit rule (DCA, recurring buy) bets that the asset recovers. Size it so a long decline is survivable.",
    "Platform bot results shown on marketing pages are not evidence for your symbol or period.",
    "Use the regime: grid fits ranges; trend and DCA fit trends and dips; none fits a crash.",
]


def by_platform(platform: str | None = None) -> list[dict]:
    return [b for b in CATALOG if platform is None or b["platform"].lower() == platform.lower()]


def add_alert(platform: str, bot: str, symbol: str, at_utc: str, note: str = "", path: Path = ALERTS) -> dict:
    """Reminder only. at_utc is an ISO time (UTC). Nothing is placed or executed."""
    when = datetime.fromisoformat(at_utc)
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    row = {"platform": platform, "bot": bot, "symbol": symbol.upper(), "at_utc": when.astimezone(timezone.utc).isoformat(),
           "note": note, "fired": False}
    rows = load_alerts(path) + [row]
    _save(rows, path)
    return row


def due(rows: list[dict], now: datetime | None = None) -> list[dict]:
    now = now or datetime.now(timezone.utc)
    out = []
    for r in rows:
        if r.get("fired"):
            continue
        if datetime.fromisoformat(r["at_utc"]) <= now:
            out.append(r)
    return out


def mark_fired(rows: list[dict], at: dict) -> list[dict]:
    return [dict(r, fired=True) if r is at or r == at else r for r in rows]


def load_alerts(path: Path = ALERTS) -> list[dict]:
    try:
        return json.loads(Path(path).read_text(encoding="utf8"))
    except Exception:
        return []


def _save(rows: list[dict], path: Path) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf8")
    os.replace(tmp, p)


def research_markdown() -> str:
    lines = ["# بوتات المنصات: معلومات للعرض فقط (لا ربط، لا تنفيذ)", ""]
    for b in CATALOG:
        flag = "مؤكد من المصدر" if b["verified"] else "غير مؤكد"
        lines += [f"## {b['platform']} - {b['bot']} ({flag})",
                  f"- الآلية: {b['how']}", f"- يناسب: {b['fits']}", f"- يفشل لما: {b['fails']}",
                  f"- الرسوم: {b['fees']}", f"- المصدر: {b['source']}", ""]
    lines += ["## قواعد عامة"] + [f"- {r}" for r in GENERAL_RULES]
    return "\n".join(lines) + "\n"


def save_research(enabled: bool = True, path: Path = RESEARCH_MD) -> str | None:
    """Option: keep the research as a separate file (owner: 'يتحفظ عادي، ومعاه اوبشن'). Returns the path or None."""
    if not enabled:
        return None
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(research_markdown(), encoding="utf8")
    return str(p)
