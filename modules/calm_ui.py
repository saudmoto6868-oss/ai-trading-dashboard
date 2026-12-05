"""One calm look for every Streamlit page (owner 2026-12-04: "too many green and red boxes, washed-out colour, emoji everywhere").

- st.success / st.error / st.warning / st.info: no filled box. A thin coloured line at the start of the line (left in English, right in Arabic), normal text colour.
- Emoji: one single-colour icon set (Noto Emoji, monochrome) that takes the text colour, so emoji no longer show as mixed colour pictures.
  If the font cannot load, the browser falls back to its normal emoji (nothing breaks).
- Small labels: a little larger and brighter (they were 10px dark grey).
Telegram messages are not touched (they are not Streamlit).
"""
from __future__ import annotations

EMOJI_FONT_URL = "https://fonts.googleapis.com/css2?family=Noto+Emoji:wght@400;600&display=swap"
DEFAULT_FONT = '"Source Sans", sans-serif'

# line colour per alert kind (muted, not neon)
_LINE = {"Success": "#3f8f6b", "Error": "#b5555a", "Warning": "#b8913a", "Info": "#4f7fa8"}


def calm_css(base_font: str | None = None) -> str:
    """CSS for main.py. base_font = the theme's own font stack (None = Streamlit's default)."""
    base = (base_font or DEFAULT_FONT).strip().rstrip(";")
    stack = f'{base}, "Noto Emoji"'   # per character: letters from the theme font, emoji from Noto Emoji (monochrome)
    alerts = "\n".join(
        f'[data-testid="stAlertContent{k}"]{{color:#d5dae0!important}} '
        f'[data-testid="stAlert"]:has([data-testid="stAlertContent{k}"]){{border-inline-start-color:{c}!important}}'
        for k, c in _LINE.items())
    return f"""<style>@import url('{EMOJI_FONT_URL}');
.stApp p,.stApp label,.stApp li,.stApp h1,.stApp h2,.stApp h3,.stApp h4,.stApp td,.stApp th,.stApp summary,.stApp button,.stApp span:not([data-testid="stIconMaterial"]){{font-family:{stack}}}
[data-testid="stAlert"]{{background:transparent!important;border:0!important;border-inline-start:2px solid #4b535d!important;border-radius:0!important;padding:2px 0!important;padding-inline-start:10px!important;margin:2px 0!important}}
[data-testid="stAlert"]>div{{background:transparent!important;padding:0!important;min-height:0!important}}
[data-testid="stAlert"] p{{font-size:13px!important;margin:0!important}}
[data-testid="stAlert"] [data-testid="stAlertDynamicIcon"],[data-testid="stAlert"] svg{{opacity:.55;transform:scale(.8)}}
{alerts}
[data-testid="stWidgetLabel"] p,[data-testid="stWidgetLabel"] label{{font-size:11px!important;color:#a7b0ba!important}}
[data-testid="stCaptionContainer"],[data-testid="stCaptionContainer"] p{{color:#9aa3ad!important}}
</style>"""
