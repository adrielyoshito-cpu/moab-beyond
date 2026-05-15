#!/usr/bin/env python3
"""Pair ad videos with a performance CSV, transcribe, extract hook frames.

Reads:
    <inbox>/performance.csv
    <inbox>/videos/<ad_id>[__<label>].<ext>

Writes:
    <inbox>/output/per-video/<ad_id>.json
    <inbox>/output/frames/<ad_id>/frame_*.jpg
    <inbox>/output/aggregate.json
"""
import argparse
import csv
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HOOK_FRAME_TIMES_SEC = [0.5, 1.0, 2.0, 3.0, 6.0]
VIDEO_EXTS = {".mp4", ".mov", ".m4v", ".webm", ".mkv"}

# Normalized field → list of header aliases seen across TikTok + Meta exports.
# Matching is case-insensitive and whitespace-trimmed.
COLUMN_ALIASES = {
    "ad_id":       ["ad_id", "Ad ID", "ad id"],
    "ad_name":     ["ad_name", "Ad name", "Ad Name"],
    "impressions": ["impressions", "Impressions"],
    "views_2s":    ["video_views_2s", "2-second continuous video views",
                    "2-Second Continuous Video Views", "2s video views"],
    "views_3s":    ["video_views_3s", "3-second video views",
                    "3-Second Video Plays", "3-Second Video Views"],
    "views_6s":    ["video_views_6s", "6-second video views",
                    "6-Second Video Views", "6-Second Video Plays"],
    "views_25":    ["video_views_p25", "Video views at 25%", "Video Watched 25%",
                    "Video Plays at 25%"],
    "views_50":    ["video_views_p50", "Video views at 50%", "Video Watched 50%",
                    "Video Plays at 50%"],
    "views_75":    ["video_views_p75", "Video views at 75%", "Video Watched 75%",
                    "Video Plays at 75%"],
    "views_100":   ["video_views_p100", "Video views at 100%", "Video Watched 100%",
                    "Video Plays at 100%"],
}


def find_column(headers, aliases):
    lower_headers = {h.lower().strip(): h for h in headers}
    for alias in aliases:
        if alias.lower() in lower_headers:
            return lower_headers[alias.lower()]
    return None


def parse_ad_id(filename):
    stem = Path(filename).stem
    m = re.match(r"^(\d+)(?:__.*)?$", stem)
    return m.group(1) if m else None


def load_performance(csv_path):
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        col_map = {key: find_column(headers, aliases)
                   for key, aliases in COLUMN_ALIASES.items()}
        if not col_map["ad_id"]:
            raise SystemExit(
                f"performance.csv has no recognized ad_id column. "
                f"Headers: {headers}"
            )
        rows = {}
        for row in reader:
            ad_id = str(row.get(col_map["ad_id"], "")).strip()
            if not ad_id:
                continue
            rows[ad_id] = {
                key: (row.get(col).strip() if col and row.get(col) else None)
                for key, col in col_map.items()
            }
        return rows, col_map


def extract_frames(video_path, out_dir, times=HOOK_FRAME_TIMES_SEC):
    out_dir.mkdir(parents=True, exist_ok=True)
    frames = []
    for t in times:
        out = out_dir / f"frame_{t:.1f}s.jpg"
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error",
             "-ss", str(t), "-i", str(video_path),
             "-frames:v", "1", "-q:v", "3", str(out)],
            check=False,
        )
        if out.exists() and out.stat().st_size > 0:
            frames.append(str(out))
    return frames


def transcribe(video_path):
    groq_key = os.environ.get("GROQ_API_KEY")
    openai_key = os.environ.get("OPENAI_API_KEY")
    if groq_key:
        return _whisper_call(
            video_path,
            "https://api.groq.com/openai/v1/audio/transcriptions",
            groq_key,
            "whisper-large-v3",
        )
    if openai_key:
        return _whisper_call(
            video_path,
            "https://api.openai.com/v1/audio/transcriptions",
            openai_key,
            "whisper-1",
        )
    raise RuntimeError("Set GROQ_API_KEY or OPENAI_API_KEY for transcription.")


def _whisper_call(video_path, url, api_key, model):
    import requests  # local import so --skip-transcribe works without requests installed
    with open(video_path, "rb") as f:
        r = requests.post(
            url,
            headers={"Authorization": f"Bearer {api_key}"},
            files={"file": (Path(video_path).name, f, "video/mp4")},
            data={"model": model, "response_format": "json"},
            timeout=300,
        )
    r.raise_for_status()
    return r.json().get("text", "")


def _num(value):
    if value is None:
        return 0.0
    try:
        return float(str(value).replace(",", ""))
    except ValueError:
        return 0.0


def compute_metrics(perf):
    impressions = _num(perf.get("impressions"))
    views_2s = _num(perf.get("views_2s"))
    views_3s = _num(perf.get("views_3s"))
    views_6s = _num(perf.get("views_6s"))
    views_25 = _num(perf.get("views_25"))
    views_50 = _num(perf.get("views_50"))
    views_75 = _num(perf.get("views_75"))
    views_100 = _num(perf.get("views_100"))

    m = {}
    if impressions > 0:
        if views_2s: m["hook_rate_2s"] = views_2s / impressions
        if views_3s: m["hook_rate_3s"] = views_3s / impressions
        if views_6s: m["hook_rate_6s"] = views_6s / impressions

    # Retention is conventionally measured against the start-of-play base
    # (2s or 3s view), not impressions, so the curve sums to <=1.
    base = views_2s or views_3s or views_6s or impressions
    if base > 0:
        if views_25:  m["retention_25"]  = views_25  / base
        if views_50:  m["retention_50"]  = views_50  / base
        if views_75:  m["retention_75"]  = views_75  / base
        if views_100: m["retention_100"] = views_100 / base
    return m


def median(values):
    s = sorted(values)
    if not s:
        return None
    mid = len(s) // 2
    if len(s) % 2:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inbox", default="inbox")
    p.add_argument("--skip-transcribe", action="store_true")
    p.add_argument("--skip-frames", action="store_true")
    args = p.parse_args()

    inbox = Path(args.inbox)
    videos_dir = inbox / "videos"
    csv_path = inbox / "performance.csv"
    output_dir = inbox / "output"
    per_video_dir = output_dir / "per-video"
    frames_dir = output_dir / "frames"

    if not csv_path.exists():
        sys.exit(f"Missing {csv_path}")
    if not videos_dir.exists():
        sys.exit(f"Missing {videos_dir}")
    per_video_dir.mkdir(parents=True, exist_ok=True)

    perf, _col_map = load_performance(csv_path)

    results = []
    video_files = sorted(
        p for p in videos_dir.iterdir() if p.suffix.lower() in VIDEO_EXTS
    )

    for video in video_files:
        ad_id = parse_ad_id(video.name)
        if not ad_id:
            print(f"[skip] {video.name}: filename must start with the ad_id",
                  file=sys.stderr)
            continue
        perf_row = perf.get(ad_id)
        if perf_row is None:
            print(f"[warn] {video.name}: no CSV row for ad_id={ad_id}",
                  file=sys.stderr)

        record = {
            "ad_id": ad_id,
            "video": str(video),
            "performance": perf_row or {},
            "metrics": compute_metrics(perf_row) if perf_row else {},
        }

        if not args.skip_transcribe:
            try:
                record["transcript"] = transcribe(video)
            except Exception as e:
                record["transcript_error"] = str(e)

        if not args.skip_frames:
            record["frames"] = extract_frames(video, frames_dir / ad_id)

        (per_video_dir / f"{ad_id}.json").write_text(json.dumps(record, indent=2))
        results.append(record)
        print(f"[done] {ad_id}", file=sys.stderr)

    medians = {}
    for key in ("hook_rate_2s", "hook_rate_3s", "hook_rate_6s",
                "retention_25", "retention_50", "retention_75", "retention_100"):
        vals = [r["metrics"][key] for r in results if key in r["metrics"]]
        medians[key] = median(vals)

    (output_dir / "aggregate.json").write_text(json.dumps({
        "n_videos": len(results),
        "medians": medians,
    }, indent=2))
    print(json.dumps({"n_videos": len(results), "medians": medians}))


if __name__ == "__main__":
    main()
