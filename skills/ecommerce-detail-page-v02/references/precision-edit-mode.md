# Precision Edit Mode

Use this reference when the user asks to change only a named element, region, cut, or file in an existing ecommerce asset. This mode owns edit-scope locking and preservation rules. Product truth remains owned by `product-fidelity-and-source-text.md`; final QA codes remain owned by `qa-gates-and-recovery.md`.

## Activation

Activate precision edit mode for requests such as:

- delete or replace one phrase
- change only the product, background, color, option, table field, or model
- revise one named cut while keeping the rest of the set
- preserve the existing design and correct a localized defect

Do not restart the full-page intake or regenerate unaffected cuts unless the user expands the scope.

## Edit Contract

Before editing, record this contract from the latest user instruction and the chosen base image:

| Field | Record |
|---|---|
| base asset | Exact source file or approved image being edited |
| edit target | Named text, object, region, property, or cut that may change |
| preserve lock | Every element that must remain unchanged |
| delete | Elements that must disappear |
| add | Elements explicitly authorized to appear |
| prohibited change | Likely collateral changes that would fail the edit |
| output scope | Exact files or cuts to produce and deliver |
| acceptance test | Observable difference required for success |

If the base asset or edit target is ambiguous, inspect available files first. Ask one short question only when choosing the wrong base or target would materially change the result.

## Preserve Lock

Unless the user explicitly changes them, preserve:

- product silhouette, proportions, construction, component count, color, material appearance, angle, scale, position, and crop
- background, lighting, shadow, composition, spacing, and decorative structure
- existing approved copy, font mood, type hierarchy, line breaks, alignment, and color treatment
- tables, labels, dimensions, options, notices, and specification values
- canvas size, file role, filename convention, and set membership

The user may authorize a narrower or broader preserve lock. The current instruction controls the scope; do not convert a one-product correction into a universal product rule.

## Text and Asset Scope

Apply the asset-specific text policy in `product-fidelity-and-source-text.md`. In particular:

- a requested phrase deletion applies only to the approved customer-facing scope unless the user explicitly makes it global for the current job
- a detail-page edit may retain approved Korean copy
- a marketplace main image remains free of added text
- genuine product or package print is not editable sales copy and must not be silently reconstructed or removed

## Production and Recovery

1. Keep the original or approved base asset unchanged.
2. Produce the revision as a separate candidate.
3. Change only the edit target.
4. Compare the candidate with the base at full size and at the required mobile or marketplace preview.
5. Apply the precision-edit QA in `qa-gates-and-recovery.md`.
6. If the failure is local, retry only the affected file using the same base asset and edit contract.
7. Deliver only the approved output scope. Do not include unaffected cuts merely because they belong to the same set.

## Failure

Assign `EDIT_SCOPE` when the requested correction succeeds but an unapproved product, background, copy, typography, table, option, canvas, filename, or neighboring region also changes. A technically valid output still fails when it violates the preserve lock.

Do not hide collateral changes through resizing, recompression, or a new layout. Restore from the unchanged base and retry the localized edit.
