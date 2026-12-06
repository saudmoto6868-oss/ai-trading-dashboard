"""Social channel analyzer CLI.

  python3 analyze.py analyze <url> [--limit N] [--no-ai] [--video-top N] [--download] [--shorts]
  python3 analyze.py download <url> [--shorts] [--audio]
  python3 analyze.py transcribe <url|file> [--backend gemini|whisper] [--lang ar]
  python3 analyze.py translate <text|file> [--to ar]
  python3 analyze.py search web|images|sounds <query> [-n 10]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import statistics
import sys
from collections import Counter
from datetime import date
from pathlib import Path

import discover
import export
import gemini_client as gc
import media
import search
import sources

OUT_DEFAULT = Path.home() / "Downloads" / "social-analyzer"
STOP = set("و في من على إلى عن مع هذا هذه ده دي ال the a an and of to in is it for on with this that you your".split())

REPORT_PROMPT = """أنت محلل محتوى محترف. المنصة: {platform}.
القواعد:
- اعتمد على البيانات اللي تحت بس. ما تخترعش أرقام ولا فيديوهات.
- لو بيانات ناقصة (مثلا مفيش نص مكتوب) قول ده صراحة.
- اكتب بالعربي المصري الواضح، ومصطلحات المجال بالإنجليزي لو لزم.

البيانات العامة:
{profile}

إحصائيات محسوبة من الكود (دقيقة):
{stats}

الفيديوهات:
{videos}

اكتب التقرير بالأقسام دي بالترتيب:
1. نظرة عامة على الحساب: هو عن إيه، مين الجمهور، أسلوب المحتوى.
2. المواضيع الرئيسية وتوزيعها.
3. ملخص كل فيديو: سطرين لكل فيديو (الفكرة + النقطة الأقوى)، بنفس ترتيب القائمة.
4. أفضل 5 فيديوهات وليه نجحوا.
5. الأنماط: أسلوب العناوين، المدة المناسبة حسب البيانات، معدل النشر، الكلمات المتكررة.
6. نقاط ضعف أو فرص ضايعة.
7. أفضل توصيات عملية مرتبة حسب الأثر (5 بحد أقصى).
8. حدود التحليل: إيه الناقص عشان القرار يبقى أدق.
"""
VIDEO_PROMPT = (
    "اشرح الفيديو ده بالعربي المصري في 6-10 نقاط: الفكرة الرئيسية، الأفكار بالترتيب، "
    "وأي حاجة بصرية مهمة النص ما بيقولهاش. وبعدين سطر واحد: ينفع نموذج للقناة ليه؟"
)


def parse_date(s: str | None) -> date | None:
    try:
        return date(int(s[:4]), int(s[4:6]), int(s[6:8]))
    except (TypeError, ValueError):
        return None


def stats(entries: list[dict]) -> dict:
    views = [e["views"] for e in entries if isinstance(e.get("views"), (int, float))]
    dates = sorted(d for d in (parse_date(e.get("upload_date")) for e in entries) if d)
    gaps = [(b - a).days for a, b in zip(dates, dates[1:])]
    durs = [e["duration"] for e in entries if e.get("duration")]
    words = Counter(
        w
        for e in entries
        for w in re.findall(r"[\w؀-ۿ]{3,}", (e.get("title") or "").lower())
        if w not in STOP
    )
    top = sorted(entries, key=lambda e: e.get("views") or 0, reverse=True)[:5]
    return {
        "videos": len(entries),
        "total_views": sum(views),
        "avg_views": round(statistics.mean(views)) if views else None,
        "median_views": statistics.median(views) if views else None,
        "first_upload": str(dates[0]) if dates else None,
        "last_upload": str(dates[-1]) if dates else None,
        "avg_days_between_uploads": round(statistics.mean(gaps), 1) if gaps else None,
        "avg_duration_s": round(statistics.mean(durs)) if durs else None,
        "videos_le_60s": sum(1 for d in durs if d <= 60),
        "top_title_words": words.most_common(15),
        "top_videos": [{"title": e["title"], "views": e.get("views"), "url": e.get("url")} for e in top],
    }


def build_prompt(platform: str, profile: dict, st: dict, entries: list[dict]) -> str:
    blocks = []
    for i, e in enumerate(sorted(entries, key=lambda e: e.get("upload_date") or "", reverse=True), 1):
        blocks.append(
            f"### فيديو {i}\n"
            f"- العنوان: {e['title']}\n"
            f"- التاريخ: {e.get('upload_date')}  المشاهدات: {e.get('views')}  "
            f"اللايكات: {e.get('likes')}  التعليقات: {e.get('comments')}  المدة(ث): {e.get('duration')}\n"
            f"- الوصف: {(e.get('description') or '')[:600]}\n"
            f"- الفصول: {', '.join(e.get('chapters') or [])[:300]}\n"
            f"- الكلمات المفتاحية: {', '.join((e.get('tags') or [])[:20])}\n"
            f"- النص المكتوب (مقتطف): {(e.get('transcript') or '')[:2500] or 'مش متاح'}\n"
        )
    return REPORT_PROMPT.format(
        platform=platform,
        profile=json.dumps(profile, ensure_ascii=False),
        stats=json.dumps(st, ensure_ascii=False, indent=1),
        videos="\n".join(blocks),
    )


def stats_report(platform: str, profile: dict, st: dict) -> str:
    lines = [f"# تقرير {platform}: {profile.get('name') or ''}", "", "## أرقام محسوبة", ""]
    lines += [f"- {k}: {v}" for k, v in st.items() if k not in ("top_videos", "top_title_words")]
    lines += ["", "## أعلى الفيديوهات"]
    lines += [f"- {t['views']} مشاهدة — {t['title']} ({t['url']})" for t in st["top_videos"]]
    return "\n".join(lines) + "\n"


KNOWLEDGE_PROMPT = (
    "استخرج المحتوى المعرفي من الفيديو ده بالعربي المصري. اعتمد على النص والوصف بس، ولا تضيف معلومات من عندك.\n"
    "الأقسام: 1) الموضوع الأساسي 2) المفاهيم والتعريفات 3) الحقائق والأرقام المذكورة "
    "4) الخطوات أو الطريقة بالترتيب 5) الأدوات والمراجع المذكورة 6) المستوى (مبتدئ/متوسط/متقدم) "
    "7) نقاط تحتاج تتحقق منها. لو معلومة مش موجودة في النص اكتب 'مش مذكور'.\n\n"
    "العنوان: {title}\nالوصف: {description}\nالنص المكتوب: {transcript}"
)


def build_knowledge(entries: list[dict]) -> dict[str, str]:
    out: dict[str, str] = {}
    for e in entries:
        body = KNOWLEDGE_PROMPT.format(
            title=e["title"], description=(e.get("description") or "")[:1500],
            transcript=(e.get("transcript") or "")[:6000] or "مش متاح",
        )
        try:
            out[e["id"]] = gc.generate([{"text": body}])
        except RuntimeError as exc:
            out[e["id"]] = f"فشل: {exc}"
    return out


def write_outputs(out: Path, platform: str, profile: dict, entries: list[dict], st: dict,
                  report: str, notes: dict[str, str], source: str, fmts: list[str],
                  knowledge: dict[str, str], similar: list[dict]) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text(report, encoding="utf-8")
    data = {"platform": platform, "source": source, "profile": profile, "stats": st,
            "videos": entries, "video_notes": notes, "knowledge": knowledge, "similar": similar}
    written = export.export_all(out, data, [f for f in fmts if f != "md"])
    return [out / "report.md", *written]


def download_targets(platform: str, url: str, entries: list[dict], shorts: bool) -> list[str]:
    if platform == "youtube":
        base = sources.youtube_channel_base(url)
        if base:
            return [base + "/videos"] + ([base + "/shorts"] if shorts else [])
        return [url]
    if platform == "instagram" and entries and entries[0].get("url", "").startswith("https://www.instagram.com/p/"):
        return [e["url"] for e in entries if e.get("url")]
    return [url]


def download_all(targets: list[str], dest: Path, cookies: str | None, limit: int | None, audio: bool) -> None:
    import yt_dlp

    dest.mkdir(parents=True, exist_ok=True)
    opts = {
        "outtmpl": str(dest / "%(upload_date|nodate)s - %(title).80B [%(id)s].%(ext)s"),
        "format": "bestaudio/best" if audio else "bv*+ba/b",
        "merge_output_format": None if audio else "mp4",
        "writeinfojson": True, "writedescription": True, "writethumbnail": True,
        "download_archive": str(dest / "archive.txt"),  # re-runs skip what is already here
        "ignoreerrors": True, "retries": 10, "fragment_retries": 10,
        "playlistend": limit,
    }
    if audio:
        opts["postprocessors"] = [{"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "192"}]
    if cookies:
        opts["cookiesfrombrowser"] = (cookies,)
    with yt_dlp.YoutubeDL(opts) as ydl:
        ydl.download(targets)


def cmd_analyze(a: argparse.Namespace) -> None:
    platform = sources.detect(a.url)
    url = sources.normalize_url(a.url, platform)
    limit = a.limit or None
    token = os.environ.get("META_ACCESS_TOKEN")
    if platform == "instagram" and token and sources.is_ig_profile(url):
        profile, entries = sources.ig_business_discovery(sources.ig_username(url), limit or 50)
        source = "Meta Business Discovery"
    else:
        profile, entries = sources.fetch_ytdlp(url, platform, limit, a.cookies_from_browser)
        source = "yt-dlp"
    if not entries:
        sys.exit("ما لقيتش فيديوهات. جرّب --cookies-from-browser chrome لو المنصة محتاجة تسجيل دخول.")

    st = stats(entries)
    handle = profile.get("username") or profile.get("name") or "account"
    handle = re.sub(r"[^\w.-]+", "_", str(handle))[:60]
    out = Path(a.out) / f"{platform}-{handle}"

    notes: dict[str, str] = {}
    knowledge: dict[str, str] = {}
    similar: list[dict] = []
    fmts = [f.strip() for f in a.format.split(",") if f.strip()]
    if a.no_ai:
        report = stats_report(platform, profile, st)
    else:
        report = gc.generate([{"text": build_prompt(platform, profile, st, entries)}])
        if a.deep:
            knowledge = build_knowledge(entries)
        if a.video_top and platform == "youtube":
            for e in sorted(entries, key=lambda e: e.get("views") or 0, reverse=True)[: a.video_top]:
                try:
                    notes[e["id"]] = gc.generate(gc.video_parts(e["url"], VIDEO_PROMPT))
                except RuntimeError as exc:
                    notes[e["id"]] = f"فشل: {exc}"
            if notes:
                report += "\n\n## شرح الفيديوهات (Gemini شاف الفيديو نفسه)\n" + "\n\n".join(
                    f"### {e['title']}\n{notes[e['id']]}" for e in entries if e.get("id") in notes)
    if knowledge:
        report += "\n\n## المحتوى المعرفي لكل فيديو\n" + "\n\n".join(
            f"### {e['title']}\n{knowledge[e['id']]}" for e in entries if e.get("id") in knowledge)
    if a.similar:
        topic = " ".join(w for w, _ in st["top_title_words"][:5]) or profile.get("name") or a.url
        similar = discover.open_source(topic, 10)
        try:
            sim = discover.similar_channels(a.url, topic)
            report += "\n\n## قنوات وأدوات مشابهة (بحث ويب)\n" + sim["answer"]
        except Exception as exc:
            report += f"\n\n## قنوات مشابهة: فشل البحث ({exc})\n"
        report += "\n\n## مشاريع مفتوحة المصدر (metadata بس، مش متنزلة ولا متشغلة)\n" + "\n".join(
            f"- [{s.get('name')}]({s.get('url')}) — {s.get('source')} — ⭐{s.get('stars', s.get('downloads', '?'))} — آخر تحديث {s.get('updated', '?')}"
            for s in similar if s.get("url"))
    written = write_outputs(out, platform, profile, entries, st, report, notes, source, fmts, knowledge, similar)
    print(f"تم: {out}\n" + "\n".join(f"- {p.name}" for p in written)
          + f"\n(عدد الفيديوهات: {len(entries)}, المصدر: {source})")

    if a.download:
        targets = download_targets(platform, url, entries, a.shorts)
        download_all(targets, out / "media", a.cookies_from_browser, limit, audio=False)
        print(f"تحميل: {out / 'media'}")


def cmd_download(a: argparse.Namespace) -> None:
    platform = sources.detect(a.url)
    url = sources.normalize_url(a.url, platform)
    targets = download_targets(platform, url, [], a.shorts)
    dest = Path(a.out) / f"{platform}-download"
    download_all(targets, dest, a.cookies_from_browser, a.limit or None, audio=a.audio)
    print(f"تحميل: {dest}")


def cmd_transcribe(a: argparse.Namespace) -> None:
    print(media.transcribe(a.source, backend=a.backend, lang=a.lang))


def cmd_translate(a: argparse.Namespace) -> None:
    text = Path(a.text).read_text(encoding="utf-8") if Path(a.text).exists() else a.text
    print(media.translate(text, a.to))


def cmd_search(a: argparse.Namespace) -> None:
    if a.kind == "web":
        r = search.web(a.query)
        print(r["answer"] + "\n\nالمصادر:\n" + "\n".join(f"- {s['title']} {s['url']}" for s in r["sources"]))
    elif a.kind == "images":
        for r in search.images(a.query, a.n):
            print(f"{r['title']}\n  {r['image']}\n  {r['url']}")
    else:
        for r in search.sounds(a.query, a.n):
            print(f"{r['title']} [{r['duration']}s] {r['url']}")


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description="تحليل قنوات/حسابات + تحميل + تفريغ + ترجمة + بحث")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("analyze")
    p.add_argument("url")
    p.add_argument("--limit", type=int, default=30, help="0 = كل الفيديوهات")
    p.add_argument("--no-ai", action="store_true")
    p.add_argument("--video-top", type=int, default=0, help="يوتيوب: Gemini يشوف أول N فيديو")
    p.add_argument("--download", action="store_true")
    p.add_argument("--shorts", action="store_true")
    p.add_argument("--deep", action="store_true", help="محتوى معرفي لكل فيديو (من النص)")
    p.add_argument("--similar", action="store_true", help="قنوات/أدوات مشابهة + مشاريع مفتوحة المصدر")
    p.add_argument("--format", default="md,csv,json", help="md,csv,json,xlsx (مفصولة بفاصلة)")
    p.add_argument("--cookies-from-browser", default=None)
    p.add_argument("--out", default=str(OUT_DEFAULT))
    p.set_defaults(fn=cmd_analyze)

    p = sub.add_parser("download")
    p.add_argument("url")
    p.add_argument("--audio", action="store_true")
    p.add_argument("--shorts", action="store_true")
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--cookies-from-browser", default=None)
    p.add_argument("--out", default=str(OUT_DEFAULT))
    p.set_defaults(fn=cmd_download)

    p = sub.add_parser("transcribe")
    p.add_argument("source", help="رابط يوتيوب أو ملف محلي")
    p.add_argument("--backend", choices=["gemini", "whisper"], default="gemini")
    p.add_argument("--lang", default=None)
    p.set_defaults(fn=cmd_transcribe)

    p = sub.add_parser("translate")
    p.add_argument("text", help="نص أو مسار ملف")
    p.add_argument("--to", default="ar")
    p.set_defaults(fn=cmd_translate)

    p = sub.add_parser("search")
    p.add_argument("kind", choices=["web", "images", "sounds"])
    p.add_argument("query")
    p.add_argument("-n", type=int, default=10)
    p.set_defaults(fn=cmd_search)

    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
