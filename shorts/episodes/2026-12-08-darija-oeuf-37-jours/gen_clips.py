#!/usr/bin/env python3
"""Cuts every shot of the darija egg video into assets/clips/sN.mp4 (1080x1920, 30 fps) from the shot list in shotlist.py."""
import json, os, subprocess, sys
from PIL import Image

EP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, EP)
from shotlist import SHOTS  # noqa: E402

TMP = "/tmp/claude-0/-home-user/scratchpad/darija_crops"
os.makedirs(TMP, exist_ok=True)
os.makedirs(os.path.join(EP, "assets/clips"), exist_ok=True)
only = set(sys.argv[1:])


def zoom(n, mode):
    return ("min(1.0+0.14*on/%d,1.14)" % n) if mode == "in" else ("max(1.14-0.14*on/%d,1.0)" % n)


for k, s in enumerate(SHOTS, 1):
    sid = f"s{k}"
    if only and sid not in only:
        continue
    dur = round(s["t1"] - s["t0"] + 0.35, 2)
    n = int(dur * 30)
    out = os.path.join(EP, f"assets/clips/{sid}.mp4")
    m = s["media"]
    if m[0] == "p":
        _, pid, fx, fy, mode = m
        im = Image.open(os.path.join(EP, f"assets/stock/pixabay-photo-{pid}.jpg")).convert("RGB")
        W, H = im.size
        ww = min(W, H * 9 / 16)
        hh = ww * 16 / 9
        if hh > H:
            hh = H
            ww = hh * 9 / 16
        x0 = min(max(fx * (W - ww), 0), W - ww)
        y0 = min(max(fy * (H - hh), 0), H - hh)
        im.crop((int(x0), int(y0), int(x0 + ww), int(y0 + hh))).resize((2160, 3840), Image.LANCZOS).save(f"{TMP}/{sid}.jpg", quality=95)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{TMP}/{sid}.jpg", "-vf",
                        f"zoompan=z='{zoom(n, mode)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30", "-t", str(dur),
                        "-an", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", out], check=True)
    else:
        _, vid, ss, fx = m
        vf = f"crop=ih*9/16:ih:(iw-ih*9/16)*{fx}:0,scale=1080:1920,fps=30"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur), "-i",
                        os.path.join(EP, f"assets/stock/pixabay-video-{vid}.mp4"), "-vf", vf, "-an", "-c:v", "libx264", "-crf", "14",
                        "-pix_fmt", "yuv420p", out], check=True)
print("clips:", len(SHOTS))
