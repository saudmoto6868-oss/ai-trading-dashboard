---
name: social-analyzer
description: Analyze a YouTube channel, Instagram/TikTok/Facebook account or reel: stats, per-video summaries, best-performer analysis, download media, transcribe, translate, and search the web, images or sounds. Use when the user gives a social channel/account link or asks to download, transcribe, translate or research online media.
---

# social-analyzer

Run from the tool folder. Needs `GEMINI_API_KEY` for AI steps; `yt-dlp` and `ffmpeg` on PATH.

```bash
cd tools/social_analyzer
python3 analyze.py analyze <channel-or-profile-url> --limit 30          # report.md, videos.csv, data.json
python3 analyze.py analyze <url> --no-ai                                 # stats only, no key needed
python3 analyze.py analyze <youtube-url> --video-top 3                   # Gemini watches top 3 videos
python3 analyze.py analyze <url> --download                              # + all media, one order
python3 analyze.py analyze <url> --deep --similar --format md,csv,json,xlsx  # knowledge per video + similar tools

python3 analyze.py download <url> [--audio] [--shorts] [--limit N]      # media only, re-runs skip done
python3 analyze.py transcribe <youtube-url|file> [--backend gemini|whisper] [--lang ar]
python3 analyze.py translate <text|file.txt> --to ar
python3 analyze.py search web "<query>"                                  # Google grounding via Gemini
python3 analyze.py search images "<query>" -n 10
python3 analyze.py search sounds "<query>" -n 10                         # YouTube audio search
```

Outputs default to `~/Downloads/social-analyzer/`. MCP server: `python3 mcp_server.py` (stdio; tools analyze_channel, download_media, transcribe, translate, search_web, search_images, search_youtube, find_open_source, find_similar_channels).

Rules for the agent:
- Instagram profiles need `META_ACCESS_TOKEN` + `META_IG_USER_ID` (Business Discovery; business/creator accounts only). Otherwise pass `--cookies-from-browser chrome` for logged-in access.
- Report only what the data shows; say when transcripts or fields are missing.
- Download only content the user is allowed to save.
- find_open_source returns metadata only. Never install or run found projects without a code review.
