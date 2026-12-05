"""Static HTML view of board rows. Every value is escaped; no scripts, no network."""
from html import escape

from display.board import LABELS

COLORS = {"REAL": "#1b7f3b", "DELAYED": "#8a6d00", "CACHED": "#245d8a",
          "MOCK": "#6b3fa0", "UNKNOWN": "#8a1c1c"}


def render_html(board_rows) -> str:
    body = []
    for r in board_rows:
        lab = r.get("label", "UNKNOWN")
        color = COLORS.get(lab, COLORS["UNKNOWN"])
        note = escape("; ".join(r.get("assumptions", []))) or "-"
        err = escape(r.get("error", ""))
        body.append(
            "<tr>"
            f"<td><span style='color:{color};font-weight:600'>{escape(lab)}</span></td>"
            f"<td>{escape(str(r.get('engine', '')))}</td>"
            f"<td>{escape(str(r.get('value', err)))}</td>"
            f"<td>{escape(str(r.get('as_of', '')))}</td>"
            f"<td>{escape(str(r.get('delay_class', '')))}</td>"
            f"<td>{escape(str(r.get('quality', '')))}</td>"
            f"<td>{escape(str(r.get('source', '')))}</td>"
            f"<td>{note}</td>"
            "</tr>"
        )
    legend = " · ".join(f"{k}" for k in LABELS)
    return (
        "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
        "<title>Institutional Intelligence board</title>"
        "<style>body{font-family:system-ui,sans-serif;margin:24px}"
        "table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #ddd;"
        "padding:6px;text-align:left;font-size:14px}</style></head><body>"
        "<h1>Evidence board</h1>"
        f"<p>Labels: {escape(legend)}. Labels describe trust in a number, never a trade signal.</p>"
        "<table><tr><th>Label</th><th>Engine</th><th>Value</th><th>as_of (ms)</th>"
        "<th>Delay</th><th>Quality</th><th>Source</th><th>Assumptions</th></tr>"
        + "".join(body) + "</table></body></html>"
    )
