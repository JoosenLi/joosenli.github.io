#!/usr/bin/env python3
"""Add one photo to a homepage photo wall: resize, strip metadata, number, list.

Usage: add_photo.py WALL "Label" "Location" PHOTO [--cover]
"""
import argparse
import re
from pathlib import Path

from PIL import Image, ImageOps

try:  # iPhone .heic files; optional
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "_data" / "galleries.yml"


def save(image, path, size, quality):
    copy = image.copy()
    copy.thumbnail((size, size))
    path.parent.mkdir(parents=True, exist_ok=True)
    copy.save(path, quality=quality, optimize=True, progressive=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wall", choices=["lens", "travel", "kitchen", "run"])
    parser.add_argument("label")
    parser.add_argument("location")
    parser.add_argument("photo", type=Path)
    parser.add_argument("--cover", action="store_true", help="also use as a Life Dashboard background")
    args = parser.parse_args()
    if '"' in args.label + args.location:
        parser.error('label and location cannot contain a double quote')

    # Pixels only: a fresh image carries no EXIF, so no GPS position is published.
    source = ImageOps.exif_transpose(Image.open(args.photo)).convert("RGB")
    image = Image.new("RGB", source.size)
    image.paste(source)

    folder = ROOT / "images" / "galleries" / args.wall
    numbers = [int(m[1]) for f in folder.glob("*.jpg") if (m := re.fullmatch(args.wall + r"-(\d+)", f.stem))]
    name = f"{args.wall}-{max(numbers, default=0) + 1:02d}.jpg"

    # The wall's block runs to the next top-level key; its last line is its last photo.
    text = DATA.read_text(encoding="utf-8")
    block = re.search(rf"^{args.wall}:\n(?:[ ].*\n)+", text, re.M)
    cover = ", cover: true" if args.cover else ""
    line = (f'    - {{ file: "/images/galleries/{args.wall}/{name}", label: "{args.label}", '
            f'location: "{args.location}"{cover} }}\n')

    save(image, folder / name, 1600, 84)
    if args.cover:
        save(image, folder.parent / "covers" / name, 960, 76)
    DATA.write_text(text[:block.end()] + line + text[block.end():], encoding="utf-8")
    print(f"{folder / name} ({(folder / name).stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
