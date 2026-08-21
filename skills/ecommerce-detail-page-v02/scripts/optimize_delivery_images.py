#!/usr/bin/env python3
"""Create validated progressive sRGB ecommerce delivery JPEGs under 1,000,000 bytes."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import math
import tempfile
from pathlib import Path
from typing import Iterable

from PIL import Image, ImageChops, ImageCms, ImageOps


SUPPORTED = {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff"}
TARGETS = {"detail": (1080, 1920), "main": (1000, 1000)}
SRGB_PROFILE = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB"))
SRGB_ICC = SRGB_PROFILE.tobytes()


def source_files(path: Path) -> Iterable[Path]:
    if path.is_file():
        if path.suffix.lower() not in SUPPORTED:
            raise ValueError(f"Unsupported image format: {path}")
        yield path
        return
    if not path.is_dir():
        raise FileNotFoundError(path)
    for item in sorted(path.iterdir(), key=lambda value: value.name.casefold()):
        if item.is_file() and item.suffix.lower() in SUPPORTED:
            yield item


def flatten_alpha(rgb: Image.Image, alpha: Image.Image | None) -> Image.Image:
    if alpha is None:
        return rgb.convert("RGB")
    canvas = Image.new("RGB", rgb.size, "white")
    canvas.paste(rgb.convert("RGB"), mask=alpha)
    return canvas


def to_srgb(image: Image.Image, icc_profile: bytes | None) -> tuple[Image.Image, str]:
    if "A" in image.getbands():
        alpha = image.getchannel("A")
    elif image.mode == "P" and "transparency" in image.info:
        alpha = image.convert("RGBA").getchannel("A")
    else:
        alpha = None

    if icc_profile:
        try:
            source_profile = ImageCms.ImageCmsProfile(io.BytesIO(icc_profile))
            if image.mode in {"RGBA", "LA"}:
                color = image.convert("RGB")
            elif image.mode == "P":
                color = image.convert("RGB")
            else:
                color = image
            converted = ImageCms.profileToProfile(
                color,
                source_profile,
                SRGB_PROFILE,
                outputMode="RGB",
            )
            return flatten_alpha(converted, alpha), "converted_from_embedded_icc"
        except (ImageCms.PyCMSError, OSError, SyntaxError, ValueError) as exc:
            raise RuntimeError(f"Invalid or incompatible source ICC profile: {exc}") from exc

    if image.mode in {"CMYK", "LAB"}:
        raise RuntimeError(f"Unprofiled {image.mode} source is unsafe for color conversion")
    if image.mode not in {"RGB", "RGBA", "L", "LA", "P", "1"}:
        raise RuntimeError(f"Unsupported unprofiled color mode: {image.mode}")
    rgb = image.convert("RGB")
    return flatten_alpha(rgb, alpha), "assumed_srgb_unprofiled"


def encode_jpeg(image: Image.Image, quality: int, subsampling: int) -> bytes:
    buffer = io.BytesIO()
    image.save(
        buffer,
        format="JPEG",
        quality=quality,
        optimize=True,
        progressive=True,
        subsampling=subsampling,
        icc_profile=SRGB_ICC,
    )
    return buffer.getvalue()


def psnr(reference: Image.Image, encoded: bytes) -> float:
    with Image.open(io.BytesIO(encoded)) as decoded:
        decoded.load()
        difference = ImageChops.difference(reference.convert("RGB"), decoded.convert("RGB"))
    histogram = difference.histogram()
    squared = sum((value % 256) ** 2 * count for value, count in enumerate(histogram))
    mse = squared / (reference.width * reference.height * 3)
    if mse == 0:
        return float("inf")
    return 20 * math.log10(255.0 / math.sqrt(mse))


def validate_encoded(data: bytes, target: tuple[int, int], max_bytes: int) -> dict[str, object]:
    if len(data) > max_bytes:
        raise RuntimeError("Encoded JPEG exceeds byte limit")
    try:
        with Image.open(io.BytesIO(data)) as image:
            image.load()
            info = dict(image.info)
            if image.format != "JPEG":
                raise RuntimeError("Encoded output is not JPEG")
            if image.size != target:
                raise RuntimeError("Encoded output dimensions changed")
            if image.mode != "RGB":
                raise RuntimeError("Encoded output mode is not RGB")
            if not (info.get("progressive") or info.get("progression")):
                raise RuntimeError("Encoded output is not progressive")
            if len(image.getexif()):
                raise RuntimeError("Encoded output contains EXIF")
            for key in ("exif", "xmp", "XML:com.adobe.xmp", "comment"):
                if info.get(key):
                    raise RuntimeError(f"Encoded output contains metadata: {key}")
            icc = info.get("icc_profile")
            if not icc:
                raise RuntimeError("Encoded output is missing sRGB ICC")
            profile = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            description = ImageCms.getProfileDescription(profile).strip()
            if "srgb" not in description.casefold():
                raise RuntimeError(f"Encoded output ICC is not sRGB: {description}")
    except (ImageCms.PyCMSError, OSError, SyntaxError, ValueError) as exc:
        raise RuntimeError(f"Encoded JPEG validation failed: {exc}") from exc
    return {"icc": description, "progressive": True, "exif_entries": 0}


def optimize_one(
    source: Path,
    destination: Path,
    target: tuple[int, int],
    max_bytes: int,
    max_quality: int,
    min_quality: int,
) -> dict[str, object]:
    with Image.open(source) as opened:
        source_mode = opened.mode
        source_size = opened.size
        source_icc = opened.info.get("icc_profile")
        oriented = ImageOps.exif_transpose(opened)
        image, color_handling = to_srgb(oriented, source_icc)

    if image.width * target[1] != image.height * target[0]:
        raise RuntimeError(
            f"{source.name}: aspect ratio {image.width}x{image.height} does not match "
            f"required {target[0]}x{target[1]}; crop or regenerate instead of stretching"
        )

    resized = image.size != target
    upscaled = image.width < target[0] or image.height < target[1]
    if resized:
        image = image.resize(target, Image.Resampling.LANCZOS)

    selected_quality: int | None = None
    selected_subsampling: int | None = None
    selected_data: bytes | None = None
    for subsampling in (0, 1):
        for quality in range(max_quality, min_quality - 1, -1):
            data = encode_jpeg(image, quality, subsampling)
            if len(data) <= max_bytes:
                selected_quality = quality
                selected_subsampling = subsampling
                selected_data = data
                break
        if selected_data is not None:
            break

    if selected_data is None:
        smallest = encode_jpeg(image, min_quality, 1)
        raise RuntimeError(
            f"{source.name}: {len(smallest):,} bytes at quality {min_quality} with 4:2:2; "
            f"regenerate with a simpler composition to meet {max_bytes:,} bytes"
        )

    encoded_info = validate_encoded(selected_data, target, max_bytes)
    quality_psnr = psnr(image, selected_data)
    warnings: list[str] = []
    if upscaled:
        warnings.append("source was upscaled; visually inspect Korean strokes, texture, and edges")
    if selected_subsampling == 1:
        warnings.append("4:2:2 chroma subsampling was required; inspect colored text and edges")
    if quality_psnr < 30:
        warnings.append(f"PSNR is {quality_psnr:.2f} dB; require close visual comparison")

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(selected_data)

    return {
        "source": str(source),
        "output": str(destination),
        "source_width": source_size[0],
        "source_height": source_size[1],
        "source_mode": source_mode,
        "width": target[0],
        "height": target[1],
        "quality": selected_quality,
        "subsampling": "4:4:4" if selected_subsampling == 0 else "4:2:2",
        "bytes": len(selected_data),
        "resized": resized,
        "upscaled": upscaled,
        "color_handling": color_handling,
        "psnr_db": None if math.isinf(quality_psnr) else round(quality_psnr, 3),
        "sha256": hashlib.sha256(selected_data).hexdigest(),
        "visual_status": "pending",
        "warnings": warnings,
        **encoded_info,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path, help="Input image or directory of approved masters")
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--kind", required=True, choices=sorted(TARGETS))
    parser.add_argument("--max-bytes", type=int, default=1_000_000)
    parser.add_argument("--max-quality", type=int, default=90)
    parser.add_argument("--min-quality", type=int, default=72)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    if not 72 <= args.min_quality <= args.max_quality <= 90:
        parser.error("Require 72 <= min-quality <= max-quality <= 90")
    if not 1 <= args.max_bytes <= 1_000_000:
        parser.error("max-bytes must be between 1 and 1,000,000")

    input_path = args.input.resolve()
    output_path = args.output_dir.resolve()
    if input_path.is_dir() and input_path == output_path:
        parser.error("output-dir must be different from the input directory")

    sources = list(source_files(args.input))
    if not sources:
        raise RuntimeError(f"No supported images found in {args.input}")
    normalized_stems = [source.stem.casefold() for source in sources]
    if len(normalized_stems) != len(set(normalized_stems)):
        raise RuntimeError("Input files contain duplicate stems that would overwrite outputs")

    expected_names = {f"{source.stem}.jpg".casefold() for source in sources}
    if output_path.exists():
        existing_jpegs = {
            item.name.casefold()
            for item in output_path.iterdir()
            if item.is_file() and item.suffix.lower() in {".jpg", ".jpeg"}
        }
        unexpected = sorted(existing_jpegs - expected_names)
        if unexpected:
            raise RuntimeError("Output directory contains unexpected stale JPEGs: " + ", ".join(unexpected))
        conflicts = sorted(existing_jpegs & expected_names)
        if conflicts and not args.overwrite:
            raise RuntimeError("Output files already exist; use --overwrite to replace: " + ", ".join(conflicts))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    results: list[dict[str, object]] = []
    with tempfile.TemporaryDirectory(prefix="ecommerce-optimize-", dir=output_path.parent) as temp_dir:
        stage = Path(temp_dir)
        for source in sources:
            staged_destination = stage / f"{source.stem}.jpg"
            result = optimize_one(
                source,
                staged_destination,
                TARGETS[args.kind],
                args.max_bytes,
                args.max_quality,
                args.min_quality,
            )
            result["output"] = str(output_path / staged_destination.name)
            results.append(result)

        output_path.mkdir(parents=True, exist_ok=True)
        for staged in sorted(stage.glob("*.jpg"), key=lambda value: value.name.casefold()):
            destination = output_path / staged.name
            if destination.exists() and not args.overwrite:
                raise RuntimeError(f"Refusing to overwrite {destination}")
            staged.replace(destination)

    report = {
        "kind": args.kind,
        "input": str(args.input),
        "output_dir": str(args.output_dir),
        "status": "pass",
        "technical_status": "pass",
        "visual_status": "pending",
        "files": results,
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
