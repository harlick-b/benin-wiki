# PHASE 4 — IMPLEMENTATION — Priority actor placeholders

Create initial priority actor placeholders.

Before starting:

1. Run `git status`.
2. Inspect existing actor pages.

Create these files if they do not already exist:

```text
wiki/actors/priority/asin.md
wiki/actors/priority/presidency.md
wiki/actors/priority/conseil-des-ministres.md
wiki/actors/priority/ministry-digital.md
wiki/actors/priority/ministry-finance.md
wiki/actors/priority/public-procurement.md
wiki/actors/priority/sgg.md
wiki/actors/priority/seme-city.md
wiki/actors/priority/sbin.md
wiki/actors/priority/aglo.md
wiki/actors/priority/anip.md
wiki/actors/priority/instad.md
```

Every page must include:

```yaml
verification_status: pending
source_classification: INTERNAL_CONTEXT
sensitivity: INTERNAL_ANALYSIS
public_reuse: forbidden_until_verified
created_from: project_doctrine
```

ASIN page must clearly mark:

```yaml
priority_level: critical
strategic_role: digital_contract_gatekeeper
```

But do not claim verified facts without sources.

Each actor page must include these sections:

* Why this actor matters
* Known/possible sectors touched
* Digitalization signals to monitor
* Public-source verification needed
* Social accounts to identify
* Related watchlists
* Cactuce relevance
* Open questions

Create or update:

```text
wiki/00-index/actor-index.md
wiki/00-index/watchlist-index.md
```

Acceptance criteria:

* All priority actor pages exist.
* All are pending verification.
* ASIN is marked critical.
* No unverified claim is phrased as confirmed truth.

At the end, report files created/modified.

---

