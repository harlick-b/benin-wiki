# Scraping Policy

The scraper framework exists, but the approved target allowlist starts empty and no live crawling occurs by default.

## Rules

- Do not scrape unless a later phase explicitly asks for it.
- Collectors may run live only against enabled, approved targets in `data/registries/collector-targets.json`.
- Do not browse external websites during seed ingestion unless a verification phase explicitly asks for it.
- Do not call APIs unless a later phase explicitly approves the source and purpose.
- Scraping must be conservative and official-first.
- Scrapers write only to `raw/` snapshots or structured extraction outputs.
- Scrapers write raw snapshots only when collecting web material.
- Scrapers must never write directly into compiled wiki pages.
- Official websites are preferred for public verification.
- Official websites are the source-of-record for public verification.
- Facebook, X, and LinkedIn are early-signal sources, not public verification by themselves.

## Verification

Fact-check scripts may later verify seed assertions. Each exact assertion should be checked once and written to append-only verification records.
