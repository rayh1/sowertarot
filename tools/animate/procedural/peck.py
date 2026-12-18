#!/usr/bin/env python3
"""Animate birds pecking on a card in code: each masked bird tilts forward about its hip in quick dips.

  peck.py --art ../batch/the-midden/art.png --title "The Midden" --out midden_peck_v1 \
          --hen "card_the-midden_hen_front.png;810,1495;12;0.1" \
          --hen "card_the-midden_hen_back.png;945,1250;-12;0.55"

Each --hen is MASK;X,Y;DEG;PHASE: the bird's mask (white = the part that tilts; leave the legs out),
the pivot (its hip), the deepest tilt in degrees (positive turns the top of the bird anticlockwise,
so a bird facing left dips its head; a bird facing right takes a negative angle) and where in the
clip its first peck starts (0-1). Every bird pecks --pecks times per clip, spaced unevenly but fixed,
so the loop is seamless. A peck is a quick dip, a short hold at the ground and a slower rise; between
pecks the bird breathes with a small bob. The background behind the bird's resting outline is filled
once (--fill; by default each row reflects the texture just outside the bird), and the tilted bird is pasted over it with its soft mask.
"""

import argparse
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image
from scipy import ndimage as nd

SKILL = os.path.normpath(
    os.path.join(
        os.path.dirname(os.path.realpath(__file__)),
        "../../../skills/tarot-card-generator/scripts",
    )
)
sys.path.insert(0, SKILL)
from animate_compose import FRAME_FLAGS
from frame_card import cover_resize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flicker import diffuse_fill
from sway import row_fill, side_copy_fill


def mirror_fill(img, holes):
    """Fill each bird's span in every row by reflecting the pixels just outside it: the left half from
    the left edge, the right half from the right edge, so the texture runs on across the edge without a
    seam. `holes` is one mask per bird; a source pixel inside any hole is taken from the other side."""
    out = img.copy()
    W = img.shape[1]
    anyhole = np.any(holes, 0)
    for hole in holes:
        for y in np.nonzero(hole.any(1))[0]:
            xs = np.nonzero(hole[y])[0]
            x0, x1 = (
                xs[0],
                xs[-1],
            )  # the whole span, so thin edge runs never copy the bird
            mid = (x0 + x1) / 2
            for x in range(x0, x1 + 1):
                left = 2 * x0 - 1 - x
                right = 2 * x1 + 1 - x
                srcs = (left, right) if x <= mid else (right, left)
                for sx in srcs:
                    if 0 <= sx < W and not anyhole[y, sx]:
                        out[y, x] = img[y, sx]
                        break
    return out


def peck_curve(t, starts, down, hold, up):
    """Tilt share 0..1 at clip time t (0-1) for pecks starting at `starts`; durations in clip fractions."""
    v = 0.0
    for s in starts:
        d = (t - s) % 1.0
        if d < down:
            v = max(v, 0.5 - 0.5 * np.cos(np.pi * d / down))
        elif d < down + hold:
            v = max(v, 1.0)
        elif d < down + hold + up:
            v = max(v, 0.5 + 0.5 * np.cos(np.pi * (d - down - hold) / up))
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--art", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument(
        "--hen", action="append", required=True, help="MASK;X,Y;DEG;PHASE (repeat)"
    )
    ap.add_argument("--frames", type=int, default=96)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--pecks", type=int, default=3, help="pecks per bird per clip")
    ap.add_argument(
        "--down", type=float, default=4, help="frames for the dip to the ground"
    )
    ap.add_argument("--hold", type=float, default=3, help="frames held at the ground")
    ap.add_argument("--up", type=float, default=7, help="frames for the rise")
    ap.add_argument(
        "--bob", type=float, default=1.2, help="degrees of breathing bob between pecks"
    )
    ap.add_argument(
        "--fill",
        choices=("mirror", "copy", "rows", "diffuse"),
        default="mirror",
        help="fill behind the birds: reflect the texture just outside each row's span (no seam), "
        "copy the strip beside it, interpolate along rows, or diffusion (blurs)",
    )
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument(
        "--save-raw",
        help="also write the unframed frames (f0000.png...) to this folder, to layer with other effects (layer.py)",
    )
    a = ap.parse_args()
    T = a.frames
    rng = np.random.default_rng(a.seed)

    art = Image.open(a.art).convert("RGB")
    W, H = art.size
    px = np.array(art).astype(float)

    hens = []
    holes = []
    for spec in a.hen:
        mpath, piv, deg, phase = spec.split(";")
        m = Image.open(mpath).convert("L")
        if m.size != (W, H):
            sys.exit(f"{mpath}: mask is {m.size}, art is {(W, H)}")
        soft = np.array(m).astype(float) / 255.0
        holes.append(nd.binary_dilation(soft > 0.05, iterations=2))
        jit = rng.uniform(-0.25, 0.25, a.pecks) / a.pecks  # uneven spacing
        jit[0] = 0.0
        starts = (float(phase) + np.arange(a.pecks) / a.pecks + jit) % 1.0
        x, y = (float(v) for v in piv.split(","))
        rgba = np.dstack([px, soft * 255]).astype(np.uint8)
        hens.append(
            {
                "layer": Image.fromarray(rgba, "RGBA"),
                "pivot": (x, y),
                "deg": float(deg),
                "starts": starts,
                "bob_phase": rng.uniform(0, 2 * np.pi),
            }
        )
    hole = np.any(holes, 0)
    if a.fill == "mirror":
        bg = mirror_fill(px, holes)
    else:
        bg = {"copy": side_copy_fill, "rows": row_fill, "diffuse": diffuse_fill}[
            a.fill
        ](px, hole)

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
        t = f / T
        frame = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
        for h in hens:
            v = peck_curve(t, h["starts"], a.down / T, a.hold / T, a.up / T)
            sign = 1 if h["deg"] >= 0 else -1
            bob = (
                sign * a.bob * (0.5 + 0.5 * np.sin(2 * np.pi * 2 * t + h["bob_phase"]))
            )
            ang = h["deg"] * v + bob * (1 - v)
            rot = h["layer"].rotate(
                ang, resample=Image.BICUBIC, center=h["pivot"], expand=False
            )
            frame.alpha_composite(rot)
        frame = frame.convert("RGB")
        if a.save_raw:
            os.makedirs(a.save_raw, exist_ok=True)
            frame.save(os.path.join(a.save_raw, f"f{f:04d}.png"))
        interior = cover_resize(frame, ir - il, ib - it).crop(
            (0, 0, ir - il, banner_top - it)
        )
        o = card.copy()
        o.paste(interior, (il, it))
        o.save(os.path.join(work, f"f{f:04d}.png"))
    pat = os.path.join(work, "f%04d.png")
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-framerate",
            str(a.fps),
            "-i",
            pat,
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
