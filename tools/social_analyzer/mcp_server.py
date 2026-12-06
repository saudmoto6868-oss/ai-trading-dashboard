"""MCP server: exposes social-analyzer tools to Claude, ChatGPT, Gemini or any MCP-capable agent.

Run (stdio):  python3 mcp_server.py
"""
from __future__ import annotations

import contextlib
import io
import json

from mcp.server.fastmcp import FastMCP

import analyze
import discover
import media
import search

mcp = FastMCP("social-analyzer")


def _cli(argv: list[str]) -> str:
    """Run a CLI command in-process and return its stdout."""
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            analyze.main(argv)
    except SystemExit as exc:
        return f"error: {exc}"
    return buf.getvalue().strip()


@mcp.tool()
def analyze_channel(url: str, limit: int = 30, deep: bool = False, similar: bool = False,
                    formats: str = "md,csv,json,xlsx", no_ai: bool = False) -> str:
    """Analyze a YouTube channel or Instagram/TikTok/Facebook account. Writes report + exports; returns output paths."""
    argv = ["analyze", url, "--limit", str(limit), "--format", formats]
    if deep:
        argv.append("--deep")
    if similar:
        argv.append("--similar")
    if no_ai:
        argv.append("--no-ai")
    return _cli(argv)


@mcp.tool()
def download_media(url: str, audio_only: bool = False, include_shorts: bool = False, limit: int = 0) -> str:
    """Download all videos (or mp3 audio) of a channel/account into ~/Downloads/social-analyzer. Re-runs skip done items."""
    argv = ["download", url, "--limit", str(limit)]
    if audio_only:
        argv.append("--audio")
    if include_shorts:
        argv.append("--shorts")
    return _cli(argv)


@mcp.tool()
def transcribe(source: str, backend: str = "gemini", language: str = "") -> str:
    """Transcribe a YouTube URL or local audio/video file. backend: gemini | whisper."""
    return media.transcribe(source, backend=backend, lang=language or None)


@mcp.tool()
def translate(text: str, target_language: str = "ar") -> str:
    """Translate text, keeping timestamps and structure."""
    return media.translate(text, target_language)


@mcp.tool()
def search_web(query: str) -> str:
    """Web search with Google grounding (via Gemini). Returns answer + sources as JSON."""
    return json.dumps(search.web(query), ensure_ascii=False)


@mcp.tool()
def search_images(query: str, max_results: int = 10) -> str:
    """Image search (DuckDuckGo via ddgs). Returns JSON list of title/image/page url."""
    return json.dumps(search.images(query, max_results), ensure_ascii=False)


@mcp.tool()
def search_youtube(query: str, max_results: int = 10) -> str:
    """Search YouTube for videos or sounds/music. Returns metadata only, no download."""
    return json.dumps(search.sounds(query, max_results), ensure_ascii=False)


@mcp.tool()
def find_open_source(query: str, max_results: int = 10) -> str:
    """Find open-source projects on GitHub, GitLab, Hugging Face. Metadata only: nothing is installed or run."""
    return json.dumps(discover.open_source(query, max_results), ensure_ascii=False)


@mcp.tool()
def find_similar_channels(channel_url: str, topic: str) -> str:
    """Find similar channels and tools on the same topic (web search via Gemini)."""
    return json.dumps(discover.similar_channels(channel_url, topic), ensure_ascii=False)


if __name__ == "__main__":
    mcp.run()
