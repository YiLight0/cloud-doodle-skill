#!/usr/bin/env python3
"""Split a contact sheet into evenly sized reference panels."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Source contact-sheet image")
    parser.add_argument("--cols", type=int, required=True)
    parser.add_argument("--rows", type=int, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--prefix", default="reference")
    parser.add_argument(
        "--inset",
        type=int,
        default=0,
        help="Pixels removed from every side of each grid cell",
    )
    parser.add_argument("--quality", type=int, default=95)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.cols < 1 or args.rows < 1 or args.inset < 0:
        raise SystemExit("cols/rows must be positive and inset must be non-negative")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    with Image.open(args.input) as source:
        source = source.convert("RGB")
        width, height = source.size
        for row in range(args.rows):
            for col in range(args.cols):
                left = round(col * width / args.cols) + args.inset
                top = round(row * height / args.rows) + args.inset
                right = round((col + 1) * width / args.cols) - args.inset
                bottom = round((row + 1) * height / args.rows) - args.inset
                if right <= left or bottom <= top:
                    raise SystemExit("inset is too large for the selected grid")
                panel = source.crop((left, top, right, bottom))
                output = args.out_dir / f"{args.prefix}-r{row + 1:02d}-c{col + 1:02d}.jpg"
                panel.save(output, "JPEG", quality=args.quality, optimize=True)
                print(output)


if __name__ == "__main__":
    main()
