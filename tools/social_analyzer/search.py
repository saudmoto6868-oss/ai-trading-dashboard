"""Search: web (Gemini + Google grounding), images (ddgs, optional), sounds/videos (yt-dlp ytsearch)."""
from __future__ import annotations

import yt_dlp

import gemini_client as gc


def web(query: str) -> dict:
    answer, sources = gc.web_search(query)
    return {"query": query, "answer": answer, "sources": sources}


def images(query: str, n: int = 10) -> list[dict]:
    try:
        from ddgs import DDGS
    except ImportError as exc:
        raise RuntimeError("images: pip install ddgs") from exc
    with DDGS() as d:
        return [
            {"title": r.get("title"), "image": r.get("image"), "url": r.get("url")}
            for r in d.images(query, max_results=n)
        ]


def sounds(query: str, n: int = 10) -> list[dict]:
    """YouTube search for audio/music; returns metadata, no download."""
    opts = {"quiet": True, "no_warnings": True, "extract_flat": "in_playlist", "skip_download": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(f"ytsearch{n}:{query}", download=False) or {}
    return [
        {"title": e.get("title"), "url": e.get("url") and f"https://www.youtube.com/watch?v={e['url']}",
         "duration": e.get("duration"), "channel": e.get("channel")}
        for e in info.get("entries") or [] if e
    ]
