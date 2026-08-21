# Production Manifest

Freeze one production manifest after plan approval and before any parallel image job. Use it as the sole production source of truth.

## Required Shape

Use JSON with this minimum structure:

```json
{
  "schema_version": 1,
  "product": {
    "display_name": "approved customer-facing product name",
    "internal_sku": "optional production-only code",
    "source_images": ["source-01.jpg", "source-02.jpg"],
    "product_lock": {
      "silhouette": "verified description",
      "proportions": "verified description",
      "construction": "verified panels, seams, holes, or pattern",
      "components": "verified count and placement",
      "colors": ["approved option"],
      "surface": "verified material appearance",
      "genuine_print": "allowed visible physical print or none",
      "unknowns": ["facts that must not be invented"]
    }
  },
  "production": {
    "channel": "wholesale|coupang|smartstore|generic",
    "style": "approved style code",
    "cut_count": 7,
    "final_cut_role": "product-detail-specification",
    "visual_system_id": "visual-v1",
    "detail_contract": {
      "master_ratio": "9:16",
      "delivery_width": 1080,
      "delivery_height": 1920,
      "format": "JPEG",
      "max_bytes": 1000000
    },
    "main_contract": {
      "width": 1000,
      "height": 1000,
      "format": "JPEG",
      "max_bytes": 1000000,
      "background": "white for catalog images; realistic use environment for lifestyle-use"
    }
  },
  "visual_system": {
    "palette": ["#HEX"],
    "type_mood": "approved direction",
    "grid": "approved grid",
    "safe_area": "approved safe area",
    "lighting": "approved direction and temperature",
    "shadow": "approved shadow rule",
    "product_scale": "approved occupancy range",
    "background_family": "approved background rule"
  },
  "cuts": [
    {
      "id": "cut-01",
      "role": "hero",
      "source_ids": ["source-01.jpg"],
      "headline": "승인된 정확한 한국어",
      "subcopy": "승인된 정확한 한국어",
      "approved_empty_copy": [],
      "labels": [],
      "composition": "approved composition",
      "prohibited": ["page numbers", "internal SKU", "source overlays"],
      "output": "cut-01.jpg"
    }
  ],
  "main_images": [
    {"option": "black", "source_ids": ["source-01.jpg"], "output": "main-black.jpg"},
    {"option": "all-options", "source_ids": ["source-01.jpg", "source-02.jpg"], "output": "main-all-options.jpg"},
    {"option": "lifestyle-use", "role": "lifestyle-use", "source_ids": ["source-01.jpg"], "use_scene": "approved realistic use scene", "output": "main-lifestyle-use.jpg"}
  ],
  "edit_lock": {
    "target_cuts": [],
    "target_regions": [],
    "requested_changes": [],
    "protected_regions": [],
    "protected_cuts": [],
    "delivery_files": []
  }
}
```

## Locking Rules

- Keep `internal_sku` out of customer-facing copy and prompts except filenames or metadata.
- Keep every cut ID and output filename unique and sequential.
- Match `cut_count` to the number of cut records.
- For wholesale, default to seven cuts and require the final record to use `product-detail-specification`.
- For Coupang and wholesale, require the final record to be the factual specification cut.
- Give every cut at least one verified source ID when photos exist.
- Keep exact approved Korean copy immutable. Reapproval is required before changing it.
- Require both headline and subcopy by default, including wholesale. List `headline` or `subcopy` in `approved_empty_copy` only when the user explicitly removes that field for the cut.
- Reuse the same `visual_system_id` and tokens for all parallel workers and failed-cut retries.
- Make `main_images` match the user-requested or approved scope exactly. Do not add option, all-options, or lifestyle-use records without approval.
- For revisions, require a complete `edit_lock`. An empty or ambiguous lock is a manifest failure. Workers may not change protected cuts or regions.
- Make the actual delivery directory match `edit_lock.delivery_files` exactly for revision work.
- Put unknown facts in `product_lock.unknowns`; never convert them into prompt claims.

## Validation

Run:

```bash
python scripts/validate_production_manifest.py production-manifest.json
```

Do not launch image jobs until validation passes. A technically valid manifest still requires human confirmation that its facts, copy, and product lock match the approved plan.
