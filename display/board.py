"""Evidence board: turns Evidence objects into labelled rows a person can read.

Labels follow docs/PLAN.md row 5 (REAL / DELAYED / CACHED / MOCK) and fail closed
to UNKNOWN. A label says how much to trust a number; it never implies a trade.
"""
from dataclasses import asdict

from core.evidence import Evidence

LABELS = ("REAL", "DELAYED", "CACHED", "MOCK", "UNKNOWN")


def label(ev: Evidence, replay: bool = False) -> str:
    """replay=True means the value was rebuilt for a past as_of: never REAL."""
    if ev.delay_class == "mock":
        return "MOCK"
    if ev.assumptions:
        return "UNKNOWN"
    if ev.quality != "ok":
        return "UNKNOWN"
    if ev.delay_class == "delayed":
        return "DELAYED"
    if ev.delay_class == "cached":
        return "CACHED"
    if ev.delay_class == "live" and not replay:
        return "REAL"
    return "UNKNOWN"


def row(ev: Evidence, replay: bool = False) -> dict:
    if not isinstance(ev, Evidence):
        raise TypeError("row() needs an Evidence")
    out = asdict(ev)
    out["assumptions"] = list(ev.assumptions)
    out["label"] = label(ev, replay)
    out["replay"] = replay
    return out


def rows(evidences, replay: bool = False) -> list:
    """Rows sorted by engine name, then as_of, so the board order is stable."""
    return sorted((row(e, replay) for e in evidences), key=lambda r: (r["engine"], r["as_of"]))


def render_text(board_rows) -> str:
    lines = []
    for r in board_rows:
        if "error" in r:
            lines.append(f"[{r['label']:<8}] {r.get('engine', '?')} ERROR {r['error']}")
            continue
        note = "; ".join(r["assumptions"]) or "-"
        lines.append(
            f"[{r['label']:<8}] {r['engine']} v{r['engine_version']} = {r['value']} "
            f"as_of={r['as_of']} delay={r['delay_class']} quality={r['quality']} "
            f"source={r['source']} assumptions: {note}"
        )
    return "\n".join(lines)


def run(inputs, as_of, replay=True):
    """Run each engine in inputs (name -> its input dict) through the lazy registry.

    replay=True by default: a value built for a past as_of is never REAL.
    Pass replay=False only for a live snapshot taken at as_of (now).
    A failing engine becomes an UNKNOWN row with its error, never a crash.
    """
    from core import registry

    out = []
    for name in sorted(inputs):
        try:
            fn = registry.load(name)
            ev = fn(inputs[name], as_of)
            out.append(row(ev, replay))
        except Exception as exc:  # one engine failing must not hide the others
            out.append({"engine": name, "label": "UNKNOWN", "error": f"{type(exc).__name__}: {exc}",
                        "as_of": as_of, "replay": replay})
    return out
