---
id:
title:
entity_type: account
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

## Summary

## Platform

Supported platform values: `facebook`, `x`, `linkedin`, `website`, `other`.

## Account Type

Supported registry account type values: `official_institution`, `public_official`, `adviser`, `agency_leader`, `partner`, `press`, `unknown`.

Legacy template values from Phase 2 map as follows:

- `official_page` -> `official_institution`
- `public_official_personal_account` -> `public_official`
- `partner_account` -> `partner`

## Associated Person Or Actor

```yaml
owner_name:
linked_actor_id:
```

## Monitoring Priority

Supported values: `critical`, `high`, `medium`, `low`.

## Monitoring Notes

## Public-Source Verification Needed

Verify ownership, official status, platform URL, linked actor/person, and monitoring relevance before marking the account `verified`.

## Facts

## Interpretation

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
