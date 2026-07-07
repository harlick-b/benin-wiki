# PHASE 10 — PLAN MODE — Scraper and collector architecture

Use Codex Plan mode.

Do not implement scrapers yet.

Task:
Design the scraper/collector architecture for the Benin Gov Wiki.

Important:
Scrapers and collectors must never write directly into compiled wiki pages.

Required pipeline:

```text
collector
→ raw snapshot
→ hash/change detection
→ source registry
→ review queue
→ extraction draft
→ human/LLM review
→ compiled wiki update
```

Design collectors for:

```text
official_web_collector
conseil_des_ministres_collector
procurement_collector
facebook_collector
x_collector
linkedin_collector
manual_capture_collector
```

Rules:

* Official websites are source-of-record.
* Facebook, X, and LinkedIn are early-signal sources.
* Social posts create signals, not verified facts.
* Respect robots.txt where applicable.
* No login bypass.
* No private data scraping.
* No aggressive crawling.
* Low-frequency scraping.
* Clear user-agent.
* Manual fallback must exist for platforms with API restrictions.
* LinkedIn should be manual or approved-API only unless explicitly approved later.
* X should use official API only if access/cost is acceptable.
* Facebook should use approved/public mechanisms only; otherwise manual capture.

The plan must include:

1. Folder structure for raw snapshots.
2. Snapshot metadata schema.
3. Hash/change detection model.
4. Review queue model.
5. Rate-limit strategy.
6. Error handling.
7. Logging.
8. Retry policy.
9. Source registry update rules.
10. Security and privacy rules.
11. What to implement first.
12. What not to implement yet.

Expected later implementation files:

```text
scripts/scrape/
scripts/scrape/collectors/
scripts/scrape/shared/
data/registries/source-registry.json
data/registries/review-queue.json
raw/web-snapshots/
```

Output:
Only produce the scraper architecture plan. Do not implement collectors yet.
