"""No-lookahead guard: engines only see rows at or before as_of."""


def no_lookahead(rows, as_of):
    if as_of is None:
        raise ValueError("as_of is required")
    return [r for r in rows if r["ts"] <= as_of]
