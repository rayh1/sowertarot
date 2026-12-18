"""Masks for The Midden clip (2026-12-18): the two hens (card_the-midden_hen_back.png, card_the-midden_hen_front.png),
the seedling on the heap (card_the-midden_seedling.png) and what the seedling's sway must not smear
(card_the-midden_still.png: both hens). Colour threshold plus connected component inside a box per element.
Run in tools/animate/procedural."""

import numpy as np
from PIL import Image
from scipy import ndimage as nd

art = Image.open("../batch/the-midden/art.png").convert("RGB")
a = np.array(art).astype(float)
R, G, B = a[..., 0], a[..., 1], a[..., 2]
H, W = R.shape


def box(x0, y0, x1, y1):
    m = np.zeros((H, W), bool)
    m[y0:y1, x0:x1] = True
    return m


def largest(m):
    lab, n = nd.label(m)
    if n == 0:
        return m
    sizes = nd.sum(m, lab, range(1, n + 1))
    return lab == (1 + int(np.argmax(sizes)))


def save(m, name, blur=1.5):
    im = Image.fromarray((m * 255).astype(np.uint8))
    if blur:
        from PIL import ImageFilter

        im = im.filter(ImageFilter.GaussianBlur(blur))
    im.save(name)


# Hens: orange and red feathers, black ink outline.
feather = (R > 150) & (G > 50) & (G < 190) & (B < 110) & (R - B > 90) & (R - G > 45)
comb = (R > 170) & (G < 80) & (B < 80)
hen_px = feather | comb  # legs stay put: the hens tilt from the hip


def hen(bx, close=5, grow=4):
    m = hen_px & bx
    m = nd.binary_closing(m, iterations=close)
    m = largest(m)
    m = nd.binary_fill_holes(m)
    return nd.binary_dilation(m, iterations=grow) & bx


hen_back = hen(box(860, 1085, 1024, 1285)) | box(
    984, 1128, 1009, 1172
)  # black face, not caught by colour
hen_front = hen(box(675, 1305, 905, 1545))
save(hen_back, "card_the-midden_hen_back.png")
save(hen_front, "card_the-midden_hen_front.png")

# Seedling: light green leaves and stem on the dark heap, above the front hen.
green = (G > 110) & (G > R + 10) & (G > B + 40)
sbox = box(650, 960, 900, 1350)
seed = nd.binary_closing(green & sbox, iterations=2)
lab, n = nd.label(seed)
sizes = nd.sum(seed, lab, range(1, n + 1))
seed = np.isin(lab, 1 + np.nonzero(sizes > 60)[0])
seed = (
    nd.binary_dilation(seed, iterations=3)
    & sbox
    & ~nd.binary_dilation(hen_front, iterations=2)
)
save(seed, "card_the-midden_seedling.png")
save(hen_back | hen_front, "card_the-midden_still.png", blur=0)

ov = a.copy()
for m, c in (
    (hen_back, (255, 0, 255)),
    (hen_front, (255, 0, 255)),
    (seed, (0, 200, 255)),
):
    ov[m] = ov[m] * 0.45 + np.array(c) * 0.55
Image.fromarray(ov.astype(np.uint8)).crop((560, 900, 1024, 1560)).save(
    "../batch/the-midden/masks_overlay.png"
)
print("hens", hen_back.sum(), hen_front.sum(), "seedling", seed.sum())
