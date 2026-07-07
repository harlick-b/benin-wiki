---
id:
title:
entity_type: person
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

## Roles

Supported registry person type values: `minister`, `dg`, `agency_leader`, `cabinet_member`, `adviser`, `project_coordinator`, `spokesperson`, `other`.

Legacy template values from Phase 2 remain useful as role notes: `public_official`, `associated_strategic_person`.

## Associated Actors

## Accounts

Use `public_accounts` to link account registry IDs.

## Monitoring Priority

Supported values: `critical`, `high`, `medium`, `low`.

## Signal Creation Rule

A people-linked post should create a signal only if it contains one of:

- project announcement
- platform launch
- reform
- partnership
- donor meeting
- procurement hint
- ASIN involvement
- digitalization workshop
- training/capacity-building
- cybersecurity/data governance topic
- public-service modernization

Ignore low-value political greetings, ceremonies, generic photos, and non-operational communication unless they reveal a project, actor, partner, budget, reform, or opportunity.

## Public-Source Verification Needed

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
