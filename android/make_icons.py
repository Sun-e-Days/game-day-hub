#!/usr/bin/env python3
"""Build launcher icons at the usual Android densities from the source mark."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "art" / "game-day-tracker-icon.png"
RES = ROOT / "app" / "src" / "main" / "res"

LAUNCHER = {
    "mdpi": 48,
    "hdpi": 72,
    "xhdpi": 96,
    "xxhdpi": 144,
    "xxxhdpi": 192,
}
ADAPTIVE = {
    "mdpi": 108,
    "hdpi": 162,
    "xhdpi": 216,
    "xxhdpi": 324,
    "xxxhdpi": 432,
}
PLAY = 512
BG = (5, 6, 10, 255)


def content_mask(im: Image.Image) -> Image.Image:
    rgb = im.convert("RGB")
    mask = Image.new("L", rgb.size, 0)
    src = rgb.load()
    dst = mask.load()
    w, h = rgb.size
    for y in range(h):
        for x in range(w):
            r, g, b = src[x, y]
            if r + g + b > 36:
                dst[x, y] = 255
    return mask.filter(ImageFilter.MaxFilter(3))


def extract_mark(im: Image.Image) -> Image.Image:
    rgba = im.convert("RGBA")
    mask = content_mask(im)
    plate = Image.new("RGBA", rgba.size, BG)
    composed = Image.composite(rgba, plate, mask)
    out = Image.new("RGBA", rgba.size, (0, 0, 0, 0))
    out.paste(composed, mask=mask)
    bbox = mask.getbbox()
    if not bbox:
        raise SystemExit("Icon source has no visible mark")
    pad = 8
    left = max(0, bbox[0] - pad)
    top = max(0, bbox[1] - pad)
    right = min(im.size[0], bbox[2] + pad)
    bottom = min(im.size[1], bbox[3] + pad)
    return out.crop((left, top, right, bottom))


def fit_mark(mark: Image.Image, canvas: int, fill: float) -> Image.Image:
    layer = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    target = max(1, int(canvas * fill))
    fitted = ImageOps.contain(mark, (target, target), Image.Resampling.LANCZOS)
    x = (canvas - fitted.size[0]) // 2
    y = (canvas - fitted.size[1]) // 2
    layer.paste(fitted, (x, y), fitted)
    return layer


def round_legacy(square: Image.Image) -> Image.Image:
    size = square.size[0]
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(square, mask=mask)
    return out


def monochrome_from(layer: Image.Image) -> Image.Image:
    gray = layer.convert("L")
    alpha = layer.getchannel("A")
    combined = Image.new("L", layer.size, 0)
    gpx = gray.load()
    apx = alpha.load()
    cpx = combined.load()
    w, h = layer.size
    for y in range(h):
        for x in range(w):
            cpx[x, y] = (gpx[x, y] * apx[x, y]) // 255
    mono = Image.new("RGBA", layer.size, (255, 255, 255, 255))
    mono.putalpha(combined)
    return mono


def save_png(im: Image.Image, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, "PNG")


def main() -> None:
    source = Image.open(SOURCE).convert("RGBA")
    mark = extract_mark(source)

    legacy_master = source.convert("RGB").resize((1024, 1024), Image.Resampling.LANCZOS)
    play = legacy_master.resize((PLAY, PLAY), Image.Resampling.LANCZOS)
    save_png(play, ROOT / "art" / "ic_launcher_play.png")

    for density, size in LAUNCHER.items():
        icon = legacy_master.resize((size, size), Image.Resampling.LANCZOS).convert("RGBA")
        folder = RES / f"mipmap-{density}"
        save_png(icon, folder / "ic_launcher.png")
        save_png(round_legacy(icon), folder / "ic_launcher_round.png")

    for density, size in ADAPTIVE.items():
        folder = RES / f"mipmap-{density}"
        background = Image.new("RGBA", (size, size), BG)
        foreground = fit_mark(mark, size, 0.62)
        save_png(background, folder / "ic_launcher_background.png")
        save_png(foreground, folder / "ic_launcher_foreground.png")
        save_png(monochrome_from(foreground), folder / "ic_launcher_monochrome.png")

    print("Wrote launcher icons for", ", ".join(LAUNCHER))


if __name__ == "__main__":
    main()
