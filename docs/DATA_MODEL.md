# Data Model

Benin Gov Wiki uses Markdown for compiled human-readable wiki pages and JSON/JSONL for structured registries, normalized data, verification records, and later automation.

## Core Entities

```text
Actor
Person
Account
Source
Signal
Project
Opportunity
Capability
CactuceReference
Watchlist
ArticleIdea
Brief
FactAssertion
FactCheckResult
EvidenceRecord
```

## Common Frontmatter

```yaml
id:
title:
entity_type:
country: Benin
source_classification:
sensitivity:
internal_authority_status:
public_verification_status:
created_from:
created_at:
updated_at:
public_reuse:
```

Allowed `internal_authority_status` values:

```text
accepted_current_by_project_owner
internal_working_assumption
needs_internal_review
superseded
rejected
```

Allowed `public_verification_status` values:

```text
pending
verified
rejected
outdated
```

## Opportunity Fields

```yaml
relevance_to_cactuce: high | medium | low
urgency: immediate | soon | long_term | historical
confidence: confirmed | probable | weak
mapped_capabilities:
next_action:
lifecycle_status:
```

Allowed opportunity lifecycle values:

```text
detected
under_review
qualified
proposal_candidate
contact_strategy
dismissed
expired
won
lost
```

## Account Registry

`data/registries/accounts.json` stores official and semi-official public communication accounts. It starts empty; do not invent accounts.

Supported account fields:

```yaml
id:
platform: facebook | x | linkedin | website | other
url:
owner_name:
linked_actor_id:
account_type: official_institution | public_official | adviser | agency_leader | partner | press | unknown
verification_status: pending | verified | rejected | outdated
monitoring_priority: critical | high | medium | low
source_classification:
sensitivity:
last_checked:
notes:
```

## People Registry

`data/registries/people.json` stores public people whose official or semi-official communications may produce strategic signals. It starts empty; do not invent people.

Supported people fields:

```yaml
id:
name:
role:
linked_actor_id:
person_type: minister | dg | agency_leader | cabinet_member | adviser | project_coordinator | spokesperson | other
public_accounts:
monitoring_priority:
verification_status:
source_classification:
sensitivity:
notes:
```

## One-Time Fact Checks

Seed data will later be converted into atomic `FactAssertion` records. Each exact assertion is checked once, using a stable ID based on:

```text
source file + original node/link id + field name + field value
```

If verification discovers additional useful data, that data becomes a new assertion instead of mutating the original assertion.
