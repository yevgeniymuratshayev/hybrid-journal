#!/usr/bin/env python3
"""Cut drawings out of a photographed journal page.

The model looks at a page photo, decides where the drawings are and passes
their frames here. Frames are fractions of the image (0.0-1.0), so they stay
valid whatever size the model saw the photo at.

Usage:
    crop_regions.py PAGE.jpg --box 0.10,0.42,0.58,0.80 [--box ...] \
        --out-dir Files/2026-12-04 --prefix 2026-12-04-p21

Writes PREFIX-1.jpg, PREFIX-2.jpg ... into OUT_DIR and prints one line per
file: the path and the pixel frame that was cut. Run it again with corrected
frames and --start N to redo a single crop.

Requires Pillow.
"""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Pillow is not installed. Install it with: pip install Pillow")


def parse_box(text):
    parts = text.split(",")
    if len(parts) != 4:
        raise argparse.ArgumentTypeError(
            f"a box needs four numbers x1,y1,x2,y2 - got {text!r}"
        )
    try:
        x1, y1, x2, y2 = (float(p) for p in parts)
    except ValueError:
        raise argparse.ArgumentTypeError(f"not numbers: {text!r}")
    for value in (x1, y1, x2, y2):
        if not 0.0 <= value <= 1.0:
            raise argparse.ArgumentTypeError(
                f"box values are fractions between 0 and 1 - got {text!r}"
            )
    if x2 <= x1 or y2 <= y1:
        raise argparse.ArgumentTypeError(
            f"x2 must be greater than x1 and y2 greater than y1 - got {text!r}"
        )
    return x1, y1, x2, y2


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("image", type=Path, help="page photo")
    parser.add_argument(
        "--box",
        type=parse_box,
        action="append",
        required=True,
        metavar="X1,Y1,X2,Y2",
        help="frame as fractions of width and height; repeat for several drawings",
    )
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--prefix", required=True, help="output file name prefix")
    parser.add_argument(
        "--pad",
        type=float,
        default=0.0,
        help="extra margin around each frame, as a fraction of the page (default 0)",
    )
    parser.add_argument(
        "--start", type=int, default=1, help="number of the first output file"
    )
    parser.add_argument("--quality", type=int, default=95, help="JPEG quality")
    args = parser.parse_args()

    if not args.image.is_file():
        sys.exit(f"No such file: {args.image}")

    # Phone photos carry their rotation in EXIF; apply it so that the frames
    # refer to the picture as it is seen, not as it is stored.
    page = ImageOps.exif_transpose(Image.open(args.image)).convert("RGB")
    width, height = page.size
    args.out_dir.mkdir(parents=True, exist_ok=True)

    for number, (x1, y1, x2, y2) in enumerate(args.box, start=args.start):
        left = max(0, round((x1 - args.pad) * width))
        top = max(0, round((y1 - args.pad) * height))
        right = min(width, round((x2 + args.pad) * width))
        bottom = min(height, round((y2 + args.pad) * height))
        target = args.out_dir / f"{args.prefix}-{number}.jpg"
        page.crop((left, top, right, bottom)).save(
            target, "JPEG", quality=args.quality, subsampling=0
        )
        print(f"{target}\t{left},{top},{right},{bottom}")


if __name__ == "__main__":
    main()
