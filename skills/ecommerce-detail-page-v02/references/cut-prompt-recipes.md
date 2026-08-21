# Cut Prompt Recipes

Use these recipes only after plan approval. Keep final production prompts internal. Build each prompt from the approved manifest rather than improvising from conversation history.

## Contents

- Common prompt envelope
- Hero
- Problem or use context
- Core function
- Material or construction proof
- Use, installation, or handling
- Options or comparison
- Product details and specifications
- Main images
- Retry prompt

## Common Prompt Envelope

Use this order for every detail cut:

1. **Task and role**: state `vertical 9:16 Korean ecommerce detail-page cut` and the cut's persuasion role.
2. **Source IDs**: identify only the approved product reference images.
3. **Product lock**: repeat the immutable shape, proportions, construction, components, option color, and surface.
4. **Composition**: state camera, product occupancy, focal point, background, text zones, and information blocks.
5. **Exact Korean copy**: delimit headline, subcopy, and labels. Require exact rendering without translation or paraphrase.
6. **Visual tokens**: repeat palette, type mood, grid, safe area, lighting, shadow, product scale, and background family.
7. **Source-text policy**: preserve only approved genuine print; remove supplier overlays, watermarks, prices, page numbers, SKU, and unintended Chinese/English promotional text.
8. **Negative constraints**: forbid invented product parts, distorted anatomy, generic substitute products, badges, unsupported claims, and unapproved copy.
9. **Acceptance criteria**: repeat the product, text, layout, channel, and ratio conditions that must pass.

Do not use vague instructions such as `make it premium`. Convert the selected style into concrete palette, lighting, spacing, product scale, and information-density tokens.

## Hero

- Purpose: identify the product and strongest verified benefit in one glance.
- Product: use the cleanest full-product source; preserve complete silhouette.
- Composition: give the product 55-75% visual prominence; use one dominant focal point and clear top copy zone.
- Copy: one headline and one short subcopy; avoid feature lists.
- Proof: show only a visible use context or verified material cue.
- Reject: cropped key components, excessive props, tiny product, multiple competing badges, unsupported superlatives.

## Problem or Use Context

- Purpose: make the customer's relevant inconvenience or desired situation immediately recognizable.
- Product: show the product only when its use clarifies the problem; do not create misleading before/after evidence.
- Composition: one situation, one visual tension, one text hierarchy.
- Copy: describe the situation without fear exaggeration or medical implication.
- Reject: humiliating body language, unsafe use, fabricated statistics, or a problem unrelated to the product.

## Core Function

- Purpose: explain how the product works and why the function matters.
- Product: preserve mechanism, component count, contact points, and physical direction.
- Composition: use a clear close-up, sectional cue, arrow, or two-to-four factual labels only when visually supportable.
- Copy: connect one verified feature to one customer benefit.
- Reject: invented internal structure, fake scientific graphics, unsupported performance numbers, or arrows that contradict operation.

## Material or Construction Proof

- Purpose: reduce uncertainty about surface, build, texture, finish, or craftsmanship.
- Product: use the strongest macro/detail source ID.
- Composition: one large detail crop plus a smaller full-product anchor when needed.
- Copy: name material only when verified; otherwise describe the visible finish neutrally.
- Preserve: grain, weave, stitching continuity, perforation spacing, coating, translucency, and true option color.
- Reject: plastic-to-leather changes, fake fibers, broken seams, repeated texture artifacts, or invented layers.

## Use, Installation, or Handling

- Purpose: show correct placement, sequence, compatibility, or handling.
- Product: preserve orientation and all attachment points.
- Composition: use one clear action or up to three simple steps; keep the product unobstructed.
- Copy: use short verbs and verified cautions.
- People: replace reference identity; preserve plausible hand contact and body-product geometry.
- Reject: impossible installation, floating objects, fused fingers, hidden safety-critical steps, or unverified compatibility.

## Options or Comparison

- Purpose: help the buyer distinguish verified options or practical differences.
- Product: use option-specific sources and preserve each true color/pattern.
- Composition: align scale, angle, crop, lighting, and spacing so options are comparable.
- Copy: use approved option names and factual labels only.
- Reject: missing known options, invented colors, mixed components, inconsistent product scale, or ranking one option without evidence.

## Product Details and Specifications

- Purpose: close the page with factual purchase information.
- Position: use as the final cut for Coupang and wholesale/B2B.
- Composition: combine a clean product or option visual with a compact information grid.
- Include: only verified options, dimensions, material, components, compatibility, use/care, or factual notices relevant to the product.
- Omit: configuration/origin fields that were not provided and requested, repeated emotional copy, and unsupported claims.
- Reject: internal SKU, page number, illegible table text, invented measurements, or the specification cut appearing earlier than the final position.

## Main Images

- Task: create a square marketplace catalog image, not a detail cut.
- Product: use the approved option source and complete silhouette.
- Composition: exact 1000x1000, white background, centered product, balanced margins, subtle grounding shadow only.
- Set: one image per known option plus one all-options image with consistent scale and angle.
- Reject: any added text, including headlines, option labels, color names, captions, badges, callouts, logos, page numbers, watermarks, promotional lettering, or SKU; also reject props, frames, clipped products, or a non-white background. Preserve only genuine print physically present on the source-of-truth product or package.

## Retry Prompt

For a failed cut, reuse the original prompt and append only:

```text
RETRY — preserve all approved content and unchanged visual tokens.
Failure code: [CODE]
Observed failure: [specific evidence]
Required correction: [one precise correction]
Do not alter: product lock, source IDs, exact Korean copy, palette, grid, lighting, output role, or filename.
```

Do not rewrite unaffected prompt sections. If the failure comes from a shared lock or visual token, update the manifest through approval and recheck all affected cuts.
