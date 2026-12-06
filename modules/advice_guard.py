"""Personal-advice guard for the AI guide (business plan 2026-12, phase 1). OFF unless GUIDE_ADVICE_GUARD=1.

Narrow on purpose: it only catches questions about the user's OWN money (how much to put in, leverage, all-in,
savings / loans), not "what does the chart say" or "explain this setup". Those still go to the model, whose system
prompt already says "education, not financial advice".
"""
import re

_PATTERNS = [
    r"\bhow much (should|do|can) i (buy|invest|put|risk|allocate|bet)\b",
    r"\bshould i (put|invest|go all[- ]?in|use leverage|borrow|sell my|buy with my)\b",
    r"\b(all[- ]?in|my (savings|salary|loan|retirement|life savings))\b",
    r"\bwhat leverage should i\b",
    r"(أحط|احط|اشتري|أشتري|استثمر|أستثمر) (ب)?كام",
    r"(فلوسي|تحويشة|تحويشتي|مرتبي|قرض|سلفة)",
    r"(أدخل|ادخل) بكل",
    r"رافعة (كام|قد ايه|قد إيه)",
]
_RX = re.compile("|".join(_PATTERNS), re.I)

REFUSAL = {
    "ar": "مقدرش أقولك تعمل إيه بفلوسك أو تحط كام، ده قرارك ومسؤوليتك. أقدر أشرحلك الخطة اللي على الشارت والستوب وقواعد إدارة المخاطرة. ده تعليم مش نصيحة مالية.",
    "en": "I can't tell you what to do with your own money or how much to put in; that is your decision. I can explain the plan on the chart, the stop and the risk rules. This is education, not financial advice.",
}


def is_personal_advice(q: str) -> bool:
    return bool(_RX.search(q or ""))


def refusal(lang) -> str:
    return REFUSAL["en" if lang == "en" else "ar"]
