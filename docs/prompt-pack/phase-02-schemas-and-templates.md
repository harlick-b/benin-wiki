# PHASE 2 — IMPLEMENTATION — Schemas and markdown templates

Implement structured schemas and markdown templates.

Before starting:

1. Run `git status`.
2. Inspect existing schema/template conventions.
3. Do not overwrite without preserving user changes.

Create JSON schemas:

```text
data/schemas/actor.schema.json
data/schemas/person.schema.json
data/schemas/account.schema.json
data/schemas/source.schema.json
data/schemas/signal.schema.json
data/schemas/project.schema.json
data/schemas/opportunity.schema.json
data/schemas/watchlist.schema.json
data/schemas/cactuce-reference.schema.json
data/schemas/article-idea.schema.json
data/schemas/brief.schema.json
```

Create markdown templates:

```text
wiki/_templates/actor.md
wiki/_templates/person.md
wiki/_templates/account.md
wiki/_templates/source.md
wiki/_templates/signal.md
wiki/_templates/project.md
wiki/_templates/opportunity.md
wiki/_templates/watchlist.md
wiki/_templates/cactuce-reference.md
wiki/_templates/article-idea.md
wiki/_templates/weekly-brief.md
wiki/_templates/actor-brief.md
```

Mandatory common frontmatter for wiki pages:

```yaml
id:
title:
entity_type:
country: Benin
source_classification:
sensitivity:
verification_status:
created_from:
created_at:
updated_at:
public_reuse:
```

Allowed `source_classification` values:

```text
PUBLIC_SOURCE
EARLY_SIGNAL
INTERNAL_CONTEXT
INTERNAL_ANALYSIS
CONFIDENTIAL_CACTUCE
RESTRICTED
```

Allowed `verification_status` values:

```text
pending
partially_verified
verified
outdated
rejected
```

Allowed `public_reuse` values:

```text
allowed
allowed_with_review
forbidden_until_verified
forbidden_confidential
```

Opportunity schema must include:

```yaml
relevance_to_cactuce: high | medium | low
urgency: immediate | soon | long_term | historical
confidence: confirmed | probable | weak
mapped_capabilities:
next_action:
lifecycle_status:
```

Opportunity lifecycle values:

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

Person/account schemas must support:

* ministers
* DGs
* agency leaders
* cabinet members
* advisers
* public officials
* associated strategic people
* official pages
* public official personal accounts
* partner accounts

At the end, report:

1. Schemas created.
2. Templates created.
3. Validation gaps.
4. Next recommended phase.

---

