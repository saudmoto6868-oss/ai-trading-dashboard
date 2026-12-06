"""Offline checks for tools/social_analyzer (no network, no API key)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "social_analyzer"))
try:   # the tool's own dependency; not in the app's requirements (CI): skip instead of failing
    import yt_dlp  # noqa: F401
except ImportError:
    print("skip test_social_analyzer: yt_dlp not installed (pip install yt-dlp to run it)")
    sys.exit(0)

import analyze  # noqa: E402
import sources  # noqa: E402


def test_detect():
    assert sources.detect("https://www.youtube.com/@x") == "youtube"
    assert sources.detect("https://youtu.be/abc") == "youtube"
    assert sources.detect("https://m.instagram.com/reel/1/") == "instagram"
    assert sources.detect("https://www.tiktok.com/@u") == "tiktok"
    assert sources.detect("https://fb.watch/xyz/") == "facebook"
    try:
        sources.detect("https://example.com/x")
        raise AssertionError("expected ValueError")
    except ValueError:
        pass


def test_youtube_channel_normalize():
    assert sources.normalize_url("https://www.youtube.com/@x", "youtube") == "https://www.youtube.com/@x/videos"
    assert sources.normalize_url("https://www.youtube.com/@x/shorts", "youtube").endswith("@x/videos")
    single = "https://www.youtube.com/watch?v=abc"
    assert sources.normalize_url(single, "youtube") == single


def test_ig_username():
    assert sources.ig_username("https://www.instagram.com/someone/") == "someone"
    assert not sources.is_ig_profile("https://www.instagram.com/reel/abc/")


def test_vtt_parse_dedupes_and_strips():
    body = "WEBVTT\n\n00:00.000 --> 00:01.000\nhello <c>world</c>\n\n00:01.000 --> 00:02.000\nhello <c>world</c>\n"
    assert sources.parse_transcript("vtt", body) == "hello world"


def test_json3_parse():
    body = '{"events": [{"segs": [{"utf8": "a"}, {"utf8": " b"}]}, {"segs": [{"utf8": "c"}]}]}'
    assert sources.parse_transcript("json3", body) == "a b c"


def test_stats_basic():
    entries = [
        {"title": "Python tutorial", "views": 100, "upload_date": "20261101", "duration": 30},
        {"title": "Python advanced", "views": 300, "upload_date": "20261103", "duration": 600},
    ]
    st = analyze.stats(entries)
    assert st["videos"] == 2
    assert st["total_views"] == 400
    assert st["avg_views"] == 200
    assert st["avg_days_between_uploads"] == 2
    assert st["videos_le_60s"] == 1
    assert st["top_videos"][0]["views"] == 300


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
