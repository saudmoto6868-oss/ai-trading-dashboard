"""Evidence board: turns Evidence objects into labelled rows a person can read.

Labels say how much to trust a number. They never imply a trade signal.
"""
from core.evidence import Evidence

LABELS = ("REAL", "DELAYED", "ESTIMATE", "MOCK", "UNKNOWN")


def label(ev: Evidence) -> str:
    if ev.delay_class == "mock":
        return "MOCK"
    if ev.delay_class == "delayed":
        return "DELAYED"
    if ev.assumptions:
        return "ESTIMATE"
    if ev.delay_class == "live" and ev.quality == "ok":
        return "REAL"
    return "UNKNOWN"


def row(ev: Evidence) -> dict:
    return {
        "engine": ev.engine,
        "engine_version": ev.engine_version,
        "value": ev.value,
        "label": label(ev),
        "as_of": ev.as_of,
        "source": ev.source,
        "quality": ev.quality,
        "license": ev.license,
        "assumptions": list(ev.assumptions),
    }


def rows(evidences) -> list:
    """Rows sorted by engine name, then as_of, so the board order is stable."""
    return sorted((row(e) for e in evidences), key=lambda r: (r["engine"], r["as_of"]))


def render_text(board_rows) -> str:
    lines = []
    for r in board_rows:
        note = "; ".join(r["assumptions"]) or "-"
        lines.append(
            f"[{r['label']:<8}] {r['engine']} v{r['engine_version']} = {r['value']} "
            f"as_of={r['as_of']} quality={r['quality']} source={r['source']} "
            f"assumptions: {note}"
        )
    return "\n".join(lines)
