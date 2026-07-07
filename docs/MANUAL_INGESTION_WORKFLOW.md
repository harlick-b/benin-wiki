# Manual Ingestion Workflow

Manual ingestion lets users save links, screenshots, PDFs, social posts, and internal notes into raw storage before automation exists.

## Raw Storage

Use these folders:

```text
raw/manual/links/
raw/manual/social-posts/
raw/manual/screenshots/
raw/manual/pdfs/
raw/manual/internal-notes/
```

## Workflow

1. Save raw source.
2. Create source record.
3. Classify source reliability.
4. Extract signal.
5. Link actors/sectors.
6. Score Cactuce relevance.
7. Decide action.

## Allowed Actions

```text
archive
monitor
verify
create_opportunity
prepare_article
prepare_proposal_note
ignore
```

## Intake Register

Manual intake records live in:

```text
data/registries/manual-intake.json
```

Each item must include:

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

## Helper Script

Create a draft intake item from command-line arguments:

```bash
scripts/normalize/create-manual-intake-entry.py --id intake-001 --raw-path raw/manual/links/example.txt --source-type link --platform website --recommended-action monitor
```

The helper prints JSON to stdout by default. Use `--output path.json` only when you want to write a draft file. It does not read, interpret, summarize, or classify the raw source content.

## Safety Rules

- Raw input must not update compiled wiki pages automatically.
- Source classification and signal extraction require review.
- Social posts are early signals unless separately verified.
- Internal notes must stay separated from public evidence.
