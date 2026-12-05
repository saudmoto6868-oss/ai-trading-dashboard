"""Plain script: the calm Streamlit look (modules/calm_ui.py) - no filled alert boxes, one monochrome emoji font, theme font kept."""
from pathlib import Path
from modules.calm_ui import calm_css

css = calm_css()
assert "background:transparent!important" in css and '[data-testid="stAlert"]' in css, "alerts must lose their filled box"
for kind in ("Success", "Error", "Warning", "Info"):
    assert f"stAlertContent{kind}" in css, kind
assert '"Noto Emoji"' in css and "Noto+Emoji" in css, "one monochrome emoji font"
assert 'span:not([data-testid="stIconMaterial"])' in css, "Streamlit's own icon font must not be overridden"
assert css.count("<style>") == 1 and css.strip().endswith("</style>")
mono = calm_css("ui-monospace,Menlo,monospace")
assert 'font-family:ui-monospace,Menlo,monospace, "Noto Emoji"' in mono, "a theme's font stays first"
main = (Path(__file__).resolve().parent.parent / "main.py").read_text(encoding="utf-8")
assert "_calm_css(_THEME_FONT)" in main, "main.py must apply the calm look on every page"
print("ok calm ui")
