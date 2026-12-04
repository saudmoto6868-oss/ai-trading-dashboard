"""Spot brain key-view viewport regression. Synthetic fixture only; no market network."""
from __future__ import annotations

import os
import sys
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("SKIP: Playwright is installed in CI via requirements-dev.txt")
    raise SystemExit(0)

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT))

# Reuse the deterministic synthetic brain fixture; importing it performs no network calls.
import test_spot_brain as fixture  # noqa: E402
from modules import spot_brain, spot_brain_view  # noqa: E402

two = spot_brain.run(
    "GOLD", "metals", "الدهب", fixture.get, fixture.hold,
    [{"title": "Missile strike escalates conflict"}], fixture.flow, fixture.ct,
    horizons=("day", "week"),
)
assert set(two["horizons"]) == {"day", "week"}
html = spot_brain_view.render_key(fixture.br)
html_two = spot_brain_view.render_key(two)
assert "شهر-3" not in html_two and "6-12 شهر" not in html_two
assert "السنوي" not in html_two and "الشهري" not in html_two

out_dir = Path(os.environ.get("SPOT_LAYOUT_ARTIFACT_DIR", ROOT / "artifacts" / "spot-layout"))
out_dir.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    for height in (900, 620):
        context = browser.new_context(
            viewport={"width": 1440, "height": height},
            device_scale_factor=2,
        )
        page = context.new_page()
        page.set_content(html, wait_until="load")
        metrics = page.evaluate("""() => ({
            width: document.documentElement.clientWidth,
            height: document.documentElement.clientHeight,
            scrollWidth: document.documentElement.scrollWidth,
            scrollHeight: document.documentElement.scrollHeight,
            cards: [...document.querySelectorAll('.kc')].map((el, i) => ({
                i, clientWidth: el.clientWidth, scrollWidth: el.scrollWidth,
                clientHeight: el.clientHeight, scrollHeight: el.scrollHeight
            }))
        })""")
        assert metrics["width"] == 1440 and metrics["height"] == height, metrics
        assert metrics["scrollWidth"] <= 1441 and metrics["scrollHeight"] <= height + 1, metrics
        clipped = [c for c in metrics["cards"]
                   if c["scrollWidth"] > c["clientWidth"] + 2 or c["scrollHeight"] > c["clientHeight"] + 2]
        assert not clipped, {"viewport": height, "clipped_cards": clipped, "metrics": metrics}
        shot = out_dir / f"spot-key-1440x{height}-dpr2.png"
        page.screenshot(path=str(shot), full_page=False)
        print(f"mock-tested only: 1440x{height} dpr2 OK; screenshot={shot}")
        context.close()
    browser.close()

print("test_spot_brain_view_browser OK")
