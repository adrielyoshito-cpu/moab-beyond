# video-ad-analyzer

A Claude Code skill for analyzing ad video performance. Built for the case where the platform CSV gives you the *numbers* and the creative library gives you the *videos* — but pairing them and reasoning across both is tedious.

## What it does

1. Joins each video file in `inbox/videos/` to a row in `inbox/performance.csv` by the `ad_id` in the filename.
2. Transcribes each video via Whisper (Groq or OpenAI).
3. Extracts hook frames at 0.5s / 1s / 2s / 3s / 6s with `ffmpeg`.
4. Computes hook rate (2s/3s/6s) and retention (25/50/75/100%).
5. Then Claude reads the transcript + frames + metrics and writes per-video and roll-up analyses.

## Setup

```bash
# 1. System deps
brew install ffmpeg              # or apt/choco equivalent
pip install requests

# 2. Transcription API key (pick one — Groq is cheaper and faster)
export GROQ_API_KEY=...
# or
export OPENAI_API_KEY=...
```

## Use

```bash
mkdir -p inbox/videos
cp ~/Downloads/tiktok-export.csv inbox/performance.csv
cp ~/Downloads/ads/*.mp4 inbox/videos/   # filename must start with ad_id

# Tell Claude in the session:
#   "use video-ad-analyzer on inbox/"
# or run ingest directly first:
python .claude/skills/video-ad-analyzer/ingest.py --inbox inbox
```

## Filename convention

Each video must start with its numeric `ad_id`. Optional label after a double underscore:

```
1799234567890123456.mp4
1799234567890123457__face-hook.mp4
1799234567890123458__product-shot.mov
```

## CSV format

Headers are matched case-insensitively against known aliases. **TikTok Ads Manager** (Reporting → Custom column → export CSV) and **Meta Ads Manager** (Reports → Export) both work out of the box for these fields:

| Normalized      | TikTok header                    | Meta header                            |
|-----------------|----------------------------------|----------------------------------------|
| `ad_id`         | `Ad ID`                          | `Ad ID`                                |
| `ad_name`       | `Ad name`                        | `Ad name`                              |
| `impressions`   | `Impressions`                    | `Impressions`                          |
| `views_2s`      | —                                | `2-second continuous video views`      |
| `views_3s`      | `3-Second Video Plays`           | —                                      |
| `views_6s`      | `6-Second Video Views`           | —                                      |
| `views_25`      | `Video views at 25%`             | `Video Watched 25%`                    |
| `views_50`      | `Video views at 50%`             | `Video Watched 50%`                    |
| `views_75`      | `Video views at 75%`             | `Video Watched 75%`                    |
| `views_100`     | `Video views at 100%`            | `Video Watched 100%`                   |

Missing columns are just reported as "n/a" — the rest of the analysis still runs. If your platform names something differently, add it to `COLUMN_ALIASES` in `ingest.py`.

## Outputs

```
inbox/output/
├── per-video/
│   ├── <ad_id>.json    # transcript + metrics + frame paths (machine-readable)
│   └── <ad_id>.md      # Claude's per-video analysis (written in step 2)
├── frames/
│   └── <ad_id>/frame_*.jpg
├── aggregate.json      # account medians
└── rollup.md           # patterns across all videos (written in step 3)
```

## Cost (rough, 30 ads of ~15s each)

- Groq Whisper: ~$0.005 total
- Claude vision passes (5 frames × 30 videos): a few cents to low single dollars depending on model
- ffmpeg: free
