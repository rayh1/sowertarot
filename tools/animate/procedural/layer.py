#!/usr/bin/env python3
"""Layer several code-route effects into one clip: each effect is rendered on its own with --save-raw,
then every frame becomes the art plus each effect's change from the art, in the order given.

  layer.py --art ../batch/the-midden/art.png --title "The Midden" --out the-midden_code_v1 \
           --layers raw_sway raw_peck raw_steam

Each layer folder holds unframed frames f0000.png... over the same art (sway.py, peck.py,
drifting_fog.py, flicker.py and flow_strokes.py write them with --save-raw;
all render 96 frames by default). Where effects do not overlap the result is exact; where they do,
their changes add up (steam over a moving element lightens it). Put effects that move drawn
pixels (sway, peck) first. The card is framed once, so the paper texture does not flicker.
"""

import argparse
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

SKILL = os.path.normpath(
    os.path.join(
        os.path.dirname(os.path.realpath(__file__)),
        "../../../skills/tarot-card-generator/scripts",
    )
)
sys.path.insert(0, SKILL)
from animate_compose import FRAME_FLAGS
from frame_card import cover_resize


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--art", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument(
        "--layers", nargs="+", required=True, help="folders of f0000.png..."
    )
    ap.add_argument("--fps", type=int, default=24)
    a = ap.parse_args()

    art = Image.open(a.art).convert("RGB")
    W, H = art.size
    px = np.array(art).astype(float)
    counts = {
        d: len([n for n in os.listdir(d) if n.startswith("f") and n.endswith(".png")])
        for d in a.layers
    }
    if len(set(counts.values())) != 1:
        sys.exit(f"layers differ in frame count: {counts}")
    T = counts[a.layers[0]]

    work = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(a.out)) or ".")
    static = os.path.join(work, "static.png")
    subprocess.run(
        [
            sys.executable,
            f"{SKILL}/frame_card.py",
            "--art",
            a.art,
            "--title",
            a.title,
            "--out",
            static,
            *FRAME_FLAGS,
        ],
        check=True,
    )
    card = Image.open(static).convert("RGB")
    margin = round(W * 0.020)
    border = max(2, round(W * 0.008))
    banner_h = round(H * 0.085)
    il, it, ir, ib = (
        margin + border,
        margin + border,
        W - margin - border,
        H - margin - border,
    )
    banner_top = ib - banner_h

    for f in range(T):
        out = px.copy()
        for d in a.layers:
            raw = np.array(
                Image.open(os.path.join(d, f"f{f:04d}.png")).convert("RGB")
            ).astype(float)
            if raw.shape != px.shape:
                sys.exit(f"{d}/f{f:04d}.png is not the art's size")
            out += raw - px
        frame = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
        interior = cover_resize(frame, ir - il, ib - it).crop(
            (0, 0, ir - il, banner_top - it)
        )
        o = card.copy()
        o.paste(interior, (il, it))
        o.save(os.path.join(work, f"f{f:04d}.png"))
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-framerate",
            str(a.fps),
            "-i",
            os.path.join(work, "f%04d.png"),
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-crf",
            "16",
            "-movflags",
            "+faststart",
            a.out + ".mp4",
        ],
        check=True,
    )
    print(a.out + ".mp4", T, "frames; work dir", work)


if __name__ == "__main__":
    main()
