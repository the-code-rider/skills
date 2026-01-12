#!/usr/bin/env python
"""Generate favicon assets from a single input image."""

import argparse
import json
import sys
from pathlib import Path

try:
    from PIL import Image
except Exception:  # pragma: no cover - used for friendly error on missing Pillow
    print("Pillow is required. Install with: python -m pip install pillow", file=sys.stderr)
    sys.exit(1)

DEFAULT_PNG_SIZES = [16, 32, 180, 192, 512]
DEFAULT_ICO_SIZES = [16, 32, 48]
DEFAULT_NAME_MAP = {
    16: "favicon-16x16.png",
    32: "favicon-32x32.png",
    150: "mstile-150x150.png",
    180: "apple-touch-icon.png",
    192: "android-chrome-192x192.png",
    512: "android-chrome-512x512.png",
}


def parse_sizes(value):
    sizes = []
    for part in value.split(","):
        part = part.strip()
        if not part:
            continue
        try:
            size = int(part)
        except ValueError as exc:
            raise argparse.ArgumentTypeError(f"Invalid size '{part}'") from exc
        if size <= 0:
            raise argparse.ArgumentTypeError(f"Size must be > 0: '{part}'")
        sizes.append(size)
    return sizes


def parse_bg(value):
    if value.lower() in {"transparent", "none"}:
        return (0, 0, 0, 0)
    value = value.lstrip("#")
    if len(value) not in {6, 8}:
        raise argparse.ArgumentTypeError("--bg must be #RRGGBB or #RRGGBBAA or 'transparent'")
    r = int(value[0:2], 16)
    g = int(value[2:4], 16)
    b = int(value[4:6], 16)
    a = 255 if len(value) == 6 else int(value[6:8], 16)
    return (r, g, b, a)


def derive_app_name(path):
    cleaned = path.stem.replace("-", " ").replace("_", " ").strip()
    return cleaned.title() if cleaned else "App"


def make_square(image, mode, bg_rgba):
    width, height = image.size
    if width == height:
        return image

    if mode == "crop":
        side = min(width, height)
        left = (width - side) // 2
        top = (height - side) // 2
        return image.crop((left, top, left + side, top + side))

    side = max(width, height)
    canvas = Image.new("RGBA", (side, side), bg_rgba)
    offset = ((side - width) // 2, (side - height) // 2)
    canvas.paste(image, offset)
    return canvas


def main():
    parser = argparse.ArgumentParser(
        description="Generate favicon.ico and PNG favicon assets from an input image."
    )
    parser.add_argument("--input", required=True, help="Path to source image (PNG/JPG/etc.)")
    parser.add_argument("--output", default=".", help="Output directory for generated assets")
    parser.add_argument(
        "--png-sizes",
        default=",".join(str(s) for s in DEFAULT_PNG_SIZES),
        help="Comma-separated PNG sizes (e.g., 16,32,180,192,512)",
    )
    parser.add_argument(
        "--ico-sizes",
        default=",".join(str(s) for s in DEFAULT_ICO_SIZES),
        help="Comma-separated ICO sizes (e.g., 16,32,48)",
    )
    parser.add_argument("--no-png", action="store_true", help="Skip PNG outputs")
    parser.add_argument("--no-ico", action="store_true", help="Skip favicon.ico output")
    parser.add_argument(
        "--mode",
        choices=["crop", "pad"],
        default="crop",
        help="Square the image by center-crop (default) or padding",
    )
    parser.add_argument(
        "--bg",
        default="transparent",
        help="Padding background color for --mode pad (transparent or #RRGGBB/#RRGGBBAA)",
    )
    parser.add_argument(
        "--manifest",
        nargs="?",
        const="site.webmanifest",
        default=None,
        help=(
            "Write a web app manifest. Optionally pass a filename; "
            "relative paths are created in the output directory."
        ),
    )
    parser.add_argument(
        "--manifest-name",
        default=None,
        help="Manifest app name (default: derived from input filename)",
    )
    parser.add_argument(
        "--manifest-short-name",
        default=None,
        help="Manifest short_name (default: same as --manifest-name)",
    )

    args = parser.parse_args()

    input_path = Path(args.input).expanduser().resolve()
    if not input_path.exists():
        print(f"Input file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    output_dir = Path(args.output).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    png_sizes = parse_sizes(args.png_sizes)
    ico_sizes = parse_sizes(args.ico_sizes)

    try:
        resample = Image.Resampling.LANCZOS
    except AttributeError:  # Pillow < 9
        resample = Image.LANCZOS

    base = Image.open(input_path).convert("RGBA")
    base = make_square(base, args.mode, parse_bg(args.bg))

    generated = []
    manifest_icons = []

    if not args.no_png:
        for size in png_sizes:
            out = base.resize((size, size), resample=resample)
            filename = DEFAULT_NAME_MAP.get(size, f"favicon-{size}x{size}.png")
            out_path = output_dir / filename
            out.save(out_path, format="PNG", optimize=True)
            generated.append(out_path.name)
            manifest_icons.append(
                {"src": f"/{out_path.name}", "sizes": f"{size}x{size}", "type": "image/png"}
            )

    if not args.no_ico:
        ico_path = output_dir / "favicon.ico"
        base.save(ico_path, format="ICO", sizes=[(s, s) for s in ico_sizes])
        generated.append(ico_path.name)

    if args.manifest is not None:
        if args.no_png:
            print("Cannot write manifest without PNG outputs.", file=sys.stderr)
            sys.exit(1)
        manifest_path = Path(args.manifest)
        if not manifest_path.is_absolute():
            manifest_path = output_dir / manifest_path
        name = args.manifest_name or derive_app_name(input_path)
        short_name = args.manifest_short_name or name
        manifest = {"name": name, "short_name": short_name, "icons": manifest_icons}
        manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        generated.append(manifest_path.name)

    print("Generated:")
    for name in generated:
        print(f"- {name}")


if __name__ == "__main__":
    main()
