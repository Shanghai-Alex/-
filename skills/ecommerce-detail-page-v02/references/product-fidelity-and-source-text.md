# Product Fidelity and Source Text

Use this reference before planning prompts, parallel generation, and every visual QA pass.

## Product Lock

Create one immutable product lock from supplied photos and verified facts. Record only visible or user-confirmed properties.

| Lock field | Record |
|---|---|
| silhouette | Overall outline, curves, corners, openings, and orientation |
| proportions | Relative width, height, depth, thickness, and section lengths |
| construction | Panel count, folds, seams, stitching paths, perforation pattern, fasteners, and joins |
| components | Exact count, shape, position, and attachment of included parts |
| colors/options | Approved option names and reference photo for each color |
| surface | Material appearance, grain, gloss, translucency, weave, print, and finish |
| package | Box, pouch, label, bottle, cap, seal, and readable package facts |
| genuine print | Brand or legally relevant text visibly printed on the real product/package |
| unknowns | Occluded, blurry, unreadable, or missing properties that must not be invented |

## Structure Evidence Matrix

Before generating any cut that shows use, installation, opening, attachment, or movement, record:

| Evidence field | Required decision |
|---|---|
| orientation | Front, side, back, top, bottom, and asymmetric direction |
| count lock | Exact holes, tiers, panels, straps, buttons, joints, and included components |
| fixed parts | Parts that never move or detach in normal use |
| moving parts | Parts that bend, rotate, slide, open, close, press, or detach |
| connection | Where and how parts meet, continue, or remain unbroken |
| contact points | Where a hand, body, wall, door, pet, tool, or accessory touches the product |
| use sequence | Start state, user action, movement direction, and end state |
| option differences | Geometry, component, pattern, size, or color differences between options |

Assign source IDs to every critical field. A general hero image is not sufficient evidence for an occluded joint or reverse side. If evidence conflicts, stop the affected cut and mark it `확인 필요`.

Assign a stable source ID to each image and cite the source IDs used by every cut. Do not let a worker infer product details from a different option or unrelated reference.

## Invariant Rules

- Preserve the product lock across hero, detail, use, option, specification, and main images.
- Preserve component counts. Do not add buttons, straps, buckles, vents, handles, panels, packages, or accessories.
- Preserve option-specific color and pattern. Do not blend colors between source photos.
- Preserve recognizable seam, perforation, logo, and edge geometry when those details are visible.
- Do not mirror asymmetric products unless the mirror result remains factually correct.
- Treat exact hole, tier, panel, strap, joint, and component counts as numeric invariants when visible or user-confirmed.
- Do not infer an opening from a side snap, a removable part from a seam, or a moving part from a fixed connection.
- Do not beautify by changing the product category, mechanism, thickness, fit, scale, or material.
- Use a scale cue only when the reference or verified dimensions support it.
- If the product is too occluded or low resolution to lock a critical property, request another view or mark the affected output as a concept draft.

## Person and Lifestyle References

- Replace the identity of any visible reference person with a different generated model.
- Preserve only the product interaction, safe pose intent, camera logic, and usage context.
- Do not copy a recognizable face, tattoo, unique clothing mark, or other identity signal.
- Keep body-product contact physically plausible. Reject floating, clipping, fused fingers, impossible joints, or product deformation caused by the pose.

## Source Text Classification

Classify visible source text before generation:

| Type | Action |
|---|---|
| Source-site promotional overlay, banner, badge, watermark, page number, price, or Chinese/English marketing copy outside the product | Remove and never reproduce |
| Internal SKU, supplier code, filename, or model code not approved for customer display | Keep only as production metadata |
| Genuine readable print on the actual product or package | Preserve only when intentionally visible and factually accurate |
| Genuine print that is unreadable or partially occluded | Do not reconstruct or translate; crop away, blur naturally, or request a clearer source |
| Approved Korean sales copy | Render exactly as approved |
| Legally required foreign-language package print | Preserve as part of the physical package unless the user supplies an approved localized package asset |

Do not erase genuine package information merely because it is foreign. Remove unrelated source-site overlays and marketing graphics. When the distinction is uncertain, mark it `확인 필요` before final production.

## Text Policy by Asset Type

Use this section as the canonical owner for whether text is allowed. Do not replace these distinctions with a universal `no text` rule.

| Asset type | Text policy |
|---|---|
| Completed detail-page cut | Render only the exact approved Korean copy; preserve approved genuine physical print under the classification above |
| Separately requested background or visual asset | Generate without added text when it will receive copy later; keep the asset clearly separate from the completed detail deliverable |
| Marketplace main image | Add no headline, option label, color name, badge, callout, logo, page number, watermark, promotional copy, or decorative lettering |
| Genuine product or package print | Preserve only when readable, factual, intentionally visible, and removal would falsify the source product or package |
| Supplier or source-site overlay | Remove; never treat it as approved customer-facing copy |

The user's request for text in one asset type does not override a stricter channel rule for another asset type. In particular, a text-bearing detail cut does not authorize text on a marketplace main image.

## Fidelity Prompt Block

Include this internal block in every cut prompt, adapted to the actual product lock:

```text
PRODUCT LOCK — immutable:
- source image IDs: [...]
- silhouette and proportions: [...]
- components and count: [...]
- seams/pattern/perforations: [...]
- option color/material: [...]
- genuine print allowed: [...]
- unknown or prohibited invention: [...]

Preserve every locked property. Do not add, remove, merge, mirror, recolor, or redesign product parts.
Remove supplier-site overlays, watermarks, page numbers, prices, and unapproved Chinese/English promotional text.
```

## Fidelity Failure

Assign `FIDELITY` failure when any locked property changes, a component count differs, an option color drifts, a material becomes another material, or the product no longer matches the source. Assign `SOURCE_TEXT` when prohibited overlays or unintended foreign promotional text remains.

Regenerate the affected cut using the same source IDs and a stricter lock. If the lock itself was incomplete, update and reapprove the manifest, then recheck every cut affected by that shared property.
