# Cookie Pipeline — Demo

> **This is a public demo repository.** It shows the architecture, interfaces, and configuration of the full pipeline. The production implementation is private.

Automated content pipeline for [Cookie Cowork](https://cookiecowork.com), a coworking space in Chiang Mai, Thailand.

---

## What It Does

A non-technical operator (Cookie) drops property photos into a Google Drive folder or sends a Telegram message. The pipeline takes it from there — fully automated, end to end:

1. **Intake** — monitors Google Drive inbox folder or Telegram for new listing submissions
2. **Extract** — AI vision analyzes photos to identify property details (title, price, location, features)
3. **Script** — generates a bilingual Thai/English short-form video script with SSML voiceover markup
4. **TTS** — renders Thai voiceover using Google Cloud TTS (`th-TH-Chirp3-HD-Kore`)
5. **Image processing** — sky replacement, color enhancement, watermark/logo compositing
6. **Video assembly** — FFmpeg builds a vertical video with captions, branding, and motion
7. **Publish** — pushes to WordPress, YouTube, TikTok, Instagram, and Facebook simultaneously
8. **Notify** — Telegram confirmation when the listing is live

Total time from photo drop to published video: ~3–5 minutes, zero human intervention.

---

## Architecture

```
Google Drive inbox / Telegram bot
         │
         ▼
    main.py / webhook_server.py
         │
         ▼
    extractor.py          ← AI vision: property details from photos
         │
         ▼
    scriptwriter.py       ← Claude/OpenAI: Thai SSML script + platform captions
         │
         ▼
    tts_engine.py         ← Google Cloud TTS: Thai voiceover render
         │
         ▼
    image_processor.py    ← Pillow/OpenCV: sky swap, enhance, watermark
         │
         ▼
    video_processor.py    ← FFmpeg: vertical video assembly
         │
         ▼
    packager.py           ← thumbnail + metadata bundle
         │
         ▼
    ┌────────────────────────────────────────┐
    │           Publishers                   │
    │  wordpress_publisher.py                │
    │  youtube_publisher.py                  │
    │  tiktok_publisher.py                   │
    │  instagram_publisher.py                │
    │  facebook_publisher.py                 │
    └────────────────────────────────────────┘
         │
         ▼
    telegram_bot.py       ← "Your listing is live" notification
```

---

## Module Overview

| Module | Role |
|---|---|
| `main.py` | Entry point — manual run or triggered by watcher |
| `webhook_server.py` | FastAPI server — listens for email/Telegram triggers |
| `extractor.py` | AI vision extraction of property details from photos |
| `scriptwriter.py` | Bilingual script generation (Thai SSML + platform captions) |
| `tts_engine.py` | Google Cloud TTS voiceover rendering |
| `image_processor.py` | Photo enhancement, sky replacement, watermark compositing |
| `video_processor.py` | FFmpeg vertical video assembly with captions |
| `packager.py` | Bundles output: video, watermarked photos, metadata, captions |
| `drive_client.py` | Google Drive inbox/outbox management |
| `memory_logger.py` | Logs pipeline runs for analytics and debugging |
| `*_publisher.py` | Per-platform publishing (WP, YouTube, TikTok, IG, FB) |
| `telegram_bot.py` | Intake trigger + completion notifications |

---

## Stack

- **Python 3.12**
- **AI/LLM:** Anthropic Claude (vision + scripting), OpenAI (fallback)
- **TTS:** Google Cloud Text-to-Speech (`th-TH-Chirp3-HD-Kore`)
- **Video:** FFmpeg
- **Image:** Pillow, OpenCV
- **Storage/Intake:** Google Drive API, IMAP email
- **Publishing APIs:** WordPress REST, YouTube Data v3, TikTok Content Posting, Meta Graph
- **Trigger server:** FastAPI + uvicorn
- **Notifications:** python-telegram-bot

---

## Configuration

```bash
cp .env.example .env          # fill in credentials
cp config.example.json config.json
pip install -r requirements.txt
python3 main.py               # manual run
# or:
python3 webhook_server.py     # persistent trigger server
```

See `.env.example` and `config.example.json` for all required keys.

---

## Key Design Decisions

**Why fully automated?** The operator is non-technical and busy. The system needs zero friction — drop photos, done.

**Why bilingual Thai/English?** Target audience is Thai buyers browsing TikTok/Reels. Thai voiceover with English captions performs better than either alone in this market.

**Why separate clean vs. watermarked photo passes?** Clean photos are for Google Flow and video assembly where overlays interfere. Watermarked photos go to Facebook/website where branding matters.

**Why TTS off by default?** Voiceover rendering adds cost and latency. Most listings work fine as silent slideshows. TTS is opt-in per listing.

---

## Author

[Jeremy Lamkin](https://jeremylamkin.com) — built and deployed 2025–2026
