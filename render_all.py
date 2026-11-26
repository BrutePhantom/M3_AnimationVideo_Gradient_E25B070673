#!/usr/bin/env python3
"""
render_all.py - render the six scenes with Manim and join them into
video/gradient_animation.mp4 (1920x1080).

    python render_all.py              # final quality: 1080p, 30 fps
    python render_all.py --preview    # fast 480p, 15 fps check of everything
    python render_all.py --only 4     # (re)render just scene 4, then re-join
    python render_all.py --pace 1.1   # stretch the waits by 10 %
"""
import argparse
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
SCENES = [
    ("scene1_hook.py", "HookScene"),
    ("scene2_introduction.py", "IntroScene"),
    ("scene3_visual_intuition.py", "IntuitionScene"),
    ("scene4_worked_example.py", "WorkedExampleScene"),
    ("scene5_interpretation.py", "InterpretationScene"),
    ("scene6_summary.py", "SummaryScene"),
]


def duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true", help="fast low-quality render")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--pace", type=float, default=1.0)
    ap.add_argument("--only", type=int, help="render only this scene number (1-6)")
    args = ap.parse_args()

    res, fps = ("854,480", 15) if args.preview else ("1920,1080", args.fps)
    media = ROOT / ("media_preview" if args.preview else "media")
    env = dict(os.environ, M3_PACE=str(args.pace))
    todo = [args.only - 1] if args.only else range(len(SCENES))

    for i in todo:
        fname, cls = SCENES[i]
        cmd = [sys.executable, "-m", "manim", "-r", res, "--fps", str(fps),
               "--media_dir", str(media), str(ROOT / "src" / fname), cls]
        print("\n>>>", " ".join(cmd))
        subprocess.run(cmd, check=True, env=env)

    # collect the newest render of every scene
    clips = []
    for fname, cls in SCENES:
        hits = sorted((media / "videos" / pathlib.Path(fname).stem).glob(f"*/{cls}.mp4"),
                      key=lambda p: p.stat().st_mtime)
        if not hits:
            sys.exit(f"No render found for {cls}; render it first (without --only).")
        clips.append(hits[-1])

    total = 0.0
    print("\nScene lengths:")
    for (fname, cls), clip in zip(SCENES, clips):
        d = duration(clip)
        total += d
        print(f"  {cls:22s} {d:6.1f} s")
    print(f"  {'TOTAL':22s} {total:6.1f} s  ({int(total // 60)}:{int(total % 60):02d})")
    if total > 420:
        print("  WARNING: over the 7-minute limit! Trim the script or use --pace < 1.")

    out_dir = ROOT / "video"
    out_dir.mkdir(exist_ok=True)
    listing = out_dir / "clips.txt"
    listing.write_text("".join(f"file '{c.as_posix()}'\n" for c in clips))
    out = out_dir / ("gradient_preview.mp4" if args.preview else "gradient_animation.mp4")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(listing),
                    "-c", "copy", str(out)], check=True)
    listing.unlink()
    print(f"\nDone -> {out}")


if __name__ == "__main__":
    main()
