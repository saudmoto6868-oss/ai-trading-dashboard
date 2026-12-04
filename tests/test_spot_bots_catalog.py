"""Platform bots awareness (modules/spot_bots_catalog.py): catalog, reminders, research file. No network, no orders."""
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules import spot_bots_catalog as K


def main():
    n = 0
    # catalog: both platforms present, every entry has a source, unverified entries are labelled
    plats = {b["platform"] for b in K.CATALOG}
    assert plats == {"Binance", "OKX"}, plats
    assert all(b["source"].startswith("https://") for b in K.CATALOG)
    assert any(b["bot"] == "Signal bot" and not b["verified"] for b in K.CATALOG)
    assert len(K.by_platform("binance")) >= 4
    n += 1

    # reminders: add, due at the time, not before, fired once
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "alerts.json"
        row = K.add_alert("Binance", "Spot Grid", "btc", "2026-12-05T10:00:00", "watch range", path=p)
        assert row["symbol"] == "BTC" and row["at_utc"].endswith("+00:00")
        rows = K.load_alerts(p)
        assert K.due(rows, datetime(2026, 12, 5, 9, 59, tzinfo=timezone.utc)) == []
        dues = K.due(rows, datetime(2026, 12, 5, 10, 0, tzinfo=timezone.utc))
        assert len(dues) == 1
        rows = K.mark_fired(rows, dues[0])
        assert K.due(rows, datetime(2026, 12, 6, tzinfo=timezone.utc)) == []
        n += 1

        # research file: saved when enabled, not saved when disabled
        out = K.save_research(True, path=Path(d) / "research.md")
        assert out and "Spot Grid" in Path(out).read_text(encoding="utf8")
        assert K.save_research(False, path=Path(d) / "x.md") is None
        n += 1

    # no execution code in this module (guard against order/signing terms)
    src = Path(K.__file__).read_text(encoding="utf8").lower()
    for bad in ("apikey", "api_key", "secret", "signature", "hmac", "/order", "place_order", "requests."):
        assert bad not in src, bad
    n += 1
    print(f"test_spot_bots_catalog: {n} groups passed")


if __name__ == "__main__":
    main()
