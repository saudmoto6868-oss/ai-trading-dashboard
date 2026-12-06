"""Platform detection and metadata fetch. One easy source per site.

YouTube / TikTok / Facebook / Instagram single posts -> yt-dlp (no key).
Instagram profile + META_ACCESS_TOKEN -> Meta Business Discovery (official API).
"""
from __future__ import annotations

import concurrent.futures as cf
import os
import re
from urllib.parse import urlparse

import requests
import yt_dlp

GRAPH = "https://graph.facebook.com/v21.0"
PREF_LANGS = ("ar", "en")
YT_CHANNEL_MARKS = ("/@", "/channel/", "/c/", "/user/")
YT_TABS = ("/videos", "/shorts", "/streams")


def detect(url: str) -> str:
    host = urlparse(url).netloc.lower().removeprefix("www.").removeprefix("m.")
    if host in ("youtube.com", "youtu.be") or host.endswith(".youtube.com"):
        return "youtube"
    if host.endswith("instagram.com"):
        return "instagram"
    if host.endswith("tiktok.com"):
        return "tiktok"
    if host.endswith("facebook.com") or host == "fb.watch":
        return "facebook"
    raise ValueError(f"منصة غير مدعومة: {host}")


def youtube_channel_base(url: str) -> str | None:
    """Return channel root (no tab) if url is a channel, else None."""
    if not any(m in url for m in YT_CHANNEL_MARKS):
        return None
    base = url.split("?")[0].rstrip("/")
    for tab in YT_TABS:
        if base.endswith(tab):
            base = base[: -len(tab)]
    return base


def normalize_url(url: str, platform: str) -> str:
    if platform == "youtube":
        base = youtube_channel_base(url)
        if base:
            return base + "/videos"
    return url


def ig_username(url: str) -> str:
    parts = [p for p in urlparse(url).path.split("/") if p]
    if not parts or parts[0] in {"p", "reel", "reels", "tv", "explore"}:
        raise ValueError("رابط إنستجرام لازم يكون بروفايل: instagram.com/<username>")
    return parts[0]


def is_ig_profile(url: str) -> bool:
    try:
        ig_username(url)
        return True
    except ValueError:
        return False


# ---------- Instagram via Meta Business Discovery ----------

def norm_ig(m: dict) -> dict:
    cap = m.get("caption") or ""
    return {
        "id": m.get("id"),
        "title": cap.strip().split("\n")[0][:120],
        "description": cap,
        "url": m.get("permalink") or "",
        "upload_date": (m.get("timestamp") or "")[:10].replace("-", ""),
        "duration": None,
        "views": m.get("video_views"),
        "likes": m.get("like_count"),
        "comments": m.get("comments_count"),
        "tags": [t[1:] for t in cap.split() if t.startswith("#")],
        "chapters": [],
        "transcript": "",
        "media_type": m.get("media_type"),
    }


def ig_business_discovery(username: str, limit: int) -> tuple[dict, list[dict]]:
    token = os.environ.get("META_ACCESS_TOKEN")
    uid = os.environ.get("META_IG_USER_ID")
    if not token or not uid:
        raise RuntimeError("Instagram: محتاج META_ACCESS_TOKEN و META_IG_USER_ID")
    media = (
        f"media.limit({limit}){{id,caption,media_type,permalink,timestamp,"
        "like_count,comments_count,video_views}"
    )
    fields = (
        f"business_discovery.username({username}){{username,name,biography,"
        f"followers_count,media_count,{media}}}"
    )
    r = requests.get(f"{GRAPH}/{uid}", params={"fields": fields, "access_token": token}, timeout=60)
    if r.status_code != 200:
        msg = r.json().get("error", {}).get("message", r.text[:200])
        raise RuntimeError(f"Meta API {r.status_code}: {msg}")
    bd = r.json()["business_discovery"]
    profile = {k: bd.get(k) for k in ("username", "name", "biography", "followers_count", "media_count")}
    entries = [norm_ig(m) for m in bd.get("media", {}).get("data", [])]
    return profile, entries


# ---------- yt-dlp path (YouTube, TikTok, Facebook, Instagram posts) ----------

def ydl_opts(cookies: str | None, **extra) -> dict:
    opts = {"quiet": True, "no_warnings": True, "skip_download": True, "ignoreerrors": True}
    if cookies:
        opts["cookiesfrombrowser"] = (cookies,)
    opts.update(extra)
    return opts


def pick_track(info: dict) -> tuple[str | None, str | None]:
    for lang in PREF_LANGS:
        for pool in ("subtitles", "automatic_captions"):
            tracks = (info.get(pool) or {}).get(lang) or []
            for fmt in ("json3", "vtt"):
                for t in tracks:
                    if t.get("ext") == fmt and t.get("url"):
                        return fmt, t["url"]
    return None, None


def parse_transcript(fmt: str, body: str) -> str:
    if fmt == "json3":
        import json

        data = json.loads(body)
        text = " ".join(s.get("utf8", "") for ev in data.get("events", []) for s in ev.get("segs") or [])
    else:
        out: list[str] = []
        for line in body.splitlines():
            line = re.sub(r"<[^>]+>", "", line).strip()
            if not line or "-->" in line or line.startswith(("WEBVTT", "Kind:", "Language:")) or line.isdigit():
                continue
            if not out or out[-1] != line:  # VTT repeats lines; drop consecutive dupes
                out.append(line)
        text = " ".join(out)
    return " ".join(text.split())


def fetch_transcript(fmt: str, track_url: str) -> str:
    r = requests.get(track_url, timeout=30)
    r.raise_for_status()
    return parse_transcript(fmt, r.text)


def norm_ytdlp(info: dict, transcript: str) -> dict:
    return {
        "id": info.get("id"),
        "title": info.get("title") or "",
        "url": info.get("webpage_url") or "",
        "upload_date": info.get("upload_date") or "",
        "duration": info.get("duration"),
        "views": info.get("view_count"),
        "likes": info.get("like_count"),
        "comments": info.get("comment_count"),
        "description": info.get("description") or "",
        "tags": info.get("tags") or [],
        "chapters": [c.get("title", "") for c in info.get("chapters") or []],
        "transcript": transcript,
    }


def _entry_url(e: dict, platform: str) -> str:
    u = e.get("webpage_url") or e.get("url") or ""
    if platform == "youtube" and not u.startswith("http"):
        u = f"https://www.youtube.com/watch?v={u}"
    return u


def _enrich(url: str, cookies: str | None) -> dict | None:
    try:
        with yt_dlp.YoutubeDL(ydl_opts(cookies)) as ydl:
            info = ydl.extract_info(url, download=False)
    except Exception as exc:  # one bad video must not stop the run
        print(f"  تخطيت {url}: {exc}")
        return None
    if not info:
        return None
    fmt, track = pick_track(info)
    transcript = ""
    if track:
        try:
            transcript = fetch_transcript(fmt, track)
        except Exception:
            transcript = ""
    return norm_ytdlp(info, transcript)


def fetch_ytdlp(url: str, platform: str, limit: int | None, cookies: str | None) -> tuple[dict, list[dict]]:
    with yt_dlp.YoutubeDL(ydl_opts(cookies, extract_flat="in_playlist", playlistend=limit)) as ydl:
        top = ydl.extract_info(url, download=False) or {}
    if top.get("entries") is not None:
        profile = {
            "name": top.get("channel") or top.get("uploader") or top.get("title"),
            "followers": top.get("channel_follower_count"),
            "description": top.get("description") or "",
        }
        urls = [_entry_url(e, platform) for e in top.get("entries") or [] if e]
    else:
        profile = {"name": top.get("uploader") or top.get("channel") or ""}
        urls = [url]
    with cf.ThreadPoolExecutor(max_workers=6) as pool:
        entries = [e for e in pool.map(lambda u: _enrich(u, cookies), urls) if e]
    return profile, entries
