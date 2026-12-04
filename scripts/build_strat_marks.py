#!/usr/bin/env python3
"""Write data/strat_marks/<symbol>_<tf>.json for the Workspace: every detector's setups (strategy_marks.export).

Needs network (same candles as the strategy lab). Run:  python3 scripts/build_strat_marks.py [SYMBOL ...]
Default: all lab symbols on 5m, 15m, 1h, 4h, 1d. A failing symbol/tf is skipped and reported, never written half-done.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from modules import strategy_lab as sl  # noqa: E402
from modules import strategy_marks as sm  # noqa: E402

TFS = ("5m", "15m", "1h", "4h", "1d")   # 5m = the Workspace default chart timeframe


def main(argv):
    syms = argv or list(sl.SYMBOLS)
    sm.MARKS_DIR.mkdir(parents=True, exist_ok=True)
    for sym in syms:
        for tf in TFS:
            try:
                df = sl._fetch(sym, tf, sl.BARS[tf])
                payload = sm.export(df, tf, sym)
            except Exception as exc:   # keep going; report
                print(f"skip {sym} {tf}: {type(exc).__name__}: {exc}")
                continue
            name = re.sub(r"[^A-Za-z0-9]+", "_", sym).strip("_") + f"_{tf}.json"
            tmp = sm.MARKS_DIR / (name + ".tmp")
            import json
            tmp.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
            tmp.replace(sm.MARKS_DIR / name)
            print(f"wrote {name}: {len(payload['marks'])} marks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
