#!/usr/bin/env python3
"""Validate an ecommerce detail-page production manifest before image jobs start."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


ALLOWED_CHANNELS = {"generic", "coupang", "wholesale", "b2b", "smartstore", "brand-mall"}
VISUAL_KEYS = {
    "palette",
    "type_mood",
    "grid",
    "safe_area",
    "lighting",
    "shadow",
    "product_scale",
    "background_family",
}
LOCK_KEYS = {
    "silhouette",
    "proportions",
    "construction",
    "components",
    "colors",
    "surface",
    "genuine_print",
    "unknowns",
}
PAGE_MARKER = re.compile(r"(?:\b\d+\s*/\s*\d+\b|\bpage\s*\d+\b|\bcut[-_ ]?\d+\b)", re.I)


def is_nonempty(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, dict)):
        return bool(value)
    return value is not None


def load_json(path: Path) -> dict[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Cannot read valid UTF-8 JSON from {path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise RuntimeError("Manifest root must be a JSON object")
    return payload


def validate_contract(
    contract: Any,
    *,
    name: str,
    width: int,
    height: int,
    require_ratio: bool,
    errors: list[str],
) -> None:
    if not isinstance(contract, dict):
        errors.append(f"production.{name}_contract must be an object")
        return
    if require_ratio and contract.get("master_ratio") != "9:16":
        errors.append(f"production.{name}_contract.master_ratio must be 9:16")
    actual_width = contract.get("delivery_width" if require_ratio else "width")
    actual_height = contract.get("delivery_height" if require_ratio else "height")
    if actual_width != width or actual_height != height:
        errors.append(f"production.{name}_contract must require {width}x{height}")
    if str(contract.get("format", "")).upper() not in {"JPEG", "JPG"}:
        errors.append(f"production.{name}_contract.format must be JPEG")
    max_bytes = contract.get("max_bytes")
    if not isinstance(max_bytes, int) or not 1 <= max_bytes <= 1_000_000:
        errors.append(f"production.{name}_contract.max_bytes must be 1..1000000")


def validate_manifest(data: dict[str, Any]) -> tuple[list[str], list[str], dict[str, Any]]:
    errors: list[str] = []
    warnings: list[str] = []

    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")

    product = data.get("product")
    if not isinstance(product, dict):
        errors.append("product must be an object")
        product = {}

    if not is_nonempty(product.get("display_name")):
        errors.append("product.display_name is required")

    source_images = product.get("source_images", [])
    if not isinstance(source_images, list) or any(not isinstance(item, str) or not item.strip() for item in source_images):
        errors.append("product.source_images must be a list of non-empty strings")
        source_images = []
    source_set = set(source_images)
    if len(source_set) != len(source_images):
        errors.append("product.source_images contains duplicates")

    product_lock = product.get("product_lock")
    if not isinstance(product_lock, dict):
        errors.append("product.product_lock must be an object")
        product_lock = {}
    missing_lock = sorted(key for key in LOCK_KEYS if key not in product_lock)
    if missing_lock:
        errors.append(f"product.product_lock is missing: {', '.join(missing_lock)}")
    for key in sorted(LOCK_KEYS - {"unknowns"}):
        if key in product_lock and not is_nonempty(product_lock.get(key)):
            errors.append(f"product.product_lock.{key} must not be empty")
    if "unknowns" in product_lock and not isinstance(product_lock.get("unknowns"), list):
        errors.append("product.product_lock.unknowns must be a list")
    lock_colors = product_lock.get("colors", [])
    if not isinstance(lock_colors, list) or any(not isinstance(value, str) or not value.strip() for value in lock_colors):
        errors.append("product.product_lock.colors must be a list of non-empty option names")
        lock_colors = []

    production = data.get("production")
    if not isinstance(production, dict):
        errors.append("production must be an object")
        production = {}
    channel = str(production.get("channel", "")).lower()
    if channel not in ALLOWED_CHANNELS:
        errors.append(f"production.channel must be one of: {', '.join(sorted(ALLOWED_CHANNELS))}")
    cut_count = production.get("cut_count")
    if not isinstance(cut_count, int) or cut_count < 1 or cut_count > 30:
        errors.append("production.cut_count must be an integer from 1 to 30")
        cut_count = 0
    if channel in {"wholesale", "b2b"} and cut_count != 7 and not production.get("approved_custom_cut_count"):
        errors.append("wholesale/B2B requires 7 cuts unless approved_custom_cut_count is true")
    if not is_nonempty(production.get("style")):
        errors.append("production.style is required")
    if not is_nonempty(production.get("visual_system_id")):
        errors.append("production.visual_system_id is required")
    validate_contract(
        production.get("detail_contract"),
        name="detail",
        width=1080,
        height=1920,
        require_ratio=True,
        errors=errors,
    )
    validate_contract(
        production.get("main_contract"),
        name="main",
        width=1000,
        height=1000,
        require_ratio=False,
        errors=errors,
    )

    visual = data.get("visual_system")
    if not isinstance(visual, dict):
        errors.append("visual_system must be an object")
        visual = {}
    missing_visual = sorted(key for key in VISUAL_KEYS if not is_nonempty(visual.get(key)))
    if missing_visual:
        errors.append(f"visual_system is missing or empty: {', '.join(missing_visual)}")

    cuts = data.get("cuts")
    if not isinstance(cuts, list):
        errors.append("cuts must be a list")
        cuts = []
    if cut_count and len(cuts) != cut_count:
        errors.append(f"cuts length {len(cuts)} does not match production.cut_count {cut_count}")

    cut_ids: list[str] = []
    outputs: list[str] = []
    internal_sku = str(product.get("internal_sku") or "").strip()
    for index, cut in enumerate(cuts, start=1):
        prefix = f"cuts[{index - 1}]"
        if not isinstance(cut, dict):
            errors.append(f"{prefix} must be an object")
            continue
        expected_id = f"cut-{index:02d}"
        cut_id = cut.get("id")
        if cut_id != expected_id:
            errors.append(f"{prefix}.id must be {expected_id}")
        if isinstance(cut_id, str):
            cut_ids.append(cut_id)
        if not is_nonempty(cut.get("role")):
            errors.append(f"{prefix}.role is required")
        source_ids = cut.get("source_ids", [])
        if not isinstance(source_ids, list) or any(not isinstance(item, str) for item in source_ids):
            errors.append(f"{prefix}.source_ids must be a list of strings")
        else:
            unknown_sources = sorted(set(source_ids) - source_set)
            if unknown_sources:
                errors.append(f"{prefix}.source_ids references unknown files: {', '.join(unknown_sources)}")
            if source_set and not source_ids:
                warnings.append(f"{prefix} has no source_ids despite available product photos")
        output = cut.get("output")
        if not isinstance(output, str) or not output.lower().endswith(".jpg"):
            errors.append(f"{prefix}.output must be a JPG filename")
        else:
            outputs.append(output.casefold())
        approved_empty = cut.get("approved_empty_copy", [])
        if not isinstance(approved_empty, list) or any(value not in {"headline", "subcopy"} for value in approved_empty):
            errors.append(f"{prefix}.approved_empty_copy may contain only headline or subcopy")
            approved_empty = []
        for field in ("headline", "subcopy", "composition"):
            if field not in cut or not isinstance(cut.get(field), str):
                errors.append(f"{prefix}.{field} must be a string")
            elif field in {"headline", "subcopy"} and not cut[field].strip() and field not in approved_empty:
                errors.append(f"{prefix}.{field} must not be empty unless explicitly approved")
            elif field == "composition" and not cut[field].strip():
                errors.append(f"{prefix}.composition must not be empty")
        labels = cut.get("labels", [])
        if not isinstance(labels, list) or any(not isinstance(item, str) for item in labels):
            errors.append(f"{prefix}.labels must be a list of strings")
            labels = []
        prohibited = cut.get("prohibited")
        if not isinstance(prohibited, list) or not prohibited:
            errors.append(f"{prefix}.prohibited must be a non-empty list")
        copy_text = " ".join(
            [str(cut.get("headline", "")), str(cut.get("subcopy", "")), *[str(item) for item in labels]]
        )
        if internal_sku and internal_sku.casefold() in copy_text.casefold():
            errors.append(f"{prefix} exposes product.internal_sku in customer-facing copy")
        if PAGE_MARKER.search(copy_text):
            errors.append(f"{prefix} contains a page/cut marker in customer-facing copy")

    if len(cut_ids) != len(set(cut_ids)):
        errors.append("cut IDs must be unique")
    if len(outputs) != len(set(outputs)):
        errors.append("cut output filenames must be unique")
    if channel in {"coupang", "wholesale", "b2b"} and cuts:
        final_role = str(cuts[-1].get("role", "")).lower() if isinstance(cuts[-1], dict) else ""
        if final_role != "product-detail-specification":
            errors.append("Coupang and wholesale/B2B require final cut role product-detail-specification")
        if production.get("final_cut_role") != "product-detail-specification":
            errors.append("production.final_cut_role must be product-detail-specification for this channel")

    main_images = data.get("main_images", [])
    if not isinstance(main_images, list):
        errors.append("main_images must be a list")
        main_images = []
    main_outputs: list[str] = []
    main_options: set[str] = set()
    for index, item in enumerate(main_images):
        prefix = f"main_images[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        option = str(item.get("option", "")).strip()
        if not option:
            errors.append(f"{prefix}.option is required")
        normalized_option = option.casefold()
        if normalized_option == "lifestyle-use" or str(item.get("role", "")).strip().casefold() == "lifestyle-use":
            if not str(item.get("use_scene", "")).strip():
                errors.append(f"{prefix}.use_scene is required for lifestyle-use")
        elif normalized_option:
            main_options.add(normalized_option)
        source_ids = item.get("source_ids", [])
        if not isinstance(source_ids, list) or any(not isinstance(value, str) for value in source_ids):
            errors.append(f"{prefix}.source_ids must be a list of strings")
        elif set(source_ids) - source_set:
            errors.append(f"{prefix}.source_ids references an unknown product source")
        output = item.get("output")
        if not isinstance(output, str) or not output.lower().endswith(".jpg"):
            errors.append(f"{prefix}.output must be a JPG filename")
        else:
            main_outputs.append(output.casefold())
    if len(main_outputs) != len(set(main_outputs)):
        errors.append("main image output filenames must be unique")

    edit_lock = data.get("edit_lock")
    if edit_lock is not None:
        required_edit_keys = {
            "target_cuts", "target_regions", "requested_changes",
            "protected_regions", "protected_cuts", "delivery_files",
        }
        if not isinstance(edit_lock, dict):
            errors.append("edit_lock must be an object when present")
        else:
            missing_edit_keys = sorted(required_edit_keys - set(edit_lock))
            if missing_edit_keys:
                errors.append("edit_lock is missing: " + ", ".join(missing_edit_keys))
            for key in sorted(required_edit_keys):
                value = edit_lock.get(key)
                if not isinstance(value, list) or any(not isinstance(item, str) or not item.strip() for item in value):
                    errors.append(f"edit_lock.{key} must be a list of non-empty strings")

    summary = {
        "channel": channel,
        "cut_count": cut_count,
        "source_count": len(source_images),
        "main_image_count": len(main_images),
    }
    return errors, warnings, summary


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    try:
        data = load_json(args.manifest)
        errors, warnings, summary = validate_manifest(data)
    except RuntimeError as exc:
        errors, warnings, summary = [str(exc)], [], {}

    report = {
        "manifest": str(args.manifest),
        "status": "pass" if not errors else "fail",
        "errors": errors,
        "warnings": warnings,
        "summary": summary,
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
