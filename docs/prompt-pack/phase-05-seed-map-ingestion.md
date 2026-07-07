# PHASE 5 — PLAN MODE — Seed map ingestion plan

Use Codex Plan mode.

Do not implement yet.

Input file expected:

```text
raw/internal/seed-maps/datawarehouse_v2.html
```

Task:
Create a safe extraction plan for the uploaded seed map.

Context:
The HTML file contains a D3 graph of Benin digital-governance actors and relationships. It includes ministries, agencies, directions générales, sociétés d’État, incubators/innovation actors, and digital projects. Treat it as `INTERNAL_CONTEXT`, useful for seeding the wiki graph, but not verified truth.

The extraction plan must:

1. Locate the JavaScript graph object in the HTML file.
2. Extract nodes into structured JSON.
3. Extract links into structured JSON.
4. Preserve original IDs and labels.
5. Normalize entity types without losing original values.
6. Generate derived registries only with `verification_status: pending`.
7. Generate markdown pages only if safe.
8. Never claim that names, ministers, DSI, SG, tutelle, or project links are verified.
9. Create a graph overview page explaining this is a seed map.
10. Add checks for duplicate IDs, missing labels, unknown types, and broken links.
11. Detect ASIN if present and mark it as a critical actor but still pending verification.

Expected output files after later implementation:

```text
data/seed/benin-digital-actors.nodes.json
data/seed/benin-digital-actors.links.json
data/normalized/actors.seed.json
data/normalized/relationships.seed.json
wiki/graphs/benin-digital-ecosystem.md
wiki/00-index/seed-map-index.md
```

Output:
Only produce the extraction plan. Do not create files yet.

---

# PHASE 5B — IMPLEMENTATION — Seed map extraction

Implement the seed map extraction after the Phase 5 plan has been reviewed.

Before starting:

1. Run `git status`.
2. Confirm the file exists at `raw/internal/seed-maps/datawarehouse_v2.html`.
3. Do not scrape, browse, or verify online.

Implement a script under:

```text
scripts/seed/extract-datawarehouse-v2.*
```

Use the project’s existing language/tooling if present. If no tooling exists, use Node.js or Python, whichever is simpler and documented.

The script must:

1. Read `raw/internal/seed-maps/datawarehouse_v2.html`.
2. Locate the embedded graph object.
3. Extract `nodes`.
4. Extract `links`.
5. Preserve original IDs, labels, and attributes.
6. Write:

```text
data/seed/benin-digital-actors.nodes.json
data/seed/benin-digital-actors.links.json
```

7. Write normalized files:

```text
data/normalized/actors.seed.json
data/normalized/relationships.seed.json
```

Each normalized actor must include:

```json
{
  "verification_status": "pending",
  "source_classification": "INTERNAL_CONTEXT",
  "sensitivity": "INTERNAL_ANALYSIS",
  "public_reuse": "forbidden_until_verified",
  "created_from": "raw/internal/seed-maps/datawarehouse_v2.html"
}
```

Each normalized relationship must include:

* source actor ID
* target actor ID
* relationship type
* original relationship type
* verification status pending
* created_from seed file

Create:

```text
wiki/graphs/benin-digital-ecosystem.md
wiki/00-index/seed-map-index.md
```

These pages must explain:

* the seed file is useful context;
* it is not verified truth;
* all derived actors/links require verification;
* ASIN is detected as critical if present;
* no seed-derived claim can be used publicly until verified.

Add quality checks:

* duplicate IDs
* missing labels
* unknown types
* broken source/target references
* missing verification status in normalized output

Add script documentation to:

```text
docs/QUALITY_CHECKS.md
docs/CODEX_WORKFLOW.md
```

At the end, report:

1. Node count.
2. Link count.
3. Entity types found.
4. Broken references.
5. Generated files.
6. Verification tasks.
7. Recommended next phase.
