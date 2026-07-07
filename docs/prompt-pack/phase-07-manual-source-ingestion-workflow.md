# PHASE 7 — IMPLEMENTATION — Manual source ingestion workflow

Implement the manual ingestion workflow.

Goal:
Allow users to paste links, screenshots, PDFs, social posts, and internal notes into raw storage and create source/signal records manually before automation exists.

Create folders if missing:

```text
raw/manual/
raw/manual/links/
raw/manual/social-posts/
raw/manual/screenshots/
raw/manual/pdfs/
raw/manual/internal-notes/
```

Create templates:

```text
wiki/_templates/manual-source-intake.md
wiki/_templates/source-review.md
wiki/_templates/signal-draft.md
```

Create docs:

```text
docs/MANUAL_INGESTION_WORKFLOW.md
```

The workflow must be:

```text
1. Save raw source.
2. Create source record.
3. Classify source reliability.
4. Extract signal.
5. Link actors/sectors.
6. Score Cactuce relevance.
7. Decide action.
```

Allowed actions:

```text
archive
monitor
verify
create_opportunity
prepare_article
prepare_proposal_note
ignore
```

Create a source intake register:

```text
data/registries/manual-intake.json
```

Each intake item must include:

```yaml
id:
raw_path:
source_type:
platform:
source_url:
date_collected:
date_published:
actor_ids:
person_ids:
sector_ids:
source_classification:
sensitivity:
verification_status:
extracted_signal_id:
recommended_action:
notes:
```

Add a small helper script if project tooling allows:

```text
scripts/normalize/create-manual-intake-entry.*
```

The script can generate a draft JSON/markdown entry from command-line arguments, but it must not interpret or summarize content automatically.

Acceptance criteria:

* user can add a raw source manually
* user can create a source record
* source can be classified
* signal draft can be created
* no automatic wiki update from raw input

At the end, report files created/modified and usage instructions.

---

