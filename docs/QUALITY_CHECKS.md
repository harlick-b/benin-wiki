# Quality Checks

Quality checks should protect the separation between internal authority and public verification.

## Required Checks

- Required frontmatter keys are present.
- Enum values match documented values.
- Seed-derived records keep `internal_authority_status: accepted_current_by_project_owner`.
- Seed-derived records keep `public_verification_status: pending` until evidence is added.
- Public claims point to verified evidence.
- Interpretations are labeled as interpretation.
- Opportunities include mapped Cactuce capabilities.
- Cactuce confidential references are not mixed into public evidence.
- Scrapers and fact-check scripts do not write directly into compiled wiki pages.

## Local Commands

This repo does not currently use Node/npm package scripts. Use the Python checks directly:

```bash
scripts/lint/wiki_lint.py all
scripts/lint/wiki_lint.py wiki
scripts/lint/wiki_lint.py sources
scripts/lint/wiki_lint.py confidential
scripts/lint/wiki_lint.py seed
scripts/lint/wiki_lint.py links
```

Command mapping:

```text
lint:wiki           -> scripts/lint/wiki_lint.py wiki
check:sources       -> scripts/lint/wiki_lint.py sources
check:confidential  -> scripts/lint/wiki_lint.py confidential
check:seed          -> scripts/lint/wiki_lint.py seed
check:links         -> scripts/lint/wiki_lint.py links
```

The checks are read-only, local, and require no internet access.

## Fixing Common Failures

- Missing frontmatter: add a YAML frontmatter block at the top of the page.
- Missing required field: add `sensitivity`, `source_classification`, `verification_status`, or `public_reuse`.
- Unknown enum: use the allowed values from `docs/SOURCE_CLASSIFICATION.md` and `docs/DATA_MODEL.md`.
- Verified without source: add a source reference before using `verification_status: verified`.
- Opportunity without capability: add `mapped_capabilities` or link `wiki/capabilities-map/`.
- Signal without actor/source: add actor IDs and a source reference.
- Confidential public output: move confidential material out of public/editorial output folders.
- Seed-derived verified: keep seed-derived pages pending until public fact checks are complete.

## Later Seed Checks

- duplicate IDs;
- duplicate labels;
- missing labels;
- unknown types;
- unknown relationship types;
- broken source/target references;
- missing verification status;
- missing public verification status;
- missing source classification;
- missing created-from provenance;
- ASIN detection status;
- missing stable assertion IDs.

## Seed Extraction Checks

The `datawarehouse_v2.html` extractor must report node count, link count, entity types, relationship types, duplicate IDs, duplicate labels, missing labels, unknown types, broken references, and ASIN detection.

Seed-derived normalized records must keep:

```yaml
internal_authority_status: accepted_current_by_project_owner
verification_status: pending
public_verification_status: pending
source_classification: INTERNAL_CONTEXT
sensitivity: INTERNAL_ANALYSIS
public_reuse: forbidden_until_verified
created_from: raw/internal/seed-maps/datawarehouse_v2.html
```

Duplicate labels must not collapse records. Original IDs are the stable identities.
