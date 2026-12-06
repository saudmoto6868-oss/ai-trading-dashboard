"""Gemini REST client: text, YouTube-video input, Files API upload, grounded web search.

Key comes from GEMINI_API_KEY only; sent in a header, never in the URL.
"""
from __future__ import annotations

import base64
import os
from pathlib import Path

import requests

BASE = "https://generativelanguage.googleapis.com/v1beta"
UPLOAD = "https://generativelanguage.googleapis.com/upload/v1beta/files"


def _key() -> str:
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("GEMINI_API_KEY مش متعرف")
    return key


def model_name() -> str:
    return os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")


def _post(model: str, body: dict, timeout: int = 300) -> dict:
    r = requests.post(
        f"{BASE}/models/{model}:generateContent",
        headers={"x-goog-api-key": _key(), "Content-Type": "application/json"},
        json=body,
        timeout=timeout,
    )
    if r.status_code != 200:
        raise RuntimeError(f"Gemini {r.status_code}: {r.text[:300]}")
    return r.json()


def _text(data: dict) -> str:
    try:
        return "".join(p.get("text", "") for p in data["candidates"][0]["content"]["parts"])
    except (KeyError, IndexError):
        raise RuntimeError(f"Gemini رجّع رد فاضي: {str(data)[:300]}")


def generate(parts: list[dict], model: str | None = None, temperature: float = 0.3) -> str:
    body = {"contents": [{"role": "user", "parts": parts}], "generationConfig": {"temperature": temperature}}
    return _text(_post(model or model_name(), body))


def video_parts(youtube_url: str, prompt: str) -> list[dict]:
    return [{"fileData": {"fileUri": youtube_url, "mimeType": "video/mp4"}}, {"text": prompt}]


def upload_file(path: Path, mime: str) -> str:
    """Resumable upload via Files API. Returns file uri for generateContent."""
    size = path.stat().st_size
    start = requests.post(
        UPLOAD,
        headers={
            "x-goog-api-key": _key(),
            "X-Goog-Upload-Protocol": "resumable",
            "X-Goog-Upload-Command": "start",
            "X-Goog-Upload-Header-Content-Length": str(size),
            "X-Goog-Upload-Header-Content-Type": mime,
            "Content-Type": "application/json",
        },
        json={"file": {"display_name": path.name}},
        timeout=60,
    )
    start.raise_for_status()
    up_url = start.headers["X-Goog-Upload-URL"]
    r = requests.post(
        up_url,
        headers={"Content-Length": str(size), "X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize"},
        data=path.read_bytes(),
        timeout=600,
    )
    r.raise_for_status()
    return r.json()["file"]["uri"]


def audio_parts(file_uri: str, mime: str, prompt: str) -> list[dict]:
    return [{"fileData": {"fileUri": file_uri, "mimeType": mime}}, {"text": prompt}]


def inline_audio_parts(path: Path, mime: str, prompt: str) -> list[dict]:
    """Small files only (under ~20MB request limit)."""
    return [
        {"inlineData": {"mimeType": mime, "data": base64.b64encode(path.read_bytes()).decode()}},
        {"text": prompt},
    ]


def web_search(query: str) -> tuple[str, list[dict]]:
    """Google Search grounding. Returns (answer, [{title, url}])."""
    body = {
        "contents": [{"role": "user", "parts": [{"text": query}]}],
        "tools": [{"google_search": {}}],
    }
    data = _post(model_name(), body)
    cand = data["candidates"][0]
    answer = _text(data)
    sources = [
        {"title": c["web"].get("title", ""), "url": c["web"].get("uri", "")}
        for c in (cand.get("groundingMetadata", {}).get("groundingChunks") or [])
        if "web" in c
    ]
    return answer, sources
