"""A `//` comment placed in the middle of a long modules/ws line silently turns the rest of that line into comment text.
It still parses, so test_workspace_js_syntax.py cannot see it. Found 2026-12-09: 22_panels.js lost ~50 indicator switches
(MSB, BPR, own order flow, RSI, MACD ... never restored from the save), the Guide's live voice never started (s.start),
the Guide's action buttons were never drawn, the Elliott full count lost its frame setup. Use /* ... */ mid-line instead.
Heuristic: the text after a mid-line `//` must not look like code (an assignment to this.x, a method call statement,
or `; const / let / if / return / for`). Run: python3 tests/test_ws_comment_swallow.py"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CMT = re.compile(r"\s{2,}//(?P<c>[^\n]*)$")
CODE = re.compile(r"(this\.\w+(?:\.\w+)*\s*=\s*[^=>]|\b\w+\.\w+\([^)]*\);|;\s*(?:const|let|var|return)\b|;\s*(?:if|for) \()")
bad = []
for f in sorted(glob.glob(os.path.join(ROOT, "modules", "ws", "*.js"))):
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        m = CMT.search(line)
        if m and CODE.search(m.group("c")):
            bad.append(f"{os.path.basename(f)}:{i}: ...//{m.group('c')[:140]}")
assert not bad, "code hidden inside a // comment (use /* */ mid-line):\n" + "\n".join(bad)
print("ok no code swallowed by a mid-line // comment in modules/ws")
