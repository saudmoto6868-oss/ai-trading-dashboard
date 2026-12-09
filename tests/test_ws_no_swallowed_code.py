"""A `//` comment in the middle of a one-line statement swallows every statement after it on that line
(b3f6431a hid the chart restore: order-flow column, DOM, indicators; 81ee83c2 hid the Guide's buttons and Live audio).
Fails when a line comment in modules/ws/*.js contains code that looks like more statements."""
import glob
import re

CODE = re.compile(r"(;\s*(this\.|const |let |var |if \(|return\b|[a-z]\w*\.\w+\s*=[^=]|[a-z]\w*\.\w+\())|^\s*(this\.|if \()")


def comment_of(line):
    q = None
    for i, ch in enumerate(line):
        if q:
            if ch == "\\":
                continue
            if ch == q and line[i - 1] != "\\":
                q = None
        elif ch in "\"'`":
            q = ch
        elif line.startswith("//", i) and (i == 0 or line[i - 1] not in ":\\"):
            return line[i + 2:]
    return None


def swallowed():
    bad = []
    for f in sorted(glob.glob("modules/ws/*.js")):
        for n, line in enumerate(open(f, encoding="utf8"), 1):
            c = comment_of(line)
            if c and CODE.search(c) and c.rstrip().endswith((";", "}", ");")):
                bad.append(f"{f}:{n}: {c.strip()[:120]}")
    return bad


def test_no_code_after_line_comment():
    bad = swallowed()
    assert not bad, "code hidden after a // comment:\n" + "\n".join(bad)


if __name__ == "__main__":
    test_no_code_after_line_comment()
    print("ok")
