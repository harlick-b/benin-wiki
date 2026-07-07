# Scraper And Collector Architecture

The scraper system is a conservative intake pipeline. It captures approved source material into raw or structured artifacts, queues review, and stops before compiled wiki updates.

```text
approved target
-> collector
-> raw snapshot or signal envelope
-> hash/change detection
-> source registry
-> review queue
-> extraction draft
-> human/approved-LLM review
-> separate compiled wiki update phase
```

## Modules

- `scripts/scrape/run_collector.py` is the CLI entrypoint.
- `scripts/scrape/shared/runner.py` is the main module interface: `run_collector(collector_id, mode, limit, dry_run)`.
- `scripts/scrape/collectors/` contains adapters. Collectors return capture candidates only; they do not write registries or wiki pages.
- `scripts/scrape/shared/` owns policy checks, rate limits, storage, hashing, registry updates, queue insertion, logging, redaction, and robots handling.

## Data Files

- `data/registries/collector-targets.json` is the allowlist. It starts empty, so official collectors cannot discover-crawl by default.
- `data/registries/source-registry.json` tracks stable source IDs, latest snapshot pointers, and snapshot history.
- `data/registries/review-queue.json` tracks captures that require human or approved LLM review.
- `raw/web-snapshots/{collector_id}/{yyyy}/{mm}/{dd}/{snapshot_id}/` stores immutable snapshots and metadata.
- `raw/web-snapshots/_logs/collector-runs.jsonl` stores structured run events.

## Safety Rules

- Scraper code must never write under `wiki/`.
- Official web collectors only process enabled, approved targets from `collector-targets.json`.
- Robots checks are required for official web targets unless the target explicitly disables them for a reason documented in the allowlist.
- Facebook, X, and LinkedIn collectors are disabled stubs. They must remain manual or approved-API only until later explicit approval.
- Social material is `EARLY_SIGNAL`, `pending`, and `forbidden_until_publicly_verified`.
- Manual captures require an attestation: `capture_basis`, `no_private_data`, and `not_logged_in_required`.
- Secrets, cookies, authorization headers, session IDs, and token-like query params are redacted before logs or stored headers.
- External LLM review is blocked for restricted, confidential, unclear-permission, metadata-only, link-only, and screenshot-internal material.

## Running

Dry run a collector:

```bash
python3 scripts/scrape/run_collector.py manual_capture_collector --dry-run
```

Run an approved collector:

```bash
python3 scripts/scrape/run_collector.py official_web_collector --limit 10
```

Configure the user agent before any live official-web run:

```bash
export BENIN_WIKI_SCRAPER_USER_AGENT="BeninGovWikiScraper/0.1 (+contact@example.com)"
```

## First Implementation Slice

The implemented slice includes schemas, empty registries, the shared runner, snapshot storage, hash/change detection, queue insertion, policy enforcement, redaction, robots parsing, a manual capture collector, official web collector support, and disabled social stubs.

Later phases should add approved targets, extraction draft generation, API-specific social adapters only after approval, and review tooling. They should not add discovery crawling, login automation, browser automation, private data scraping, or direct wiki updates.
