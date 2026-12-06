"""Export analysis to xlsx / csv / json / md."""
from __future__ import annotations

import csv
import json
from pathlib import Path

FORMATS = ("xlsx", "csv", "json", "md")
VIDEO_COLS = ["date", "title", "views", "likes", "comments", "duration", "url", "summary", "knowledge"]


def _rows(entries: list[dict], notes: dict[str, str], knowledge: dict[str, str]) -> list[list]:
    out = []
    for e in sorted(entries, key=lambda e: e.get("upload_date") or ""):
        out.append([
            e.get("upload_date"), e.get("title"), e.get("views"), e.get("likes"), e.get("comments"),
            e.get("duration"), e.get("url"), notes.get(e.get("id"), ""), knowledge.get(e.get("id"), ""),
        ])
    return out


def export_all(out_dir: Path, data: dict, fmts: list[str]) -> list[Path]:
    """data keys: profile, stats, videos, video_notes, knowledge, similar, open_source."""
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    entries = data["videos"]
    notes = data.get("video_notes", {})
    knowledge = data.get("knowledge", {})
    rows = _rows(entries, notes, knowledge)

    for fmt in fmts:
        if fmt == "csv":
            p = out_dir / "videos.csv"
            with open(p, "w", newline="", encoding="utf-8-sig") as f:
                w = csv.writer(f)
                w.writerow(VIDEO_COLS)
                w.writerows(rows)
        elif fmt == "json":
            p = out_dir / "data.json"
            p.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        elif fmt == "md":
            p = out_dir / "report.md"  # written by analyze; here only if missing
        elif fmt == "xlsx":
            p = out_dir / "analysis.xlsx"
            _xlsx(p, data, rows)
        else:
            raise ValueError(f"صيغة غير مدعومة: {fmt}")
        written.append(p)
    return written


def _xlsx(path: Path, data: dict, rows: list[list]) -> None:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font

    wb = Workbook()

    ws = wb.active
    ws.title = "Videos"
    ws.append(VIDEO_COLS)
    for r in rows:
        ws.append(r)
    for c in ws[1]:
        c.font = Font(bold=True)
    for col, width in zip("ABCDEFGHI", [12, 60, 12, 10, 10, 10, 45, 70, 70]):
        ws.column_dimensions[col].width = width
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"

    ws2 = wb.create_sheet("Summary")
    ws2.append(["profile", json.dumps(data.get("profile", {}), ensure_ascii=False)])
    for k, v in data.get("stats", {}).items():
        if k in ("top_videos", "top_title_words"):
            continue
        ws2.append([k, str(v)])
    ws2.column_dimensions["A"].width = 30
    ws2.column_dimensions["B"].width = 80

    ws3 = wb.create_sheet("Keywords")
    ws3.append(["word", "count"])
    for w, n in data.get("stats", {}).get("top_title_words", []):
        ws3.append([w, n])

    if data.get("similar"):
        ws4 = wb.create_sheet("Similar")
        ws4.append(["source", "name", "url", "stars/downloads", "updated", "description"])
        for s in data["similar"]:
            ws4.append([s.get("source"), s.get("name"), s.get("url"),
                        s.get("stars", s.get("downloads")), s.get("updated"), s.get("description", "")])
        ws4.column_dimensions["B"].width = 40
        ws4.column_dimensions["F"].width = 80

    wb.save(path)
