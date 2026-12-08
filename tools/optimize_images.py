"""Make fast WebP copies of every photo in caas-boutique-vercel/images.

For each images/<name>.jpg it writes:
  images/opt/<name>-s.webp   small version (phones)
  images/opt/<name>-l.webp   large version (laptops, lightbox)

Run after adding new photos:  python3 tools/optimize_images.py
Already-converted photos are skipped unless the JPEG is newer.
"""
import glob
import os
import sys

from PIL import Image, ImageOps

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "caas-boutique-vercel", "images")
OUT = os.path.join(ROOT, "opt")
# Hero banners fill the whole screen, so they get bigger versions.
SIZES = {"hero": (None, 2000)}  # phones use the -m crop instead of -s
DEFAULT = (800, 1200)
QUALITY = 78


def widths_for(name):
    return SIZES["hero"] if name.startswith("hero") else DEFAULT


# Phones show the hero as a tall crop. Value = horizontal focus (0-1), matching
# --pos-m on each slide in index.html. Writes images/opt/<name>-m.webp.
HERO_PHONE_FOCUS = {"hero": 0.38, "hero-2": 0.15, "hero-3": 0.43, "hero-4": 0.68}


def phone_crop(src, name):
    dst = os.path.join(OUT, f"{name}-m.webp")
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        cw = min(im.width, round(im.height * 0.9))  # covers phones and small tablets
        left = round(HERO_PHONE_FOCUS[name] * (im.width - cw))  # same view as object-position
        im = im.crop((left, 0, left + cw, im.height))
        if im.height > 1100:
            im = im.resize((round(im.width * 1100 / im.height), 1100), Image.LANCZOS)
        im.save(dst, "WEBP", quality=QUALITY, method=6)
    return os.path.getsize(dst)


def main():
    os.makedirs(OUT, exist_ok=True)
    before = after = 0
    for src in sorted(glob.glob(os.path.join(ROOT, "*.jpg"))):
        name = os.path.splitext(os.path.basename(src))[0]
        before += os.path.getsize(src)
        if name in HERO_PHONE_FOCUS:
            after += phone_crop(src, name)
        im = None
        for tag, w in zip(("s", "l"), widths_for(name)):
            if w is None:
                continue
            dst = os.path.join(OUT, f"{name}-{tag}.webp")
            if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
                if im is None:
                    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
                out = im.copy()
                if out.width > w:
                    out = out.resize((w, round(out.height * w / out.width)), Image.LANCZOS)
                out.save(dst, "WEBP", quality=QUALITY, method=6)
            after += os.path.getsize(dst)
    print(f"JPEG originals: {before // 1024} KB  ->  WebP (small + large): {after // 1024} KB")


if __name__ == "__main__":
    sys.exit(main())
