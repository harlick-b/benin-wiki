# Codex Workflow

Before modifying files:

1. Run `git status`.
2. Inspect existing files and conventions.
3. Do not overwrite user work.
4. Report files created, files modified, assumptions, risks, and next recommended phase.

## Phase Discipline

- Phase 1 creates skeleton and doctrine only.
- Phase 2 creates schemas and templates.
- Phase 3 creates Cactuce capability map pages.
- Phase 4 creates priority actor placeholders.
- Phase 5 plans seed map ingestion.
- Phase 5B implements seed extraction only after review.

## Seed Handling

`datawarehouse_v2.html` is internal authoritative truth for Cactuce work. It is stored at:

```text
raw/internal/seed-maps/datawarehouse_v2.html
```

Extraction is allowed only in the seed extraction phase. The extractor writes raw JSON, normalized JSON, and overview/index pages only.

Seed extraction outputs:

```text
data/seed/benin-digital-actors.nodes.json
data/seed/benin-digital-actors.links.json
data/normalized/actors.seed.json
data/normalized/relationships.seed.json
wiki/graphs/benin-digital-ecosystem.md
wiki/00-index/seed-map-index.md
```

Seed extraction must not create per-actor Markdown pages, scrape the web, browse external sites, call APIs, or perform online verification.

Seed-derived facts are internal authoritative truth for Cactuce work, but public verification remains pending until a later fact-check phase.

## Later Verification Workflow

1. Extract seed records into structured data.
2. Convert seed records into atomic fact assertions.
3. Fact-check each exact assertion once.
4. Store evidence and verification result append-only.
5. Use verified assertions for public reuse.
6. Create new assertions for newly discovered data.
