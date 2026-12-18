#!/usr/bin/env python3
"""The store's drawn pictures: each app's icon (`pages/<app>/icon.png`,
`icons.py`) and the front's banners (`front/<app>-ground.jpg` and
`-art.png`, `front.py`), which show the apps' screenshots: those are taken
first (`shots.py`). Run again after a change: python3 art/draw.py [icons|front]

They are kept small, for a phone reads them over a slow network: an icon
256 pixels a side (a phone shows it 228 at most, a computer's screen less),
and each in 256 colours chosen for it, which the eye does not tell from
the picture drawn.
"""
import sys
from pathlib import Path

from PIL import Image

import front
from chrome import drawn
from icons import GLYPHS, SIDE, icon

STORE = Path(__file__).resolve().parent.parent
# The side of an icon as it is kept.
KEPT = 256
# The screens each banner shows, the one behind first.
SHOWN = {"weather": ("en-2", "en-1"), "vault": ("en-4", "en-1"), "notes": ("en-3", "en-2"),
         "music": ("en-3", "en-2")}


def icons():
    for app in GLYPHS:
        folder = STORE / "pages" / app
        folder.mkdir(parents=True, exist_ok=True)
        picture = drawn(icon(app), SIDE, SIDE, 2).resize((KEPT, KEPT), Image.LANCZOS)
        small(picture).save(folder / "icon.png", optimize=True)


def banners():
    folder = STORE / "front"
    folder.mkdir(exist_ok=True)
    for app, names in SHOWN.items():
        ground = drawn(front.ground(app), *front.GROUND).convert("RGB")
        ground.save(folder / f"{app}-ground.jpg", quality=88, optimize=True)
        shots = [next((STORE / "pages" / app / "shots").glob(f"{name}.*")) for name in names]
        small(front.art(app, shots)).save(folder / f"{app}-art.png", optimize=True)


def small(picture):
    """`picture` in the 256 colours that show it best, its see-through
    edges too: a sixth of its bytes or less."""
    return picture.quantize(256, method=Image.Quantize.LIBIMAGEQUANT,
                            dither=Image.Dither.FLOYDSTEINBERG)


if __name__ == "__main__":
    asked = sys.argv[1:] or ["icons", "front"]
    if "icons" in asked:
        icons()
    if "front" in asked:
        banners()
