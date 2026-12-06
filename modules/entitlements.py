"""Paid-tier seam (business plan 2026-12, phase 1). OFF by default: with PAYWALL_ENABLED unset every feature is open,
so the live app does not change. Nothing here charges money or talks to a payment provider.

When the owner turns it on later (PAYWALL_ENABLED=1):
  - the user's tier comes from TIER_USERS = "name:tier,name2:tier" (Streamlit Secrets / env), names as in modules/auth.py;
  - anyone not listed is "free"; the owner (APP_OWNER, default "owner") is always "pro".
Feature -> lowest tier that opens it is FEATURES below (proposal; the owner decides the final list and prices).
"""
import os

TIERS = ("free", "trader", "pro")
FEATURES = {
    "chart": "free", "academy": "free", "ledger_summary": "free",
    "tradfi_data": "trader", "orderflow": "trader", "all_schools": "trader", "alerts": "trader",
    "prop_firms": "trader", "spot_desk": "trader",
    "ledger_full": "pro", "lab_results": "pro", "exports": "pro", "voice": "pro",
}


def _cfg(name: str, default: str = "") -> str:
    v = os.environ.get(name, "")
    if not v:
        try:
            import streamlit as st
            v = str(st.secrets.get(name, "") or "")
        except Exception:
            v = ""
    return v or default


def enabled() -> bool:
    return _cfg("PAYWALL_ENABLED") == "1"


def _table() -> dict:
    out = {}
    for part in _cfg("TIER_USERS").split(","):
        name, _, tier = part.strip().partition(":")
        if name and tier.strip() in TIERS:
            out[name.strip()] = tier.strip()
    return out


def tier(user=None) -> str:
    """The user's tier. Paywall off -> "pro" (everything open)."""
    if not enabled():
        return "pro"
    if user is None:
        try:
            import streamlit as st
            user = st.session_state.get("auth_user")
        except Exception:
            user = None
    if user and user == _cfg("APP_OWNER", "owner"):
        return "pro"
    return _table().get(user or "", "free")


def can(feature: str, user=None) -> bool:
    """True if this user's tier opens the feature. Unknown features stay open (never lock something by a typo)."""
    need = FEATURES.get(feature)
    if need is None:
        return True
    return TIERS.index(tier(user)) >= TIERS.index(need)
