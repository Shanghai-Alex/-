# Visual System

Lock one visual system before parallel generation. Store it in the production manifest and reuse it without reinterpretation for every cut and retry.

## Visual Token Set

| Token | Required decision |
|---|---|
| palette | One neutral base, one primary, and at most one accent unless option colors require more |
| type mood | Practical sans, editorial premium, soft lifestyle, technical, or another explicit direction |
| hierarchy | Headline, subcopy, label, proof, notice levels |
| grid | Shared outer margins, column logic, alignment anchors, and card radius |
| safe area | Text and critical product boundaries for 1080x1920 |
| product scale | Target occupancy for hero, information, detail, and use cuts |
| background family | Studio, contextual lifestyle, gradient, surface, or flat information background |
| lighting | Direction, softness, contrast, and color-temperature family |
| shadow | Direction, softness, opacity family, and grounding rule |
| imagery | Camera height, lens feeling, depth of field, crop behavior, and retouch level |
| motifs | Repeated line, card, icon, shape, divider, or highlight treatment |

## 1080x1920 Baseline

Use these as quality-safe defaults, then adapt for the product:

- Keep critical text at least 72px from left and right and 96px from top and bottom.
- Use an 8px base spacing rhythm; prefer multiples such as 24, 32, 48, 64, 72, and 96.
- Use one main alignment system per page: centered, left editorial, or split-grid. Do not drift between all three without a deliberate sequence.
- Keep the hero product at roughly 55-75% of the primary visual area.
- Keep information-cut product visuals at roughly 40-65% so text does not compete with the product.
- Keep detail crops large enough to show the promised feature without relying on a tiny circular inset.
- Reserve at least 12% quiet area around the headline block and keep copy away from busy texture.
- For a separately requested text-free background asset, an upper 25-35% quiet zone may be used as a starting composition when suitable. It is not a fixed rule for completed detail cuts; adapt to product geometry, approved copy, cut role, and mobile QA.
- Use one corner-radius family and one shadow family throughout the sequence.

These values are design defaults, not marketplace policy. Override them only when the product or approved style materially benefits and the mobile preview still passes.

## Palette

- Derive the base palette from the product and channel, not from arbitrary trends.
- Keep text/background contrast strong; aim for at least 4.5:1 for body-sized text and 3:1 for large display text.
- Use accent color for one priority level, not every label.
- Preserve true product color. Apply color grading to the scene without recoloring the product.
- Record exact HEX targets for graphic elements and a neutral white/gray reference for visual QA.

## Lighting and Material

- Choose one dominant light direction for the sequence.
- Keep shadow direction and softness consistent across parallel workers.
- Use controlled specular highlights to describe glossy, metallic, glass, leather, coated, or translucent surfaces.
- Preserve microtexture where it proves material quality; do not over-smooth leather, fabric, wood, grain, stitching, or perforation.
- Avoid aggressive sharpening, fake HDR, crushed blacks, clipped highlights, and incompatible color temperatures.

## Typography and Information Blocks

- Apply the sizes and density rules in `mobile-korean-layout.md`.
- Use no more than two font families and usually one family with weight contrast.
- Keep headline placement consistent across adjacent cuts unless a deliberate rhythm change is specified.
- Align cards, icons, labels, and dividers to the shared grid.
- Prefer a small number of large, readable information blocks over many decorative chips.

## Sequence Rhythm

Create variety without losing identity:

1. Alternate full-bleed visual cuts with cleaner information cuts.
2. Repeat palette, type hierarchy, margins, and motifs.
3. Change camera distance or composition between adjacent cuts to avoid repetition.
4. Keep the product's scale progression intentional: hero, context, proof, detail, use, options, specification.
5. End on a calmer factual specification layout for Coupang and wholesale.

## Consistency Failure

Assign `VISUAL_SYSTEM` when a cut drifts in palette, type mood, margins, lighting, shadow, card treatment, or product scale without approval. Recheck every cut produced from the same incorrect token. Do not solve global drift by patching only the most obvious cut.
