# Product Photo Analysis and Placement

Use this whenever product photos, supplier images, screenshots, package images, or reference scenes are supplied. Inspect every file before planning.

Before using a reference for composition, background, palette, layout, type mood, pose, or information flow, assign its authorized role with `reference-image-roles.md`. This file continues to own quality, resolution, crop, and placement suitability; it does not authorize copying the whole reference.

## Inventory

Assign a stable source ID and record:

- filename and pixel dimensions
- view: front, side, top, rear, detail, package, label, texture, use, components, scale, or shipping
- option/color represented
- verified visible facts and readable print
- source-site overlays, watermarks, prices, badges, page numbers, and foreign promotional text
- likely crop and best cut roles
- reference role, authorized elements to extract, and prohibited elements when the image is not used solely as product truth

## Ten-Point Score

Score each item from 0 to 2 in five dimensions.

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Product identification | Critical shape/components hidden or ambiguous | Product identifiable but one important property is unclear | Shape, proportions, components, and option are clear |
| Resolution and focus | Pixelated, blurred, or compression-damaged at required crop | Usable only for a smaller crop or as reference | Sharp enough for intended crop and detail proof |
| Color and lighting | Severe cast, clipping, mixed light, or false color | Correctable cast/exposure with reference caution | Neutral, consistent, and option color is trustworthy |
| Crop and background | Product cut off, distorted, cluttered, or no safe crop | Cleanup or tighter role-specific crop required | Complete product, clean separation, useful negative space |
| Facts and detail | Labels/details unreadable or misleading | Some facts/details visible | Required labels, texture, mechanism, or components are readable |

Classify the total:

- **9-10 — 그대로 사용 가능:** use directly after normal color and crop checks.
- **7-8 — 보정 후 사용:** clean background, exposure, perspective, or crop without changing the product.
- **4-6 — 참고용만 사용:** use as product-appearance reference; regenerate a cleaner composition.
- **1-3 — 재생성 권장:** request another source or generate only a clearly labeled concept draft when identity remains reliable.
- **0 or critical ambiguity — 사용 제외:** do not use for product reconstruction or factual proof.

The score does not override a critical failure. Exclude a high-scoring image if it shows the wrong option, an incomplete kit, a misleading angle, or a different product revision.

## Critical Crop and Resolution Rules

- Judge the actual intended crop, not only the original file dimensions.
- Measure the intended crop after rotation and perspective correction. Compare its pixel dimensions with the size that crop will occupy in the 1080x1920 or 1000x1000 delivery image.
- **Up to 1.25x enlargement:** direct use or normal correction may be acceptable when focus and edges remain clean.
- **More than 1.25x and up to 1.75x:** use only for simple, low-detail placement after visual review; do not use as material, stitching, perforation, label, or edge proof.
- **More than 1.75x, or any visible ringing/blocking before enlargement:** request a better source, use the image as coarse reference for faithful regeneration, or exclude it. Do not rescue it with aggressive sharpening.
- Do not use a thumbnail, screenshot, or heavily recompressed marketplace image for fine material, stitching, perforation, print, or edge proof.
- Treat text as unreadable when two reviewers cannot transcribe it identically at 100% zoom. Never reconstruct such text from context.
- Do not claim texture, finish, color, thickness, dimension, or small construction detail that the available pixels cannot show.
- If only low-resolution sources exist, use them to lock coarse silhouette and color only; request detail photos for material and construction cuts.
- Keep generation from inventing missing views. A missing rear, underside, attachment, component, scale cue, or package view remains `확인 필요`.

## Photo Gap Check

Before declaring the set production-ready, check for:

- complete front or hero view
- side/rear/underside views needed to understand geometry
- close-up for material, seams, perforations, labels, controls, or mechanism
- every option/color
- all included components and packaging
- verified scale cue or dimensions
- correct use/installation demonstration
- label, ingredient, caution, certification, or compatibility evidence when category-relevant
- shipping package when delivery condition matters

Request only missing views that materially affect fidelity, claims, or buying information.

## Cut Assignment

- Use the cleanest complete product view for hero and main images.
- Use close-ups only for features visible at that crop resolution.
- Use package/label sources for factual trust or caution, not decorative hero reconstruction.
- Use real option sources for option comparisons and main-image color sets.
- Use usage scenes for context, scale, installation, or handling; replace person identity during generation.
- Keep text away from product edges, faces, hands, labels, mechanisms, and busy texture.
- If lighting may distort an option color, prefer another source or display a color-variation caution.

## Output Table

Include this table in the planning answer when photos exist:

```markdown
| Source ID | 파일/크기 | 확인된 내용 | 점수 | 상태 | 최적 컷 | 금지 용도 | 처리 |
|---|---|---|---:|---|---|---|---|
| source-01 |  |  |  |  |  |  |  |
```

Then list missing views and identify which source becomes the hero, fidelity lock, detail proof, option, use, specification, and main-image source.

## Regeneration Decision

When a source is reference-only or weak, ask one question before final generation:

```text
이 사진은 상품 형태 참고에는 사용할 수 있지만 판매용 완성 이미지로는 품질이 부족합니다.

A. 사진을 기준으로 깨끗한 판매용 이미지 재생성 (추천)
B. 더 좋은 원본 사진 추가
C. 현재 사진을 사용하되 판매용 초안으로 표시
```

Reference-based regeneration may improve lighting, background, crop, and scene. It must preserve the product lock and must not reconstruct unreadable labels, missing components, certifications, ingredients, measurements, or claims.
