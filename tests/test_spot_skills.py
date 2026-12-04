"""Spot timeframe skill contract. Pure table; no network. Plain script."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules import spot_skills as S

assert S.SKILLS["scalp"]["tfs"] == "5m→1H"
assert "5 دقائق" in S.SKILLS["scalp"]["note"]
assert not S.available("scalp")
assert S.horizons_for(("scalp",)) == ()
assert S.horizons_for(("day", "monthly")) == ("day", "month")
assert S.SKILLS["day"]["tfs"] == "4H→1D"
assert S.SKILLS["swing"]["tfs"] == "1D→1W"
assert S.SKILLS["monthly"]["tfs"] == "1W→1M"
assert S.SKILLS["yearly"]["tfs"] == "1M→12M"
print("test_spot_skills OK")
