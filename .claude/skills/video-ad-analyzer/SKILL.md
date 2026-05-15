---
name: video-ad-analyzer
description: Use when the user wants to analyze ad video performance — hook rate (2s/3s/6s), retention curves (25/50/75/100%), and what's driving outliers. Pairs videos in inbox/videos/ with rows in inbox/performance.csv (CSV exported from TikTok or Meta ads manager). Filename convention is <ad_id>.mp4 or <ad_id>__<label>.mp4.
---

# Video Ad Analyzer

A skill for ad buyers who shoot content. Joins ad-platform performance CSVs with the actual video files, transcribes them, samples hook frames, and produces a per-video + roll-up analysis grounded in what the viewer actually sees and hears in the first few seconds.

## When to use this skill

- User has a folder of ad videos plus a performance CSV exported from TikTok or Meta ads manager.
- They want hook-rate analysis at 2s / 3s / 6s plus retention at 25/50/75/100%, ranked across the account.
- They want a qualitative explanation of *why* specific videos over- or under-performed at the hook.
- They want patterns surfaced across many videos ("openings with on-screen text outperform by X%").

## Required inputs

```
inbox/
├── performance.csv          # exported from TikTok Ads Manager or Meta Ads Manager
└── videos/
    ├── 1799234567890123456.mp4              # filename = ad_id
    ├── 1799234567890123457__face-hook.mp4   # ad_id__optional-label is also fine
    └── ...
```

The `ad_id` parsed from the filename joins to the matching column in the CSV (`Ad ID` on TikTok, `Ad ID` on Meta). The skill handles common header aliases — see `README.md` for the full list.

## Workflow

### Step 1 — Ingest

Run the ingest script. It pairs each video to its CSV row, transcribes audio via Whisper, extracts frames at 0.5s / 1s / 2s / 3s / 6s, and computes hook + retention metrics.

```bash
python .claude/skills/video-ad-analyzer/ingest.py --inbox inbox
```

Outputs written under `inbox/output/`:

```
output/
├── per-video/
│   └── <ad_id>.json        # transcript, metrics, frame paths, raw CSV row
├── frames/
│   └── <ad_id>/frame_*.jpg
└── aggregate.json          # account medians for hook_rate_2s/3s/6s
```

Flags:
- `--skip-transcribe` — skip Whisper (useful while iterating on frame analysis).
- `--skip-frames` — skip ffmpeg frame extraction.

Requirements: `ffmpeg` on PATH, and either `GROQ_API_KEY` or `OPENAI_API_KEY` set for transcription. The script picks Groq first (cheaper, faster) and falls back to OpenAI.

### Step 2 — Per-video analysis

For each `inbox/output/per-video/<ad_id>.json`:

1. Read the JSON to get the transcript, metrics, and frame paths.
2. Use the Read tool on each frame in `inbox/output/frames/<ad_id>/` (Read handles JPEGs natively).
3. Compare this video's `hook_rate_3s` (or `_2s` / `_6s` depending on platform) to the matching median in `aggregate.json`.
4. Write `inbox/output/per-video/<ad_id>.md` with:
   - **Header**: ad_id, ad_name, hook_rate vs. account median, retention curve.
   - **Hook (0–3s)**: what the viewer sees in frames 0.5s / 1s / 2s / 3s, and what they hear in the opening transcript.
   - **Why this hook performs the way it does**: 2–4 specific bullets — text overlay choices, face presence, motion, audio question, claim density, pacing. Be concrete; reference the frames.
   - **Drop-off shape**: where retention falls off a cliff (e.g., 25%→50% drop is the killer).
   - **One thing to try next**: actionable, specific to this creative.

### Step 3 — Roll-up

After all per-video analyses are written, write `inbox/output/rollup.md`:

- **Top 5 / Bottom 5** by hook_rate_3s (or _6s on Meta).
- **Patterns in top performers** — visual, transcript, length, pacing. Cite the ad_ids.
- **Hook-but-don't-hold vs. closers** — videos with high hook but low retention vs. high retention throughout. Different fix for each.
- **3–5 concrete recommendations** for the next batch of creatives. Phrased as testable hypotheses, not platitudes.

## Notes

- Organic TikTok/IG analytics don't expose exact-threshold hook rate the same way paid does. If the user is analyzing organic content, the hook columns will be missing — fall back to whatever proxy the CSV provides (avg watch time, full watches) and say so explicitly in the report.
- Don't invent metrics. If the CSV is missing a column, mark it as "n/a" in the report rather than guessing.
- Transcription is best-effort. If Whisper fails for a video, the JSON will have a `transcript_error` field — proceed with frame-only analysis for that one.
