"""Guard: in modules/ws/*.js a `//` comment must not swallow code that was meant to run on the same line.
2026-12-09: six lines had code after a `//` comment (lost line breaks), e.g. the chart's order-flow column / DOM / CVD settings were never
restored from the save and Gemini Live audio never started (s.start was inside the comment). Run: PYTHONPATH=. python3 tests/test_ws_no_code_after_comment.py"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = re.compile(r"\bthis\.\w+(\.\w+)* = |\bconst \w+ = |\bWs\.\w+ = |;\s*\w+\.start\(|\bif \(this\.")
bad = []
for f in sorted(glob.glob(os.path.join(ROOT, "modules", "ws", "*.js"))):
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        for m in re.finditer(r"(?<![:\"'\\/])//(?!/)", line):
            if CODE.search(line[m.end():]):
                bad.append(f"{os.path.basename(f)}:{i}: {line[m.end():m.end() + 90].strip()}")
            break
if bad:
    print("FAIL: code after a // comment (it never runs):\n  " + "\n  ".join(bad))
    sys.exit(1)
print("OK no code hidden after // comments in modules/ws")
