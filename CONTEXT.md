# Project Memory

Benin Gov Wiki is an internal Cactuce strategic intelligence wiki for Benin's governance and digital transformation ecosystem.

Cactuce specializes in digitalizing governance across Africa. This repository is Benin-first and Africa-ready, with commercial intelligence as the first priority and thought leadership as a secondary output.

## Confirmed Users

- Internal Cactuce users are confirmed.
- Exact user roles, permission levels, and approval owners need confirmation.

## Confirmed Purpose

- Track government actors, agencies, projects, digital reforms, and strategic signals.
- Identify commercial opportunities for Cactuce.
- Map public-sector needs to Cactuce capabilities.
- Prepare source-backed briefs, proposal notes, watchlists, and article ideas.

## Core Entities

The documented core entities are:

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

## Business Rules

- The project is internal only for now.
- Sensitive internal information is allowed, but it must be separated from public evidence.
- Internal authority answers whether Cactuce can use something as working knowledge.
- Public verification answers whether something can be reused externally as a sourced public claim.
- `datawarehouse_v2.html` is internal working authority for Cactuce work, but is not public verified evidence by itself.
- Seed-derived public claims require separate evidence-backed verification before external reuse.
- Every fact in compiled wiki pages must preserve provenance.
- Every fact must be source-backed.
- Every interpretation must be explicitly labeled as interpretation.
- Every opportunity must map to at least one Cactuce capability.
- Cactuce internal references must not be mixed with public evidence.
- ASIN is a critical priority actor for Cactuce digital and AI opportunities.

## Source And Reuse States

Observed public reuse values include:

```text
forbidden_until_verified
forbidden_until_publicly_verified
forbidden_confidential
allowed_with_review
allowed
```

Seed-derived normalized records currently use `forbidden_until_verified` in generated data and seed checks. Scraper and social-capture paths use `forbidden_until_publicly_verified` for material that still needs public verification.

Needs confirmation: the intended long-term distinction between `forbidden_until_verified` and `forbidden_until_publicly_verified`.

## People-Linked Signals

A people-linked post should create a signal only when it contains operationally useful content such as a project announcement, platform launch, reform, partnership, donor meeting, procurement hint, ASIN involvement, digitalization workshop, training or capacity-building, cybersecurity or data governance topic, or public-service modernization.

Low-value political greetings, ceremonies, generic photos, and non-operational communication should be ignored unless they reveal a project, actor, partner, budget, reform, or opportunity.

## Workflows

Confirmed workflows include:

- Manual ingestion of links, screenshots, PDFs, social posts, and internal notes into raw storage.
- Seed extraction from `datawarehouse_v2.html` into normalized actor and relationship data.
- Conservative scraper intake through approved collectors, raw snapshots, source registry updates, and review queue insertion.
- One-time fact checks from stable `FactAssertion` IDs.
- Wiki lint and quality checks for frontmatter, provenance, confidential separation, seed status, source rules, and links.

## Runtime And Integrations

- Human-readable wiki content is Markdown under `wiki/`.
- Structured registries, schemas, normalized data, and review queues are JSON or JSONL under `data/`.
- Local automation is Python-based under `scripts/`.
- Scraper collectors are local Python adapters under `scripts/scrape/collectors/`.
- The collector allowlist starts empty in `data/registries/collector-targets.json`; no live crawling happens by default.
- This repo does not currently use Node/npm package scripts.

Needs confirmation:

- Deployment/runtime beyond local scripts.
- Approval owners for public reuse, APIs, social automation, and external LLM review.
- Any future frontend, UI, or publishing runtime.
