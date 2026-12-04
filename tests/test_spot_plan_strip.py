"""Spot chart plan strip: compact output contract, synthetic fixture only."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules import spot_plan_strip_view as V


plan = {
    "ok": True,
    "price": 101.25,
    "score": 35,
    "action": "accumulate",
    "buys": [99.0, 95.5, 91.0],
    "sells": [112.0, 120.0],
    "invalidation": 87.0,
    "rows": [
        {"tf": "1d", "available": True},
        {"tf": "1w", "available": True},
        {"tf": "1mo", "available": False},
    ],
}
html = V.render(plan, "BTC")

assert "BTC" in html and "خطة السبوت" in html
assert "آخر إغلاق تاريخي" in html and "101.25" in html
assert "توافق المدارس" in html and "+35/100" in html
assert "شراء 1" in html and "99.00" in html and "شراء 3" in html
assert "112.00" in html and "87.00" in html
assert "اليومي متاح" in html and "الأسبوعي متاح" in html and "الشهري ناقص" in html
assert "ليس دليل أداء" in html and "لا ينفذ أوامر" in html
assert "repeat(6" in html and "@media(max-width:520px)" in html
assert V.render({"ok": False}, "BTC") == ""
assert "&lt;BTC&gt;" in V.render(plan, "<BTC>")
assert "window.fetch" not in html and "https://" not in html
print("test_spot_plan_strip OK (synthetic fixture; mock-tested only)")
