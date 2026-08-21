# Image Production Workflow

Use this workflow only after the user approves the latest cut plan.

## Contents

- Directory contract
- Freeze and validate
- Parallel master generation
- Master QA and recovery
- Detail optimization and delivery QA
- Gallery
- Main images
- Delivery gate

## Directory Contract

Keep distinct locations:

```text
job/
├─ manifest/production-manifest.json
├─ masters/detail/
├─ masters/main/
├─ delivery/detail/
├─ delivery/main/
├─ qa/qa-report.json
└─ gallery/index.html
```

Do not optimize into the master directory. Do not build a gallery from unvalidated masters.

The delivery directory is a scope-controlled handoff, not an archive. Keep only approved delivery files. Preserve masters and working versions outside delivery unless the user explicitly requests deletion.

## 1. Freeze and Validate

1. Convert the approved plan into the manifest defined by `production-manifest.md`.
2. Freeze source IDs, product lock, exact Korean copy, visual tokens, exact cut count, cut roles, filenames, and technical contracts.
3. Validate before generation:

```bash
python scripts/validate_production_manifest.py job/manifest/production-manifest.json
```

4. Factually and visually compare the valid manifest with the approved plan. Schema validation alone cannot approve claims or appearance.

## 2. Parallel Master Generation

1. Create one independent job for each cut.
2. Give each worker only the manifest, assigned cut record, source images, and output path it owns.
3. Launch the maximum supported batch before waiting for any result.
4. After the initial maximum batch is running, inspect completed jobs as they arrive so a systemic fidelity or visual-token failure can be stopped early.
5. Do not let one worker change another cut or reinterpret shared product/visual locks.
6. Use internal prompt recipes from `cut-prompt-recipes.md`.
7. Collect every expected master; reject missing, merged, wrongly named, wrong-ratio, or placeholder outputs.

## 3. Master QA and Recovery

Apply `qa-gates-and-recovery.md` before compression.

- Compare each cut with its source IDs, product lock, exact copy, visual tokens, and channel rules.
- Record failure code, evidence, retry count, and disposition.
- Regenerate local semantic failures only for the affected cut.
- Recheck all affected cuts when a shared product lock or visual token is wrong.
- Require human visual approval for Korean text, product identity, source-text removal, anatomy, material, and composition.

## 4. Detail Optimization

Optimize only approved exact-9:16 masters:

```bash
python scripts/optimize_delivery_images.py masters/detail \
  --output-dir delivery/detail --kind detail \
  --report qa/detail-optimization.json
```

Requirements:

- output: progressive JPEG, exactly 1080x1920
- hard maximum: 1,000,000 bytes per file
- quality search: highest passing quality from 90 down to 72
- color: RGB with canonical sRGB profile
- metadata: remove EXIF, XMP, comments, thumbnails, and nonessential payloads
- resize once from the selected master; never recompress a delivery JPG repeatedly
- reject wrong aspect ratio rather than stretching

If quality 72 fails, simplify or regenerate the master. Do not reduce required dimensions or accept obvious damage.

## 5. Detail Delivery QA

Run objective validation:

```bash
python scripts/validate_delivery_images.py delivery/detail \
  --kind detail --expected-count 7 \
  --report qa/detail-delivery.json
```

Then compare every delivery file with its master at 100% and at a 375px-wide preview. Review Korean strokes, color, gradients, texture, stitching, perforations, edges, halo, ringing, banding, blocks, and moire. Record visual status separately; do not infer it from technical pass.

## 6. Gallery

Build the gallery only from technically validated delivery files:

```bash
node scripts/build-image-gallery.mjs delivery/detail gallery/index.html \
  --qa-report qa/qa-report.json
```

Require sequential ordering, per-cut downloads, `전체 다운로드`, technical status, visual status, failure code, and retry count. Keep unresolved visual items marked `확인 필요`.

## 7. Main Images

Generate exactly the user-requested or approved main-image set. When scope is unspecified, recommend option, all-options, and lifestyle-use images but do not generate them until approved. Add no text of any kind: no headlines, option labels, color names, captions, badges, callouts, logos, page numbers, watermarks, promotional lettering, or decorative lettering. Preserve intrinsic package/product print only when removing it would falsify the source-of-truth product or package.

- exact 1000x1000
- pure or clean white background for option and all-options catalog images
- complete product inside the frame
- balanced margins and consistent option scale
- subtle grounding shadow only
- lifestyle-use image uses a plausible real-use setting, keeps the product prominent and faithful, and shows correct anatomy, contact, installation, or handling
- lifestyle-use image may contain only objects needed for authentic use context; no unrelated decorative props
- no added text, badges, labels, page numbers, watermark, supplier overlay, internal SKU, decorative lettering, or promotional copy on any main image

Optimize and validate:

```bash
python scripts/optimize_delivery_images.py masters/main \
  --output-dir delivery/main --kind main \
  --report qa/main-optimization.json

python scripts/validate_delivery_images.py delivery/main \
  --kind main --report qa/main-delivery.json
```

Treat the automated white-background check as a warning surface until visual review confirms the composition. Mark that warning not applicable for the required lifestyle-use image and visually record its product fidelity, use logic, safety, anatomy, and scene relevance instead.

## 8. Delivery Gate

Deliver only when:

- manifest, master QA, technical delivery QA, and visual delivery QA are recorded
- detail file count equals the approved count
- every detail is 1080x1920 progressive JPG and every main is 1000x1000 JPG
- every file is at or below 1,000,000 bytes
- no failed or unapproved image remains in a delivery directory
- gallery points to validated detail delivery files
- main set exactly matches the approved main-image records and delivery scope

Keep working masters outside the delivery package unless explicitly requested.
