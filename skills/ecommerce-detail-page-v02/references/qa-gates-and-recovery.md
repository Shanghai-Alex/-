# QA Gates and Recovery

Use three gates: manifest gate, master-image gate, and delivery-image gate. A later gate never cancels an earlier failure.

## Contents

- Failure codes
- Manifest gate
- Master-image gate
- Delivery-image gate
- Selective recovery
- QA report

## Failure Codes

| Code | Meaning |
|---|---|
| `MANIFEST` | Missing or inconsistent production contract |
| `FIDELITY` | Product lock, option, component, geometry, or material mismatch |
| `SOURCE_TEXT` | Supplier overlay, watermark, unintended foreign marketing text, page number, or internal code remains |
| `TEXT` | Approved Korean copy is missing, altered, broken, misspelled, or unreadable |
| `LAYOUT` | Crop, hierarchy, safe area, balance, or mobile composition fails |
| `VISUAL_SYSTEM` | Palette, type, grid, lighting, shadow, or product scale drifts |
| `CHANNEL` | Copy density, cut order, final specification, or channel rule fails |
| `COMPLIANCE` | Unsupported or risky claim, missing required notice, or invented fact |
| `TECH` | Wrong file type, dimensions, ratio, color mode/profile, metadata, or progressive setting |
| `COMPRESSION` | File exceeds limit or visible encoding damage appears |
| `SCOPE` | A protected region or cut changed, or an unrequested file entered delivery |
| `EDIT_SCOPE` | A precision edit changes an element outside the approved edit contract or imports an unauthorized reference element |

## Gate 1: Manifest

Require:

- exact channel and cut count
- product lock and source IDs
- one shared visual system
- exact approved Korean copy
- unique sequential output names
- channel-correct final cut
- detail and main technical contracts
- main-image records exactly matching the requested or approved scope; an empty list is valid when no main image was requested
- zero added text in every main image; only genuine physical product/package print may remain when removal would falsify the source

Run `scripts/validate_production_manifest.py`. Then visually/factually compare the manifest with the approved plan; schema validity does not prove truth.

## Gate 2: Master Images

Review every master before optimization.

### Precision-edit scope

When `precision-edit-mode.md` applies:

- compare the revision with the exact base asset, not only with the prompt
- confirm the requested target changed and every preserve-lock element remained unchanged
- inspect product geometry, color, material, position, crop, background, copy, typography, tables, labels, options, canvas, and neighboring regions as applicable
- verify that reference images contributed only their authorized roles from `reference-image-roles.md`
- assign `EDIT_SCOPE` for any unapproved collateral change even when the requested correction succeeded
- keep unaffected cuts and files outside regeneration and delivery

### Product fidelity

- Compare silhouette, proportions, sections, seams, perforations, pattern, surface, components, package, and true option color with source IDs.
- Check hand/body contact, installation direction, and physical plausibility.
- Reject generic substitute products and invented parts.
- Compare orientation, exact counts, fixed and moving parts, joints, contact points, use sequence, and option differences with the structure evidence matrix.
- For revisions, compare every protected region and protected cut with the approved input. Any unapproved change is `SCOPE`.

### Text and source language

- Transcribe rendered Korean and compare it character-for-character with approved copy.
- Review at 100% and at 375px preview width.
- Remove supplier overlays, watermarks, prices, page numbers, internal codes, and unintended Chinese/English marketing text.
- Preserve genuine physical package print only under the source-text rules.

### Layout and visual system

- Check headline hierarchy, text-safe area, product prominence, crop, balance, alignment, spacing, and background calmness.
- Compare palette, type mood, lighting direction, shadow, product scale, card treatment, and motifs with the manifest.
- Confirm channel density and final-cut order.

### Compliance

- Trace every claim, number, certification, review, ranking, ingredient, origin, and effect to user evidence.
- Mark missing evidence `확인 필요`; do not allow the image to imply certainty.

## Gate 3: Delivery Images

Run `scripts/validate_delivery_images.py`, then visually compare each optimized JPG with its approved master.

### Objective checks

- Detail: JPEG, progressive, RGB/sRGB, exactly 1080x1920, no more than 1,000,000 bytes.
- Main: JPEG, RGB/sRGB, exactly 1000x1000, no more than 1,000,000 bytes, white-background warning check.
- No EXIF, XMP, comment, or unrelated metadata.
- Correct file count and filenames.
- Exact match between the approved delivery-file list and the actual delivery directory; no extra ZIP, gallery, main image, or unchanged cut.

### Visual compression checks

Inspect at 100% and mobile preview:

- Hangul: broken strokes, filled counters, colored edge bleed, halos, or reduced contrast
- gradients: banding, contour steps, or dirty blocks
- leather/fabric/wood: lost grain, waxy smoothing, false texture, or moire
- stitching: discontinuity, doubled thread, ringing, or jagged diagonal lines
- perforations/mesh: merged holes, false patterns, moire, or crawling edges
- product outline: halo, stair-step edge, color fringe, clipping, or over-sharpening
- skin and neutral surfaces: color shift, blotching, or posterization

Automated metrics may flag gross degradation but cannot declare Korean, product identity, or material fidelity passed. Require visual approval.

## Selective Recovery

| Failure | Action |
|---|---|
| `MANIFEST` | Correct and reapprove the manifest before generation |
| Local `FIDELITY`, `TEXT`, `SOURCE_TEXT`, `LAYOUT`, `CHANNEL`, or `COMPLIANCE` | Regenerate only the failed cut with the retry block |
| Shared product-lock error | Update/reapprove the lock and recheck every affected cut |
| Shared `VISUAL_SYSTEM` error | Correct the token and recheck all cuts produced from it |
| `TECH` only | Re-run deterministic optimization/validation for the affected file |
| `COMPRESSION` only | Re-optimize from the master; if quality 72 still fails, simplify or regenerate the master |
| Missing fact/evidence | Pause the affected claim or mark it `확인 필요`; never generate around the gap |
| `SCOPE` | Restore protected content, remove extra delivery files, and recheck the complete edit lock |
| `EDIT_SCOPE` | Restore from the unchanged base asset and retry only the approved target under the same edit contract |

Preserve unaffected approved cuts. A retry must reuse the same source IDs, product lock, exact copy, visual tokens, role, and filename unless the user approves a change.

## QA Report

Record for every cut:

- filename and source IDs
- master status and failure codes
- retry count
- exact copy status
- product fidelity status
- visual-system status
- channel/compliance status
- delivery dimensions, bytes, quality, subsampling, RGB/sRGB, progressive, and metadata status
- 100% visual status and 375px preview status
- final disposition: `pass`, `regenerate`, `reoptimize`, or `confirm`

Build the gallery only from files whose technical validation passed. Display unresolved visual status as `확인 필요`, never as an automatic pass.
