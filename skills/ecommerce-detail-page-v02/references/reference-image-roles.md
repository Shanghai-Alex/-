# Reference Image Roles

Use this reference to decide what may be extracted from each supplied reference image. This document owns reference intent. `photo-analysis.md` owns image quality and crop suitability; `product-fidelity-and-source-text.md` owns product truth and visible text.

## Core Rule

A reference image is not automatically a whole-image reproduction target. Extract only the user-authorized role and prohibit transfer of unrelated products, brands, copy, logos, watermarks, seller graphics, and unsupported claims.

## Role Lock

Assign one or more roles to every reference that influences production:

| Role | May guide | Must not establish by itself |
|---|---|---|
| product truth | Visible shape, construction, components, true option color, genuine print | Hidden geometry, unreadable text, missing parts, unsupported specifications |
| composition | Camera angle, crop logic, focal hierarchy, product placement | Another product's form, branding, or claims |
| background | Setting, surface, depth, environmental context | Product facts or copied promotional objects |
| palette or lighting | Scene tone, light direction, contrast family | Recoloring the real product |
| layout | Grid, spacing, information-block relationship | Exact competitor copy, badges, or brand system |
| type mood | Practical, editorial, soft, technical, or premium feeling | Font piracy, copied wording, or unreadable decorative text |
| pose or interaction | Safe pose intent, hand placement logic, use orientation | Reference person's identity, face, tattoos, or unique clothing marks |
| information flow | Order of buying questions or proof types | Unsupported evidence, certifications, reviews, or measurements |

For each reference, record:

```text
reference ID:
authorized roles:
extract:
do not extract:
may establish product facts: yes/no/limited
uncertainty:
```

## Precedence

- The user's current instruction determines the authorized role.
- Supplied product photos and verified facts outrank style references for product appearance.
- An aesthetic reference cannot override the product lock, approved copy, channel rules, or output contract.
- When two references conflict, do not blend them silently. Choose by the approved role or ask one focused question when the choice materially changes the result.

## Person and Pose

Use only safe pose intent, camera logic, and plausible product interaction. Replace the visible person's identity. Reject copied faces, distinctive identity signals, impossible anatomy, floating contact, or product deformation.

## QA

During master QA, compare the result against both lists:

- every authorized reference element was used only as approved
- every prohibited or unrelated reference element stayed out

Use `FIDELITY` for product-lock drift, `SOURCE_TEXT` for copied supplier or promotional text, `COMPLIANCE` for unsupported claims, and `EDIT_SCOPE` when a precision edit imports an unapproved reference element.
