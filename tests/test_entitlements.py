"""modules/entitlements.py: OFF by default (everything open); when on, tiers from TIER_USERS. Plain script."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for k in ("PAYWALL_ENABLED", "TIER_USERS", "APP_OWNER"):
    os.environ.pop(k, None)
import modules.entitlements as E

assert not E.enabled() and E.tier("anyone") == "pro"
assert all(E.can(f, "anyone") for f in E.FEATURES)              # off: nothing is locked

os.environ["PAYWALL_ENABLED"] = "1"
os.environ["TIER_USERS"] = "ali:trader, mona:pro, bad:gold, :pro"
assert E.tier("ali") == "trader" and E.tier("mona") == "pro"
assert E.tier("bad") == "free" and E.tier("stranger") == "free"  # unknown tier name -> free
assert E.tier("owner") == "pro"                                  # owner always pro
assert E.can("orderflow", "ali") and not E.can("ledger_full", "ali")
assert E.can("chart", "stranger") and not E.can("orderflow", "stranger")
assert E.can("no_such_feature", "stranger")                      # unknown feature stays open
print("ok entitlements")
