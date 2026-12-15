"""Make small WebP copies of the gallery images so the page loads fast.

For every art/, photos/ and design/ image it writes two files into a t/ folder
next to it: NAME-400.webp and NAME-800.webp (400 and 800 px wide, never wider
than the original). The galleries show these; the lightbox still opens the
full original. Only missing or out-of-date thumbnails are made, so it is safe
to run again after adding pictures:

    python3 scripts/make_thumbs.py
"""
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = ["art", "photos", "design"]
WIDTHS = [400, 800]
EXTS = {".jpg", ".jpeg", ".png"}


def main():
    made = 0
    for folder in FOLDERS:
        src_dir = ROOT / folder
        if not src_dir.is_dir():
            continue
        out_dir = src_dir / "t"
        out_dir.mkdir(exist_ok=True)
        for src in sorted(src_dir.iterdir()):
            if src.suffix.lower() not in EXTS:
                continue
            for w in WIDTHS:
                out = out_dir / f"{src.stem}-{w}.webp"
                if out.exists() and out.stat().st_mtime >= src.stat().st_mtime:
                    continue
                with Image.open(src) as im:
                    im = ImageOps.exif_transpose(im).convert("RGB")
                    if im.width > w:
                        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                    im.save(out, "WEBP", quality=78, method=6)
                made += 1
    print(f"made {made} thumbnails")


if __name__ == "__main__":
    main()
