# Image Production Workflow

Use this after the user approves a cut plan and chooses image generation.

## Parallel Generation

Generate images through simultaneous parallel agents by default. The purpose is to reduce waiting time by starting all cut-production work before waiting for any single cut to finish. Use the maximum concurrency the environment supports.

1. Fix the approved cut count first.
2. The main agent is the coordinator only: it splits work, starts workers, collects outputs, runs QA, and builds the final gallery.
3. Create one independent image-generation agent/job per cut by default: `cut-01`, `cut-02`, ..., `cut-N`.
4. Give each cut agent only its assigned cut copy, layout, style template, product photo reference, and required output filename.
5. Start all available cut agents/jobs at the same time when the environment supports parallel agents or parallel tool calls.
6. Do not wait for `cut-01` before launching `cut-02`; launch every possible cut worker first, then collect results.
7. If the environment has a worker/tool limit, run the largest supported batch and immediately launch the next waiting cut when one slot finishes. Keep the workflow parallel, not one-by-one.
8. Each cut job must stay inside its assigned ownership. A worker for `cut-04` must not rewrite or regenerate `cut-03`.
9. If the approved plan marks a product photo as `재생성 권장`, the cut job must use that photo as a reference only and generate a cleaner ecommerce-ready product visual with improved lighting, background, crop, and composition.
10. Reference-based regeneration must preserve visible product shape, color, package structure, and readable labels, but must not invent unreadable labels, certifications, ingredients, or claims.
11. Do not merge cuts into one tall image unless the user explicitly asks.
12. Collect all outputs before final delivery.

If the environment cannot truly run image jobs in parallel, keep the job design parallel and explain only if needed; do not change the required output count or collapse multiple cuts into one image.

## Canvas Ratio

- Generate every final cut as a vertical 9:16 ecommerce detail-page image.
- Acceptable sizes include 1080x1920, 900x1600, and 864x1536.
- If a generated cut is not 9:16, mark it as failed and regenerate that cut.
- Wholesale detail pages still use 9:16, but with fewer words and more product/photo area.
## Korean Text QA

After all images are generated, review every cut against the approved `이미지 내 삽입 문구`.

Fail and regenerate a cut if:

- Korean text is missing.
- Hangul is broken, garbled, or unreadable.
- Text is translated to English or replaced with nonsense.
- Approved wording changed materially.
- Text is too small for mobile reading.
- Information claims conflict with provided facts or use unverified claims.

Regeneration prompt rule:

- Repeat the exact Korean text.
- Reduce the number of text blocks if needed.
- Use larger type.
- Simplify the layout.
- Explicitly state that Korean text must not be changed, translated, or omitted.

## Page Number and Final Detail QA

For 쿠팡 and 도매용 detail images, fail and regenerate a cut when:

- The artwork contains visible page numbers or page indicators such as `1/7`, `2/7`, `01`, `PAGE`, or `cut` labels.
- Product-detail/specification information appears before the final cut when it should be the closing factual information page.
- The final cut is missing the product-detail/specification summary required for purchase confirmation.

Regeneration direction: remove all page-number text from the image and place product details/specifications only on the final cut.
## Final Main Image Production

After all detail-page cuts are generated, QA is complete, and the HTML review/download page is created, create marketplace main product images as the final task.

Requirements:

- Output format: JPG.
- Output size: exactly 1000x1000 px.
- Background: pure white or clean white.
- Composition: product centered, large, clear, and suitable as a main marketplace image.
- Create one image per color/option.
- Create one additional image that shows all colors/options together.
- Avoid lifestyle props, heavy shadows, badges, long copy, page numbers, watermarks, frames, and unrelated objects.
- Short color labels are allowed only when useful; otherwise keep the main images text-free.
- Name files clearly, for example `main-red.jpg`, `main-black.jpg`, `main-transparent.jpg`, `main-white.jpg`, `main-all-colors.jpg`.
- Include the JPG main images in the final ZIP and final delivery list.

Fail and regenerate a main image if it is not 1000x1000, not JPG, has a non-white background, includes page numbers, includes crowded text, or does not clearly show the product as the main subject.
## HTML Review and Download Page

When generated files are available locally, create an HTML page after all cuts are complete.

Requirements:

- Show cuts sequentially from `cut-01` to `cut-N`.
- Display each image full-width in a mobile-detail-page preview column.
- Include a visible per-cut download link.
- Include a `전체 다운로드` button that triggers all image downloads.
- Include a simple QA status area for each cut: `통과`, `재생성 필요`, or `확인 필요`.

Use the helper script:

```bash
node ecommerce-detail-page/scripts/build-image-gallery.mjs <image-dir> <output-html>
```

Example:

```bash
node ecommerce-detail-page/scripts/build-image-gallery.mjs \
  /Users/firstandre/.codex/generated_images/019e... \
  /Users/firstandre/dev_test_file/detail_page_codex_skill/generated/lipstick/index.html
```

Browser note: some browsers may ask permission before downloading multiple files. Per-cut links must remain visible as fallback.
