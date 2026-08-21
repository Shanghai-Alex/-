from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageCms


SCRIPTS = Path(__file__).resolve().parents[1]
OPTIMIZER = SCRIPTS / "optimize_delivery_images.py"
DELIVERY_VALIDATOR = SCRIPTS / "validate_delivery_images.py"
MANIFEST_VALIDATOR = SCRIPTS / "validate_production_manifest.py"
GALLERY = SCRIPTS / "build-image-gallery.mjs"
SKILL_ROOT = SCRIPTS.parent
SKILL = SKILL_ROOT / "SKILL.md"
AGENT_CONFIG = SKILL_ROOT / "agents" / "openai.yaml"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


manifest_module = load_module("manifest_validator", MANIFEST_VALIDATOR)


class SkillRegressionTests(unittest.TestCase):
    def test_skill_keeps_required_delivery_and_content_rules(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertLessEqual(len(text.splitlines()), 500)
        for required in (
            "1080x1920",
            "1000x1000",
            "1,000,000 bytes",
            "Wholesale/B2B page | Exactly 7 cuts",
            "page numbers",
            "internal SKU/model codes",
            "product-detail/specification cut",
            "approved Korean copy",
            "maximum available parallel cut jobs",
            "lifestyle-use main image",
            "requested or approved main-image set",
            "build-image-gallery.mjs",
        ):
            self.assertIn(required, text)
        self.assertNotIn("Ai Sync Club", text)

    def test_every_linked_reference_exists(self):
        import re

        text = SKILL.read_text(encoding="utf-8")
        links = set(re.findall(r"\((references/[^)]+\.md)\)", text))
        self.assertGreaterEqual(len(links), 10)
        self.assertEqual([link for link in sorted(links) if not (SKILL_ROOT / link).is_file()], [])

    def test_agent_metadata_matches_skill_scope(self):
        text = AGENT_CONFIG.read_text(encoding="utf-8")
        self.assertIn("상세페이지", text)
        self.assertIn("1MB", text)
        self.assertIn("$ecommerce-detail-page-v02", text)


def valid_manifest() -> dict:
    return {
        "schema_version": 1,
        "product": {
            "display_name": "차량용 다리 받침 쿠션",
            "internal_sku": "CR1-1010-01",
            "source_images": ["source-01.jpg", "source-02.jpg"],
            "product_lock": {
                "silhouette": "curved seat extension",
                "proportions": "verified wide cushion",
                "construction": "perforated panels and fixed seams",
                "components": "one cushion with fixed buckles",
                "colors": ["black", "brown"],
                "surface": "perforated leather-like surface",
                "genuine_print": "none",
                "unknowns": [],
            },
        },
        "production": {
            "channel": "wholesale",
            "style": "H",
            "cut_count": 7,
            "final_cut_role": "product-detail-specification",
            "visual_system_id": "visual-v1",
            "detail_contract": {
                "master_ratio": "9:16",
                "delivery_width": 1080,
                "delivery_height": 1920,
                "format": "JPEG",
                "max_bytes": 1_000_000,
            },
            "main_contract": {
                "width": 1000,
                "height": 1000,
                "format": "JPEG",
                "max_bytes": 1_000_000,
                "background": "white",
            },
        },
        "visual_system": {
            "palette": ["#F5F1EA", "#222222", "#C8752A"],
            "type_mood": "practical sans",
            "grid": "left aligned",
            "safe_area": "72px horizontal, 96px vertical",
            "lighting": "soft upper-left neutral",
            "shadow": "soft lower-right",
            "product_scale": "60 percent",
            "background_family": "warm neutral studio",
        },
        "cuts": [
            {
                "id": f"cut-{index:02d}",
                "role": "product-detail-specification" if index == 7 else "hero" if index == 1 else "feature",
                "source_ids": ["source-01.jpg"],
                "headline": f"승인 문구 {index}",
                "subcopy": "짧은 설명",
                "labels": [],
                "composition": "approved composition",
                "prohibited": ["page numbers", "internal SKU", "source overlays"],
                "output": f"cut-{index:02d}.jpg",
            }
            for index in range(1, 8)
        ],
        "main_images": [
            {"option": "black", "source_ids": ["source-01.jpg"], "output": "main-black.jpg"},
            {"option": "brown", "source_ids": ["source-02.jpg"], "output": "main-brown.jpg"},
            {
                "option": "all-options",
                "source_ids": ["source-01.jpg", "source-02.jpg"],
                "output": "main-all-options.jpg",
            },
            {
                "option": "lifestyle-use",
                "role": "lifestyle-use",
                "source_ids": ["source-01.jpg"],
                "use_scene": "installed in a parked car and used as intended",
                "output": "main-lifestyle-use.jpg",
            },
        ],
    }


def run_script(script: Path, *args: object) -> subprocess.CompletedProcess[str]:
    environment = os.environ.copy()
    environment["PYTHONUTF8"] = "1"
    return subprocess.run(
        [sys.executable, str(script), *[str(arg) for arg in args]],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=environment,
    )


class ManifestTests(unittest.TestCase):
    def test_valid_manifest(self):
        errors, warnings, summary = manifest_module.validate_manifest(valid_manifest())
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])
        self.assertEqual(summary["cut_count"], 7)

    def test_rejects_customer_facing_sku_and_wrong_final_role(self):
        data = valid_manifest()
        data["cuts"][0]["headline"] = "CR1-1010-01 추천"
        data["cuts"][-1]["role"] = "cta"
        errors, _, _ = manifest_module.validate_manifest(data)
        self.assertTrue(any("internal_sku" in item for item in errors))
        self.assertTrue(any("final cut role" in item for item in errors))

    def test_rejects_wrong_wholesale_count_without_approval(self):
        data = valid_manifest()
        data["production"]["cut_count"] = 6
        data["cuts"] = data["cuts"][:6]
        data["cuts"][-1]["id"] = "cut-06"
        data["cuts"][-1]["role"] = "product-detail-specification"
        errors, _, _ = manifest_module.validate_manifest(data)
        self.assertTrue(any("requires 7 cuts" in item for item in errors))

    def test_allows_only_requested_main_images(self):
        data = valid_manifest()
        data["main_images"] = [data["main_images"][0], data["main_images"][2]]
        errors, _, _ = manifest_module.validate_manifest(data)
        self.assertEqual(errors, [])

        data["main_images"] = []
        errors, _, _ = manifest_module.validate_manifest(data)
        self.assertEqual(errors, [])

    def test_rejects_incomplete_revision_edit_lock(self):
        data = valid_manifest()
        data["edit_lock"] = {"target_cuts": ["cut-03"]}
        errors, _, _ = manifest_module.validate_manifest(data)
        self.assertTrue(any("edit_lock is missing" in item for item in errors))

    def test_allows_intentionally_empty_copy_only_with_explicit_approval(self):
        data = valid_manifest()
        data["cuts"][0]["subcopy"] = ""
        errors, _, _ = manifest_module.validate_manifest(data)
        self.assertTrue(any("subcopy must not be empty" in item for item in errors))

        data["cuts"][0]["approved_empty_copy"] = ["subcopy"]
        errors, _, _ = manifest_module.validate_manifest(data)
        self.assertEqual(errors, [])


class DeliveryPipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def make_detail(self, path: Path, size=(540, 960), mode="RGB") -> None:
        image = Image.new(mode, size, (235, 225, 210) if mode == "RGB" else (235, 225, 210, 180))
        image.save(path)

    def test_detail_optimize_and_validate(self):
        source = self.root / "한글-상세.png"
        output = self.root / "delivery"
        report = self.root / "optimize.json"
        self.make_detail(source)
        result = run_script(
            OPTIMIZER,
            source,
            "--output-dir",
            output,
            "--kind",
            "detail",
            "--report",
            report,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        delivery = output / "한글-상세.jpg"
        self.assertTrue(delivery.exists())
        validation = run_script(DELIVERY_VALIDATOR, output, "--kind", "detail", "--expected-count", 1)
        self.assertEqual(validation.returncode, 0, validation.stdout + validation.stderr)
        payload = json.loads(validation.stdout)
        self.assertEqual(payload["files"][0]["technical_status"], "pass")
        self.assertEqual(payload["files"][0]["visual_status"], "pending")
        self.assertLessEqual(delivery.stat().st_size, 1_000_000)

    def test_transparent_main_flattens_to_white_and_warns_only_when_needed(self):
        source = self.root / "main.png"
        output = self.root / "main-delivery"
        image = Image.new("RGBA", (1000, 1000), (0, 0, 0, 0))
        for x in range(250, 750):
            for y in range(300, 700):
                image.putpixel((x, y), (40, 40, 40, 255))
        image.save(source)
        result = run_script(OPTIMIZER, source, "--output-dir", output, "--kind", "main")
        self.assertEqual(result.returncode, 0, result.stderr)
        validation = run_script(DELIVERY_VALIDATOR, output, "--kind", "main")
        self.assertEqual(validation.returncode, 0, validation.stdout + validation.stderr)
        payload = json.loads(validation.stdout)
        self.assertGreaterEqual(payload["files"][0]["white_border_fraction"], 0.95)

    def test_palette_transparency_flattens_to_white(self):
        source = self.root / "palette-main.png"
        output = self.root / "palette-delivery"
        image = Image.new("P", (1000, 1000), 0)
        image.putpalette([0, 0, 0, 40, 40, 40] + [0, 0, 0] * 254)
        image.info["transparency"] = 0
        for x in range(250, 750):
            for y in range(300, 700):
                image.putpixel((x, y), 1)
        image.save(source, transparency=0)
        result = run_script(OPTIMIZER, source, "--output-dir", output, "--kind", "main")
        self.assertEqual(result.returncode, 0, result.stderr)
        validation = run_script(DELIVERY_VALIDATOR, output, "--kind", "main")
        self.assertEqual(validation.returncode, 0, validation.stdout + validation.stderr)
        payload = json.loads(validation.stdout)
        self.assertGreaterEqual(payload["files"][0]["white_border_fraction"], 0.95)

    def test_exif_orientation_is_applied_and_removed(self):
        source = self.root / "rotated.jpg"
        output = self.root / "rotated-delivery"
        image = Image.new("RGB", (1920, 1080), (180, 200, 220))
        exif = Image.Exif()
        exif[274] = 6
        image.save(source, exif=exif)
        result = run_script(OPTIMIZER, source, "--output-dir", output, "--kind", "detail")
        self.assertEqual(result.returncode, 0, result.stderr)
        validation = run_script(DELIVERY_VALIDATOR, output, "--kind", "detail")
        self.assertEqual(validation.returncode, 0, validation.stdout + validation.stderr)
        payload = json.loads(validation.stdout)
        self.assertEqual(payload["files"][0]["exif_entries"], 0)

    def test_wrong_ratio_fails_without_partial_publish(self):
        source_dir = self.root / "sources"
        source_dir.mkdir()
        self.make_detail(source_dir / "a-valid.png")
        self.make_detail(source_dir / "b-invalid.png", size=(800, 1000))
        output = self.root / "delivery"
        result = run_script(OPTIMIZER, source_dir, "--output-dir", output, "--kind", "detail")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(output.exists())

    def test_unprofiled_cmyk_fails(self):
        source = self.root / "cmyk.tif"
        output = self.root / "delivery"
        Image.new("CMYK", (1080, 1920), (0, 20, 30, 0)).save(source)
        result = run_script(OPTIMIZER, source, "--output-dir", output, "--kind", "detail")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unprofiled CMYK", result.stderr)

    def test_malformed_icc_fails_instead_of_silent_color_fallback(self):
        source = self.root / "bad-icc.png"
        output = self.root / "delivery"
        Image.new("RGB", (1080, 1920), "white").save(source, icc_profile=b"not-an-icc-profile")
        result = run_script(OPTIMIZER, source, "--output-dir", output, "--kind", "detail")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ICC", result.stderr)

    def test_duplicate_stems_fail(self):
        source_dir = self.root / "sources"
        source_dir.mkdir()
        self.make_detail(source_dir / "same.png")
        self.make_detail(source_dir / "same.jpg")
        result = run_script(OPTIMIZER, source_dir, "--output-dir", self.root / "out", "--kind", "detail")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate stems", result.stderr)

    def test_nonprogressive_delivery_fails_validator(self):
        delivery = self.root / "delivery"
        delivery.mkdir()
        srgb = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
        Image.new("RGB", (1080, 1920), "white").save(
            delivery / "cut-01.jpg", format="JPEG", progressive=False, icc_profile=srgb
        )
        result = run_script(DELIVERY_VALIDATOR, delivery, "--kind", "detail")
        self.assertNotEqual(result.returncode, 0)
        payload = json.loads(result.stdout)
        self.assertTrue(any("progressive" in error for error in payload["files"][0]["errors"]))

    def test_missing_srgb_profile_fails_validator(self):
        delivery = self.root / "delivery"
        delivery.mkdir()
        Image.new("RGB", (1080, 1920), "white").save(
            delivery / "cut-01.jpg", format="JPEG", progressive=True
        )
        result = run_script(DELIVERY_VALIDATOR, delivery, "--kind", "detail")
        self.assertNotEqual(result.returncode, 0)
        payload = json.loads(result.stdout)
        self.assertTrue(any("sRGB ICC" in error for error in payload["files"][0]["errors"]))

    def test_byte_limit_is_enforced_by_validator(self):
        source = self.root / "detail.png"
        output = self.root / "delivery"
        self.make_detail(source, size=(1080, 1920))
        optimized = run_script(OPTIMIZER, source, "--output-dir", output, "--kind", "detail")
        self.assertEqual(optimized.returncode, 0, optimized.stderr)
        result = run_script(DELIVERY_VALIDATOR, output, "--kind", "detail", "--max-bytes", 100)
        self.assertNotEqual(result.returncode, 0)

    def test_optimizer_rejects_quality_outside_policy(self):
        source = self.root / "detail.png"
        self.make_detail(source, size=(1080, 1920))
        too_high = run_script(
            OPTIMIZER,
            source,
            "--output-dir",
            self.root / "high",
            "--kind",
            "detail",
            "--max-quality",
            91,
        )
        too_low = run_script(
            OPTIMIZER,
            source,
            "--output-dir",
            self.root / "low",
            "--kind",
            "detail",
            "--min-quality",
            71,
        )
        self.assertNotEqual(too_high.returncode, 0)
        self.assertNotEqual(too_low.returncode, 0)

    def test_main_nonwhite_border_is_reported_as_warning(self):
        source = self.root / "main.png"
        output = self.root / "main-delivery"
        Image.new("RGB", (1000, 1000), (180, 180, 180)).save(source)
        optimized = run_script(OPTIMIZER, source, "--output-dir", output, "--kind", "main")
        self.assertEqual(optimized.returncode, 0, optimized.stderr)
        result = run_script(DELIVERY_VALIDATOR, output, "--kind", "main")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        payload = json.loads(result.stdout)
        self.assertTrue(any("white border" in item for item in payload["files"][0]["warnings"]))

    def test_gallery_reads_qa_report(self):
        node = os.environ.get("ECOMMERCE_NODE") or shutil.which("node")
        if not node:
            self.skipTest("Node.js is not available")
        source = self.root / "cut-01.png"
        output = self.root / "delivery"
        qa_report = self.root / "qa.json"
        gallery = self.root / "index.html"
        self.make_detail(source, size=(1080, 1920))
        optimized = run_script(OPTIMIZER, source, "--output-dir", output, "--kind", "detail")
        self.assertEqual(optimized.returncode, 0, optimized.stderr)
        validated = run_script(
            DELIVERY_VALIDATOR,
            output,
            "--kind",
            "detail",
            "--expected-count",
            1,
            "--report",
            qa_report,
        )
        self.assertEqual(validated.returncode, 0, validated.stdout + validated.stderr)
        result = subprocess.run(
            [node, str(GALLERY), str(output), str(gallery), "--qa-report", str(qa_report)],
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        html = gallery.read_text(encoding="utf-8")
        self.assertIn("기술 통과", html)
        self.assertIn("시각 확인 필요", html)
        self.assertIn("전체 다운로드", html)


if __name__ == "__main__":
    unittest.main(verbosity=2)
