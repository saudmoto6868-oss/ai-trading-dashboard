"""modules/advice_guard.py + its hook in guide_ai.answer (OFF unless GUIDE_ADVICE_GUARD=1). No network. Plain script."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules import advice_guard as AG

for q in ("How much should I invest in BTC?", "should I go all in on gold", "I want to use my savings",
          "what leverage should I use", "أحط كام في الدهب؟", "أشتري بكام دولار", "أدخل بكل فلوسي؟", "رافعة كام؟"):
    assert AG.is_personal_advice(q), q
for q in ("what is the setup on BTC 1h?", "all indicators in one chart", "is it all in the price?", "explain the POC", "إيه الخطة على الشارت؟", "فين الستوب؟", "هل في دايفرجنس؟", ""):
    assert not AG.is_personal_advice(q), q
assert "education" in AG.refusal("en") and "تعليم" in AG.refusal("ar") and AG.refusal(None) == AG.refusal("ar")

import modules.guide_ai as G
G.provider = lambda: ""                     # no key: anything reaching the model path returns err "nokey"
os.environ.pop("GUIDE_ADVICE_GUARD", None)
assert G.answer({"id": 1, "q": "how much should I invest?"}, []) == {"id": 1, "err": "nokey"}   # off: unchanged behaviour
os.environ["GUIDE_ADVICE_GUARD"] = "1"
out = G.answer({"id": 2, "q": "how much should I invest?", "ctx": {"lang": "en"}}, [])
assert out["id"] == 2 and out["say"] == AG.refusal("en") and out["go"] in G.TARGETS and out["page"] in G.PAGES
assert G.answer({"id": 3, "q": "explain the POC"}, []) == {"id": 3, "err": "nokey"}           # normal questions pass through
print("ok advice_guard")
