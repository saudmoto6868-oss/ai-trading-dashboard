"""Media ops: extract video/audio, transcribe, translate.

Transcribe backends:
- gemini  (default): Gemini reads YouTube URL directly or an uploaded local file.
- whisper (local, free): needs `pip install faster-whisper`; no key, no upload.
"""
from __future__ import annotations

from pathlib import Path

import yt_dlp

import gemini_client as gc

MIME = {".mp3": "audio/mp3", ".m4a": "audio/mp4", ".wav": "audio/wav", ".mp4": "video/mp4", ".webm": "video/webm"}
TRANSCRIBE_PROMPT = (
    "فرّغ الكلام اللي في الملف حرفياً مع الطوابع الزمنية [mm:ss] لكل جملة، "
    "وحدد المتحدث لو أكتر من واحد. لو فيه كلام بلغة تانية اكتبه بلغته الأصلية."
)


def download_media(url: str, dest: Path, kind: str = "video", cookies: str | None = None) -> list[Path]:
    """kind: 'video' (mp4) or 'audio' (mp3). Returns downloaded files."""
    dest.mkdir(parents=True, exist_ok=True)
    opts = {
        "outtmpl": str(dest / "%(title).80B [%(id)s].%(ext)s"),
        "quiet": True,
        "no_warnings": True,
        "ignoreerrors": False,
        "retries": 10,
        "fragment_retries": 10,
    }
    if cookies:
        opts["cookiesfrombrowser"] = (cookies,)
    if kind == "audio":
        opts["format"] = "bestaudio/best"
        opts["postprocessors"] = [{"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "192"}]
    else:
        opts["format"] = "bv*+ba/b"
        opts["merge_output_format"] = "mp4"
    files: list[Path] = []
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=True)
        for e in (info.get("entries") or [info]) if info else []:
            if not e:
                continue
            base = Path(ydl.prepare_filename(e))
            target = base.with_suffix(".mp3" if kind == "audio" else ".mp4")
            if target.exists():
                files.append(target)
            elif base.exists():
                files.append(base)
    return files


def transcribe(source: str, backend: str = "gemini", lang: str | None = None) -> str:
    """source: YouTube URL or local audio/video file path."""
    if backend == "whisper":
        return _whisper(source, lang)
    is_local = Path(source).exists()
    if not is_local:
        return gc.generate(gc.video_parts(source, TRANSCRIBE_PROMPT))
    path = Path(source)
    mime = MIME.get(path.suffix.lower(), "audio/mp3")
    if path.stat().st_size < 18 * 1024 * 1024:
        parts = gc.inline_audio_parts(path, mime, TRANSCRIBE_PROMPT)
    else:
        parts = gc.audio_parts(gc.upload_file(path, mime), mime, TRANSCRIBE_PROMPT)
    return gc.generate(parts)


def _whisper(source: str, lang: str | None) -> str:
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:
        raise RuntimeError("whisper backend: pip install faster-whisper") from exc
    path = source
    if source.startswith("http"):
        path = str(download_media(source, Path.home() / "Downloads" / "social-analyzer" / "_audio", kind="audio")[0])
    model = WhisperModel("small", device="auto", compute_type="int8")
    segs, _ = model.transcribe(path, language=lang, vad_filter=True)
    return "\n".join(f"[{s.start:06.1f}] {s.text.strip()}" for s in segs)


def translate(text: str, target: str = "ar") -> str:
    prompt = (
        f"ترجم النص التالي إلى {target} بأمانة، واحفظ الطوابع الزمنية والتقسيم. "
        "ما تضيفش ولا تحذفش معلومات.\n\n" + text
    )
    return gc.generate([{"text": prompt}])
