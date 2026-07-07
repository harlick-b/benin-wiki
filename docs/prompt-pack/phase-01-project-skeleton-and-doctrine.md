# PHASE 1 — IMPLEMENTATION — Project skeleton and doctrine files

Implement the initial project skeleton.

Before starting:

1. Run `git status`.
2. Inspect existing files.
3. Do not overwrite user work.
4. If a file already exists, update carefully and report the change.

Create this structure:

```text
raw/
  official/
  social/
    facebook/
    x/
    linkedin/
  internal/
    seed-maps/
    cactuce-references/
  uploads/
  web-snapshots/

data/
  seed/
  registries/
  normalized/
  schemas/

wiki/
  _templates/
  00-index/
  actors/
    priority/
    ministries/
    agencies/
    directions/
    public-operators/
    strategic-companies/
    innovation-ecosystem/
    people/
  government-signals/
    conseil-des-ministres/
    communiques/
    speeches/
    reforms/
    past-projects/
  sectors/
    digital-government/
    public-finance/
    procurement/
    telecoms/
    education/
    health/
    justice/
    identity/
    cybersecurity/
    data-governance/
    local-government/
  opportunities/
    active/
    watchlist/
    dismissed/
    expired/
    proposal-candidates/
  cactuce-references/
    gov-projects/
  capabilities-map/
  social-intelligence/
    account-register/
    people-register/
    facebook-signals/
    x-signals/
    linkedin-signals/
    unconfirmed-signals/
  intelligence-notes/
    weekly-briefs/
    actor-briefs/
    tender-analysis/
    strategic-signals/
  editorial/
    article-ideas/
    drafts/
    published/
    source-packs/
  graphs/

scripts/
  seed/
  lint/
  normalize/
  scrape/
  build-indexes/

docs/
```

Create `.gitkeep` files where needed.

Create documentation files:

```text
README.md
docs/PROJECT_CONTEXT.md
docs/OPERATING_DOCTRINE.md
docs/SOURCE_CLASSIFICATION.md
docs/DATA_MODEL.md
docs/CODEX_WORKFLOW.md
docs/QUALITY_CHECKS.md
docs/SCRAPING_POLICY.md
```

The docs must encode these decisions:

* Internal only for now.
* Commercial intelligence first.
* Thought leadership second.
* Benin-first, Africa-ready.
* Sensitive data is allowed but separated.
* Conservative, official-first scraping.
* Official websites are source-of-record.
* Facebook, X, and LinkedIn are early-signal sources.
* Monitor ministry pages, agency pages, ministers, DGs, cabinet/adviser accounts, agency leaders, and associated public people when relevant.
* ASIN is a critical priority actor.
* Scrapers write raw snapshots only.
* LLM/human review is required before compiled wiki updates.
* Every fact must be source-backed.
* Every interpretation must be marked as interpretation.
* Every opportunity must map to a Cactuce capability.
* Cactuce internal references must not be mixed with public evidence.
* Seed data is internal context and must remain pending verification.

Create initial index files:

```text
wiki/00-index/home.md
wiki/00-index/actor-index.md
wiki/00-index/source-register.md
wiki/00-index/opportunity-index.md
wiki/00-index/watchlist-index.md
wiki/00-index/open-questions.md
```

At the end, report:

1. Files created.
2. Files modified.
3. Any assumptions.
4. Next recommended phase.

---

