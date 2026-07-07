---
id:
title:
entity_type: opportunity
country: Benin
source_classification:
sensitivity:
verification_status: pending
internal_authority_status:
public_verification_status: pending
created_from:
created_at:
updated_at:
public_reuse:
---

# {{ title }}

## Scoring

```yaml
relevance_to_cactuce:
urgency:
confidence:
mapped_capabilities:
next_action:
lifecycle_status:
```

Allowed lifecycle values: `detected`, `under_review`, `qualified`, `proposal_candidate`, `contact_strategy`, `dismissed`, `expired`, `won`, `lost`.

## Opportunity Summary

## Related Actors

## Related Signals

## Evidence

## Interpretation

## Cactuce Capability Mapping

Reference one or more capability pages from `wiki/capabilities-map/` in `mapped_capabilities`.

Suggested capability references:

- `wiki/capabilities-map/govtech.md`
- `wiki/capabilities-map/application-services.md`
- `wiki/capabilities-map/ai-automation.md`
- `wiki/capabilities-map/data-management.md`
- `wiki/capabilities-map/cybersecurity.md`
- `wiki/capabilities-map/cloud.md`
- `wiki/capabilities-map/training-support.md`

## Next Action

## Open Questions

## Seed-Derived Defaults

Use these defaults for records derived from `datawarehouse_v2.html`:

```yaml
internal_authority_status: accepted_current_by_project_owner
verification_status: pending
public_verification_status: pending
source_classification: INTERNAL_CONTEXT
sensitivity: INTERNAL_ANALYSIS
public_reuse: forbidden_until_publicly_verified
created_from: raw/internal/seed-maps/datawarehouse_v2.html
```
