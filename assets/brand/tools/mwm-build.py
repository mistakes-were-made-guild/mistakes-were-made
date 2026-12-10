# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow>=11", "numpy>=2", "scipy>=1.14"]
# ///
"""Builds the Mistakes Were Made brand assets from the two masters in assets/brand.

From the repo root:

    uv run assets/brand/tools/mwm-build.py                 # derive everything from the masters
    uv run assets/brand/tools/mwm-build.py --clean EMBLEM.png LOGO.png   # re-make the masters first

`--clean` takes the generator's original PNGs. Their "transparent" background carries faint
speckle (alpha 1-60 noise); cleaning keeps the one connected piece of artwork plus its
anti-aliased edge and zeroes the rest, then bleeds the outline color into the edge pixels so
nothing halos on a dark background.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parents[3]
BRAND = ROOT / "assets" / "brand"
PUBLIC = ROOT / "apps" / "web" / "public"

# Palette (assets/brand/mwm-brand.md).
INK = (10, 10, 12)
CANVAS = (20, 17, 13)  # warm near-black behind the art
CANVAS_GLOW = (42, 33, 22)  # centre of the vignette
CANVAS_EDGE = (11, 9, 7)

# The skull without the arrow tips, in emblem-master pixels: the crop for the small icons.
SKULL_CENTER = (990, 995)
SKULL_SIDE = 1580


def clean(src: Path, dst: Path) -> None:
    rgba = np.array(Image.open(src).convert("RGBA"))
    alpha = rgba[..., 3]
    labels, count = ndi.label(alpha >= 128, structure=np.ones((3, 3)))
    sizes = ndi.sum(np.ones_like(alpha), labels, range(1, count + 1))
    art = labels == (int(np.argmax(sizes)) + 1)
    keep = ndi.binary_dilation(art, iterations=3)
    new_alpha = np.where(keep, alpha, 0).astype(np.uint8)
    # Edge pixels take the color of the nearest fully opaque pixel (the cream outline).
    opaque = new_alpha == 255
    _, (iy, ix) = ndi.distance_transform_edt(~opaque, return_indices=True)
    rgb = rgba[..., :3][iy, ix]
    rgb[new_alpha == 0] = 0
    out = np.dstack([rgb, new_alpha])
    Image.fromarray(out, "RGBA").save(dst, optimize=True)
    removed = int(((alpha > 0) & (new_alpha == 0)).sum())
    print(f"cleaned {src.name} -> {dst.name}: {count} piece(s), {removed} speckle pixels removed")


def resize(im: Image.Image, size: tuple[int, int]) -> Image.Image:
    """Lanczos on premultiplied alpha, so transparent pixels never tint the edge."""
    return im.convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")


def fit(im: Image.Image, box: tuple[int, int]) -> Image.Image:
    scale = min(box[0] / im.width, box[1] / im.height)
    return resize(im, (round(im.width * scale), round(im.height * scale)))


def trimmed(im: Image.Image) -> Image.Image:
    return im.crop(im.getbbox())


def backdrop(size: tuple[int, int], center: tuple[float, float] = (0.5, 0.5), grain: float = 0.5) -> Image.Image:
    """The dark canvas: a warm vignette. The grain is dither, so the gradient does not band."""
    w, h = size
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.hypot((x - w * center[0]) / (w * 0.62), (y - h * center[1]) / (h * 0.62))
    t = np.clip(d, 0, 1)[..., None] ** 1.4
    glow, edge = np.array(CANVAS_GLOW, np.float32), np.array(CANVAS_EDGE, np.float32)
    rgb = glow * (1 - t) + edge * t
    noise = np.random.default_rng(7).normal(0, grain, (h, w, 1)).astype(np.float32)
    rgb = np.clip(rgb + noise, 0, 255).round().astype(np.uint8)
    return Image.fromarray(rgb, "RGB").convert("RGBA")


def place(bg: Image.Image, art: Image.Image, center: tuple[float, float] = (0.5, 0.5)) -> Image.Image:
    out = bg.copy()
    out.alpha_composite(art, (round(bg.width * center[0] - art.width / 2), round(bg.height * center[1] - art.height / 2)))
    return out


def square(im: Image.Image, pad: float) -> Image.Image:
    art = trimmed(im)
    side = round(max(art.size) * (1 + 2 * pad))
    out = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    out.alpha_composite(art, ((side - art.width) // 2, (side - art.height) // 2))
    return out


def tile_icon(emblem: Image.Image, size: int) -> Image.Image:
    """Small sizes: the skull alone on a rounded dark tile. The arrows and ears run off it."""
    ss = 8
    big = size * ss
    half = SKULL_SIDE // 2
    crop = emblem.crop((SKULL_CENTER[0] - half, SKULL_CENTER[1] - half, SKULL_CENTER[0] + half, SKULL_CENTER[1] + half))
    face = Image.new("RGBA", (big, big), CANVAS + (255,))
    face.alpha_composite(resize(crop, (big, big)))
    mask = Image.new("L", (big, big), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, big - 1, big - 1], radius=round(big * 0.2), fill=255)
    out = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    out.paste(face, (0, 0), mask)
    out = resize(out, (size, size))
    r, g, b, a = out.split()
    rgb = Image.merge("RGB", (r, g, b)).filter(ImageFilter.UnsharpMask(radius=0.6, percent=40, threshold=0))
    return Image.merge("RGBA", (*rgb.split(), a))


def bounding_circle(im: Image.Image) -> tuple[float, float, float]:
    """The circle around the opaque art, centred on its bounding box: (cx, cy, radius)."""
    ys, xs = np.nonzero(np.array(im)[..., 3] > 32)
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    return float(cx), float(cy), float(np.sqrt(((xs - cx) ** 2 + (ys - cy) ** 2).max()))


def save_png(im: Image.Image, path: Path, colors: int = 0) -> None:
    if colors:  # flat sticker art: a palette PNG is a fraction of the size and looks the same
        im = im.quantize(colors, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    im.save(path, optimize=True)
    print(f"{path.relative_to(ROOT).as_posix():44} {im.width}x{im.height}  {path.stat().st_size / 1024:.0f} KB")


def main() -> None:
    args = sys.argv[1:]
    if args[:1] == ["--clean"]:
        clean(Path(args[1]), BRAND / "mwm-emblem.png")
        clean(Path(args[2]), BRAND / "mwm-logo.png")

    emblem = Image.open(BRAND / "mwm-emblem.png").convert("RGBA")
    logo = Image.open(BRAND / "mwm-logo.png").convert("RGBA")

    # Wordmark for the web: trimmed, 1200 wide.
    web = fit(trimmed(logo), (1200, 1200))
    path = BRAND / "mwm-logo.webp"
    web.save(path, "WEBP", quality=90, alpha_quality=100, method=6)
    print(f"{path.relative_to(ROOT).as_posix():44} {web.width}x{web.height}  {path.stat().st_size / 1024:.0f} KB")

    # Website icons. 32 and 64 are the skull on a tile; the larger ones are the whole sticker.
    for size in (32, 64):
        save_png(tile_icon(emblem, size), PUBLIC / f"icon-{size}.png")
    whole = square(emblem, 0.02)
    for size in (192, 512):
        save_png(resize(whole, (size, size)), PUBLIC / f"icon-{size}.png", colors=256)
    touch = place(backdrop((180, 180), grain=0), fit(trimmed(emblem), (156, 156)))
    save_png(touch.convert("RGB"), PUBLIC / "apple-touch-icon.png")

    # Link-preview card.
    og = place(backdrop((1200, 630), grain=1.2), fit(trimmed(logo), (1040, 550)))
    path = PUBLIC / "og-image.jpg"
    og.convert("RGB").save(path, "JPEG", quality=88, optimize=True, progressive=True, subsampling=0)
    print(f"{path.relative_to(ROOT).as_posix():44} 1200x630  {path.stat().st_size / 1024:.0f} KB")

    # Patch, the Discord bot: the whole emblem inside the circular crop (radius 512).
    cx, cy, radius = bounding_circle(emblem)
    scale = (512 * 0.96) / radius
    art = resize(emblem, (round(emblem.width * scale), round(emblem.height * scale)))
    avatar = backdrop((1024, 1024))
    avatar.alpha_composite(art, (round(512 - cx * scale), round(512 - cy * scale)))
    save_png(avatar.convert("RGB"), BRAND / "mwm-patch-avatar.png")

    # Discord app banner. The avatar overlaps the lower left in profiles, so the wordmark sits
    # right of centre.
    banner = place(backdrop((680, 240), center=(0.56, 0.5)), fit(trimmed(logo), (430, 216)), (0.56, 0.5))
    save_png(banner.convert("RGB"), BRAND / "mwm-discord-banner.png")


if __name__ == "__main__":
    main()
