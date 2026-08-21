#!/usr/bin/env python3
"""Validate technical delivery requirements without claiming semantic visual QA."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path
from typing import Iterable

from PIL import Image, ImageCms


TARGETS = {"detail": (1080, 1920), "main": (1000, 1000)}


def image_files(path: Path) -> Iterable[Path]:
    if path.is_file():
        yield path
        return
    if not path.is_dir():
        raise FileNotFoundError(path)
    for item in sorted(path.iterdir(), key=lambda value: value.name.casefold()):
        if item.is_file() and item.suffix.lower() in {".jpg", ".jpeg"}:
            yield item


def profile_description(profile_bytes: bytes | None) -> str | None:
    if not profile_bytes:
        return None
    try:
        profile = ImageCms.ImageCmsProfile(io.BytesIO(profile_bytes))
        return ImageCms.getProfileDescription(profile).strip()
    except (ImageCms.PyCMSError, OSError, SyntaxError, ValueError):
        return "invalid"


def white_border_fraction(image: Image.Image) -> float:
    rgb = image.convert("RGB")
    width, height = rgb.size
    band = max(1, min(width, height) // 50)
    pixels = []
    pixels.extend(rgb.crop((0, 0, width, band)).getdata())
    pixels.extend(rgb.crop((0, height - band, width, height)).getdata())
    pixels.extend(rgb.crop((0, band, band, height - band)).getdata())
    pixels.extend(rgb.crop((width - band, band, width, height - band)).getdata())
    if not pixels:
        return 0.0
    white = sum(1 for red, green, blue in pixels if min(red, green, blue) >= 245 and max(red, green, blue) - min(red, green, blue) <= 8)
    return white / len(pixels)


def validate_one(path: Path, kind: str, max_bytes: int) -> dict[str, object]:
    target = TARGETS[kind]
    errors: list[str] = []
    warnings: list[str] = []
    payload = path.read_bytes()
    try:
        with Image.open(io.BytesIO(payload)) as image:
            image.load()
            file_format = image.format
            size = image.size
            mode = image.mode
            info = dict(image.info)
            exif_count = len(image.getexif())
            progressive = bool(info.get("progressive") or info.get("progression"))
            icc_description = profile_description(info.get("icc_profile"))
            border_fraction = white_border_fraction(image) if kind == "main" else None
    except (OSError, SyntaxError, ValueError) as exc:
        return {
            "file": path.name,
            "path": str(path),
            "technical_status": "fail",
            "visual_status": "pending",
            "errors": [f"decode failed: {exc}"],
            "warnings": [],
            "bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
        }

    if path.suffix.lower() not in {".jpg", ".jpeg"} or file_format != "JPEG":
        errors.append("format must be JPEG")
    if size != target:
        errors.append(f"dimensions must be {target[0]}x{target[1]}")
    if mode != "RGB":
        errors.append("mode must be RGB")
    if len(payload) > max_bytes:
        errors.append(f"file exceeds {max_bytes} bytes")
    if not progressive:
        errors.append("JPEG must be progressive")
    if exif_count:
        errors.append("EXIF must be empty")
    for key in ("exif", "xmp", "XML:com.adobe.xmp", "comment"):
        if info.get(key):
            errors.append(f"metadata {key} must be removed")
    if not icc_description:
        errors.append("canonical sRGB ICC profile is missing")
    elif icc_description == "invalid" or "srgb" not in icc_description.casefold():
        errors.append(f"ICC profile must identify sRGB, got {icc_description}")
    if kind == "main" and border_fraction is not None and border_fraction < 0.95:
        warnings.append(f"white border coverage is {border_fraction:.1%}; visually confirm white background and margins")

    return {
        "file": path.name,
        "path": str(path),
        "kind": kind,
        "width": size[0],
        "height": size[1],
        "format": file_format,
        "mode": mode,
        "bytes": len(payload),
        "progressive": progressive,
        "icc": icc_description,
        "exif_entries": exif_count,
        "white_border_fraction": border_fraction,
        "sha256": hashlib.sha256(payload).hexdigest(),
        "technical_status": "pass" if not errors else "fail",
        "visual_status": "pending",
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--kind", required=True, choices=sorted(TARGETS))
    parser.add_argument("--expected-count", type=int)
    parser.add_argument("--max-bytes", type=int, default=1_000_000)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    if not 1 <= args.max_bytes <= 1_000_000:
        parser.error("max-bytes must be between 1 and 1,000,000")
    if args.expected_count is not None and args.expected_count < 1:
        parser.error("expected-count must be positive")

    try:
        files = list(image_files(args.input))
        if not files:
            raise RuntimeError(f"No JPEG delivery files found in {args.input}")
        results = [validate_one(path, args.kind, args.max_bytes) for path in files]
        errors = []
        if args.expected_count is not None and len(files) != args.expected_count:
            errors.append(f"expected {args.expected_count} files, found {len(files)}")
        failed = [item["file"] for item in results if item["technical_status"] != "pass"]
        if failed:
            errors.append("technical validation failed: " + ", ".join(failed))
    except (FileNotFoundError, OSError, RuntimeError) as exc:
        results, errors = [], [str(exc)]

    report = {
        "input": str(args.input),
        "kind": args.kind,
        "status": "pass" if not errors else "fail",
        "technical_status": "pass" if not errors else "fail",
        "visual_status": "pending",
        "errors": errors,
        "files": results,
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
