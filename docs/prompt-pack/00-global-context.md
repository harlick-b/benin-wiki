# BENIN GOV WIKI — CODEX PROMPT PACK 1

# Phases 0 to 5: Doctrine, skeleton, schemas, priority actors, seed ingestion

## Global instruction for Codex

You are working on an internal Cactuce project called **Benin Gov Wiki**.

Cactuce is a company specialized in digitalizing governance across Africa. The primary commercial target is the Benin government.

The project is an internal strategic intelligence wiki used to:

* track Benin’s governance and digital transformation ecosystem;
* detect commercial opportunities for Cactuce;
* map public-sector needs to Cactuce capabilities;
* produce source-backed briefs, proposal notes, watchlists, and thought-leadership articles.

Direction already decided:

* Internal only for now.
* Commercial intelligence first.
* Thought leadership second.
* Benin-first, Africa-ready.
* Sensitive internal information is allowed, but clearly separated.
* Conservative, official-first scraping later.
* Official websites are source-of-record but often late.
* X, LinkedIn, and Facebook are early-signal sources.
* Ministry pages, agency pages, ministers, DGs, cabinet/advisers, agency leaders, and strategically associated people must be tracked when relevant.
* ASIN is a critical actor because most/many digital contracts are reviewed or influenced by ASIN.
* Scrapers must never write directly into compiled wiki pages.
* Every fact must be source-backed.
* Every interpretation must be marked as interpretation.
* Every opportunity must map to a Cactuce capability.
* Seed data must never be treated as verified truth.

Source classifications:

* PUBLIC_SOURCE
* EARLY_SIGNAL
* INTERNAL_CONTEXT
* INTERNAL_ANALYSIS
* CONFIDENTIAL_CACTUCE
* RESTRICTED

Core entities:

* Actor
* Person
* Account
* Source
* Signal
* Project
* Opportunity
* Capability
* CactuceReference
* Watchlist
* ArticleIdea
* Brief

Important safety rules:

* Do not scrape the web unless a phase explicitly asks for it.
* Do not browse external websites.
* Do not call APIs.
* Do not invent actors, ministers, agencies, projects, or links.
* Do not mark anything verified unless there is a source.
* Before modifying files, inspect the repo and run `git status`.
* Do not overwrite existing files without preserving user work.
* At the end of each phase, provide a clear report of files created/modified, assumptions, risks, and next steps.

---

