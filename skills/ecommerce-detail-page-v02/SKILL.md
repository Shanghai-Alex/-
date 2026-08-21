---
name: ecommerce-detail-page-v02
description: Create, revise, and visually QA Korean mobile-first ecommerce detail pages in the Choi project style. Use for requests such as "상세페이지 제작 0.2", "도매용 7컷", "쿠팡 상세페이지", "상품 상세이미지", or "메인이미지 제작" when strict product-structure fidelity, scoped revisions, concise Korean copy, and exact delivery scope matter. Preserve verified product geometry and options, produce 1080x1920 detail JPGs and requested 1000x1000 main JPGs, and keep every delivery file at or below 1,000,000 bytes.
---

# 상세페이지 제작 0.2

## Mission

Produce sales-ready Korean ecommerce images in the Choi project style while preserving the real product's geometry, options, color, and use logic. Reduce revision cycles by locking evidence before generation, limiting every revision to its approved scope, visually checking the actual final images, and delivering only the files the user requested.

## Resource Router

Read only the resources needed for the current phase. Each detailed rule has one canonical owner.

| Phase | Canonical resource | Read when |
|---|---|---|
| Intake | [intake-flow.md](references/intake-flow.md) | Information is missing or the user has not selected a mode |
| Photo selection | [photo-analysis.md](references/photo-analysis.md) | Any product or reference photos are supplied |
| Reference intent | [reference-image-roles.md](references/reference-image-roles.md) | A supplied image is meant to guide only selected visual or pose elements |
| Product lock and source text | [product-fidelity-and-source-text.md](references/product-fidelity-and-source-text.md) | Before planning prompts or generating from references |
| Precision edit | [precision-edit-mode.md](references/precision-edit-mode.md) | The user asks to change only a named element, cut, region, or file |
| Production manifest | [production-manifest.md](references/production-manifest.md) | Before launching parallel image jobs |
| Category facts | [category-checks.md](references/category-checks.md) | After the category is known |
| Persuasion sequence | [cut-structure.md](references/cut-structure.md) | When selecting or arranging cuts |
| Cut prompt recipes | [cut-prompt-recipes.md](references/cut-prompt-recipes.md) | Internally after plan approval; never expose in the planning answer |
| Visual system | [visual-system.md](references/visual-system.md) | Before finalizing tone and before any image generation |
| Mobile Korean layout | [mobile-korean-layout.md](references/mobile-korean-layout.md) | When writing copy, planning layouts, and reviewing rendered text |
| Channel differences | [channel-layout-rules.md](references/channel-layout-rules.md) | For Coupang, wholesale/B2B, Smart Store, or channel-specific work |
| Style selection | [style-templates.md](references/style-templates.md) | Before the cut plan |
| Choi project style | [choi-style-profile.md](references/choi-style-profile.md) | For every 0.2 detail-page or main-image request |
| Personal style | [choi-style-guide.md](references/choi-style-guide.md) | The user asks for the established Choi style or a consistent house style |
| Plan format | [output-template.md](references/output-template.md) | When producing the approval plan |
| Copy safety | [copy-compliance.md](references/copy-compliance.md) | Before approval and again before delivery |
| Generation and delivery | [image-production-workflow.md](references/image-production-workflow.md) | After approval |
| QA and selective recovery | [qa-gates-and-recovery.md](references/qa-gates-and-recovery.md) | During master QA, delivery QA, or regeneration |

## Non-Negotiables

- Inspect supplied photos before planning. Treat visible product shape, proportions, panel count, pattern, perforations, seams, colors, components, package structure, and readable labels as source-of-truth facts.
- Before depicting use, installation, opening, attachment, or movement, identify the fixed parts, moving parts, contact points, orientation, and end state from evidence. If that explanation cannot be completed, request another view or mark the cut as a concept draft.
- For a precision edit, lock the requested change and all preserved elements before editing. A change outside the approved edit scope fails even when the requested element was corrected.
- When a supplied image contains a person, replace the person's identity in generated lifestyle imagery while preserving the product, usage intent, and pose logic. Never recreate a recognizable face from the reference.
- Do not generate final images before showing a cut plan and receiving approval. Planning output uses compositions and ASCII wireframes, not final internal prompts.
- Render only the approved Korean copy. A cut with missing, broken, translated, substituted, or materially changed text fails.
- Do not expose source-site promotional overlays, Chinese or English marketing text, watermarks, page numbers, or internal SKU/model codes such as `CR1-1010-01`. Preserve genuine product/package print only when it is readable, factual, and intentionally visible.
- Apply every user-requested exclusion phrase globally. Remove an excluded brand, store, seller, or campaign phrase from headlines, subcopy, labels, specification text, and final artwork.
- Never invent brand names, certifications, ingredients, origin, reviews, rankings, prices, delivery promises, test results, sales data, medical effects, or numeric performance claims.
- Require a category-specific compliance review before publishing food, health supplement, cosmetic, medical-device, baby, pet, or other regulated/safety-sensitive products.
- Generate exactly the approved cut count. Use one independent output per cut and do not combine cuts unless the user explicitly asks.
- For revisions, freeze an edit lock containing the target cut, target region, requested change, protected regions, protected cuts, and exact delivery files. Any unapproved change outside that lock is a failure.
- Launch the maximum available parallel cut jobs before waiting. Give each worker disjoint ownership and the same immutable product lock, visual system, exact copy, and output contract.
- Generate every detail cut at exact 9:16. Deliver detail cuts as 1080x1920 progressive JPG and main images as 1000x1000 JPG.
- Keep every delivered file at or below 1,000,000 bytes. Do not lower JPEG quality below 72 or reduce required dimensions to pass the limit.
- The user's requested main-image scope takes precedence. When scope is unspecified, recommend option, all-options, and lifestyle-use images and obtain approval before expanding the deliverable.
- Keep marketplace main images strictly free of added text. Do not add headlines, subcopy, option labels, color names, captions, badges, callouts, logos, page numbers, watermarks, promotional copy, or decorative lettering. Genuine print physically present on the source-of-truth product or package may remain only when removing it would falsify the product.
- Use image generation to correct semantic or visual failures. Deterministic scripts may resize, convert color, remove metadata, encode, inspect, report, and assemble galleries, but must not change copy, claims, layout, or product appearance.
- Do not import or emit third-party promotional or community branding from reference skills.
- Deliver only the requested files. A request for one revised cut does not authorize copying the full set, ZIP, gallery, or main images.

## Defaults

| Decision | Default |
|---|---|
| General mobile page | 12 cuts |
| Simple page | 6 cuts when selected or clearly sufficient |
| High-consideration page | 15 cuts when selected or justified |
| Wholesale/B2B page | Exactly 7 cuts unless the user requests another exact count |
| Sales channel | Channel-neutral mobile ecommerce when unspecified |
| Style | Category-fit recommendation from `style-templates.md` |
| Missing facts | Mark `확인 필요`; never guess |
| Production | One image per cut, maximum parallelism |
| Detail delivery | 1080x1920 progressive JPG, no more than 1,000,000 bytes |
| Main delivery | Requested 1000x1000 JPG set, no more than 1,000,000 bytes; white background for catalog images and a realistic use environment only when a lifestyle image is requested or approved |

## Workflow

### 1. Intake

1. Check whether product photos exist. If attached, do not ask again.
2. Determine the progress mode: precision edit, recommended fast path, guided intake, or wholesale/B2B. When the request names only a specific element, cut, region, or file to change, follow [precision-edit-mode.md](references/precision-edit-mode.md) instead of restarting the new-page intake flow.
3. Confirm or infer category, product name, core features, target customer, optional channel, style, exact cut count, and required facts.
4. Ask only one unresolved choice-based question at a time. Skip answers already provided.
5. Use reasonable recommendations when the user says `추천으로` or `알아서`, but label assumptions and confirmation-needed facts.

Follow [intake-flow.md](references/intake-flow.md) for exact question order and fast-path behavior.

### 2. Source Audit and Product Lock

1. Score every supplied image with [photo-analysis.md](references/photo-analysis.md). Assign `그대로 사용 가능`, `보정 후 사용`, `참고용만 사용`, `재생성 권장`, or `사용 제외` and name the best cut roles.
2. If the available views cannot reliably identify the product, request better photos rather than inventing missing geometry or details.
3. Build the product lock and structure evidence matrix in [product-fidelity-and-source-text.md](references/product-fidelity-and-source-text.md): invariant shape, colors, component count, patterns, seams, holes, front/side/back orientation, joints, fixed and moving parts, use direction, package facts, genuine print, prohibited overlays, and unknowns.
4. Separate verified facts, visual observations, assumptions, and `확인 필요` fields.

### 3. Strategy and Cut Plan

1. Identify the main customer problem, strongest verified buying reason, likely objection, and proof available.
2. Read [choi-style-profile.md](references/choi-style-profile.md), then lock one category-fit visual system: neutral base, one controlled accent, type hierarchy, grid, safe area, lighting, shadow, product scale, background family, and repeated motifs.
3. Arrange cuts with [cut-structure.md](references/cut-structure.md) and channel precedence from [channel-layout-rules.md](references/channel-layout-rules.md).
4. For Coupang and wholesale pages, the final cut is the factual product-detail/specification cut. Planning may number cuts; final artwork may not show those numbers.
5. Write concise Korean copy using [mobile-korean-layout.md](references/mobile-korean-layout.md). Do not shorten approved long legal wording without reapproval.
6. Produce the plan with [output-template.md](references/output-template.md), including per-cut purpose, exact copy, source photo, composition, ASCII wireframe, fact basis, QA target, and only the requested or approved main-image set.
7. Ask whether to generate or revise. Do not reveal internal production prompts in the planning answer.

### 4. Production Manifest

After plan approval, freeze one manifest using [production-manifest.md](references/production-manifest.md). It must contain:

- product lock and source image IDs
- channel, style, exact cut count, and final-cut role
- visual-system tokens shared by all workers
- exact approved Korean copy per cut
- cut recipe, composition, source assignment, prohibited elements, and output filename
- detail and main-image technical contracts
- revision edit lock and exact requested delivery scope when the task is a revision

Validate the manifest with `scripts/validate_production_manifest.py` before launching workers. Do not let individual workers reinterpret shared tokens or product invariants.

### 5. Image Production

1. Build internal prompts from [cut-prompt-recipes.md](references/cut-prompt-recipes.md) and the approved manifest.
2. Launch all possible cut workers before waiting; use one cut per worker and disjoint filenames.
3. Require exact 9:16, product-lock fidelity, approved Korean copy, shared visual tokens, source-text restrictions, no page numbers, and no unapproved SKU in every worker instruction.
4. Collect all masters before final assembly. Do not accept blank templates, placeholder bars, text-safe backgrounds, generic substitute products, or merged tall pages as finished cuts.

### 6. Master QA and Selective Recovery

Run [qa-gates-and-recovery.md](references/qa-gates-and-recovery.md) on every master.

- Check product fidelity, exact Korean copy, source-language overlays, layout, visual-system consistency, channel rules, compliance, crop, and technical ratio.
- Record a failure code and evidence for every failed cut.
- Regenerate only affected cuts when the failure is local.
- If a shared product lock or visual-system token is wrong, recheck every affected cut instead of assuming the failure is isolated.
- Do not mark Korean readability, product fidelity, material texture, or source-text removal as passed from automated metrics alone; visually inspect them.

### 7. Delivery Optimization and QA

1. Optimize approved masters with `scripts/optimize_delivery_images.py` into a separate delivery directory.
2. Validate the delivery directory with `scripts/validate_delivery_images.py`; require exact type, dimensions, progressive JPEG, RGB/sRGB, metadata policy, and byte limit.
3. Compare master and delivery at 100% zoom and a 375px-wide mobile preview. Check Korean strokes, gradients, leather grain, stitching, perforations, product edges, halos, ringing, block artifacts, and color shift.
4. Re-optimize only `TECH` or `COMPRESSION` failures. Regenerate from the approved prompt when the visual source itself is defective.
5. Build the HTML gallery from the validated delivery directory with `scripts/build-image-gallery.mjs` and its QA report.

### 8. Main Images

After detail delivery QA, and only within the approved main-image scope:

1. Create exactly the requested or approved main-image set. Do not add option, all-options, or lifestyle images merely because they are technically possible.
2. For catalog main images, use a pure or clean white background, center the complete product, keep balanced margins, and allow only a subtle grounding shadow.
3. For the lifestyle-use main image, preserve the product lock, show a plausible and safe real-use action or installed state, keep the product clearly recognizable and prominent, and derive the setting from verified product use rather than inventing unsupported functions. If a person appears, use a non-identifiable generated person and visually check anatomy, grip, contact, installation, and use logic.
4. Do not add any text to any main image. Prohibit headlines, subcopy, option labels, color names, captions, badges, callouts, logos, page numbers, watermarks, promotional copy, decorative lettering, and internal codes. Preserve only genuine print physically present on the source-of-truth product or package. The lifestyle-use image may include only relevant environmental objects needed to communicate authentic use; unrelated decorative props are prohibited.
5. Optimize and validate each main JPG at exactly 1000x1000 and no more than 1,000,000 bytes. Treat the white-background warning as not applicable to the lifestyle-use image and record its background/use-scene QA visually.

## Wholesale Seven-Cut Mode

Use this exact default sequence for wholesale/B2B unless the user approves another exact count:

1. Main product and product name
2. Buyer problem or use context
3. Core function
4. Material or construction proof
5. Use, installation, or handling
6. Options, comparison, or practical benefit
7. Final product details and specifications

Keep one headline, one subcopy, and two to four short factual labels per cut. Reduce storytelling, repeated CTA, unsupported popularity language, and decorative copy. Include configuration or origin only when verified and requested.

## Output Contract

- Answer in Korean.
- Provide category/context, photo analysis when applicable, strategy, exact cut plan, shared visual system, and compliance/quality notes.
- Distinguish verified facts, assumptions, and confirmation-needed items.
- End the planning stage with one choice: generate, revise, or add information.
- At final delivery, report only the requested delivery files with filename, image type, dimensions, byte size, technical validation status, visual QA status, and unresolved confirmation items.
- Deliver only the files in the user's approved scope. A one-cut or one-file revision does not authorize regenerating or packaging unaffected outputs.

## Completion Gate

Before delivery, verify all of the following:

- The exact approved cut count exists and the channel-specific final-cut rule is satisfied.
- Every cut matches the product lock, approved Korean copy, and shared visual system.
- No customer-facing image contains page numbers, unapproved internal codes, source-site overlays, watermarks, or unintended foreign marketing text.
- Claims are supported; risky or fabricated statements are absent.
- Every failed cut has a recorded disposition and only approved outputs enter the delivery directory.
- Detail images are 1080x1920 progressive JPG; main images are 1000x1000 JPG; every file is no more than 1,000,000 bytes.
- Compression did not damage text, gradients, materials, stitching, perforations, or product edges.
- The sequential gallery uses validated delivery files and exposes per-cut plus all-download actions.
- The main-image set exactly matches the user's requested or approved scope.
- Every main image contains zero added text; any headline, option label, color name, caption, badge, callout, logo, page number, watermark, or promotional lettering is a failure.
