# AGENTS.md

## Project overview

Benin Gov Wiki is an internal Cactuce strategic intelligence wiki for Benin governance and digital transformation. It supports actor mapping, commercial opportunity detection, source-backed briefs, watchlists, and later thought-leadership workflows.

Keep internal authority separate from public verification. `datawarehouse_v2.html` is internal working authority for Cactuce work, not public verified evidence. Facts need provenance, interpretations must be labeled, and opportunities must map to Cactuce capabilities.

## Important directories

- `wiki/`: compiled human-readable Markdown wiki pages.
- `wiki/_templates/`: reusable page templates.
- `docs/`: project doctrine, workflows, data model, scraper architecture, and quality checks.
- `data/`: schemas, registries, seed data, normalized data, and review queues.
- `raw/`: raw source material and snapshots.
- `scripts/`: local Python tooling for linting, normalization, scraping, and seed extraction.
- `tests/`: local Python test files.
- `CONTEXT.md`: durable project/domain memory.
- `DESIGN.md`: design and content-structure memory.
- `tasks/lessons.md`: durable lessons from repeated mistakes, corrections, or debugging.

## Setup commands

Needs confirmation.

## Development commands

```bash
python3 scripts/scrape/run_collector.py manual_capture_collector --dry-run
python3 scripts/scrape/run_collector.py official_web_collector --dry-run
```

The collector allowlist starts empty; no live crawling occurs by default.

## Test/lint/build commands

Test commands: Needs confirmation.

Lint commands:

```bash
scripts/lint/wiki_lint.py all
scripts/lint/wiki_lint.py wiki
scripts/lint/wiki_lint.py sources
scripts/lint/wiki_lint.py confidential
scripts/lint/wiki_lint.py seed
scripts/lint/wiki_lint.py links
```

Build commands: Needs confirmation.

## Environment/secrets rules

- Do not scrape, browse external sites, call APIs, or run live collectors unless a later approved phase explicitly asks for it.
- Scrapers, collectors, extractors, and fact-check scripts must not write directly into compiled wiki pages.
- Secrets, cookies, authorization headers, session IDs, and token-like query params must be redacted from scraper storage and logs.
- Sensitive internal information is allowed only when separated from public evidence.
- Public or external reuse requires evidence-backed verification.

## Coding conventions

- Preserve YAML frontmatter in wiki pages.
- Keep facts, sources, interpretation, and confidentiality notes separate.
- Preserve provenance for factual claims.
- Use documented enum values from `docs/SOURCE_CLASSIFICATION.md` and `docs/DATA_MODEL.md`.
- Keep seed-derived records pending public verification until evidence-backed fact checks are complete.
- Do not collapse duplicate seed labels; original seed node and link IDs are stable identities.

## Git/destructive action rules

- Run `git status` before modifying files.
- Inspect existing files and conventions before editing.
- Do not overwrite or revert user work unless explicitly asked.
- Do not use destructive git commands or remove files unless the user explicitly requests it.
- Report files created, files modified, assumptions, risks, and the next recommended phase.

## Verification before done

- Run the relevant lint command for wiki or documentation changes.
- For scraper or collector changes, run the relevant dry-run command.
- Report lint warnings separately from errors; pending-verification warnings may be expected.
- Confirm that no app code was changed when the task is documentation-only.

## Skill routing

Use globally installed Matt skills as the default reusable engineering layer when they are available in the active Codex environment. Use local custom skills for project-specific, security, design, and validation workflows. If a named skill is unavailable, state that it is unavailable and use the closest available documented workflow.

Global Matt skill dependencies:

- `setup-matt-pocock-skills`
- `grill-with-docs`
- `domain-modeling`
- `diagnosing-bugs`
- `tdd`
- `codebase-design`
- `code-review`
- `prototype`
- `to-prd`
- `to-issues`
- `handoff`
- `writing-great-skills`

Known missing Matt dependencies:

- `diagnose` is not installed under that name; use `diagnosing-bugs`.
- `zoom-out` is not currently discoverable. Known source repo from the local skill lockfile: `mattpocock/skills`. Install only after confirming the upstream skill path.

Local custom skill paths:

- `confidence-review-loop` -> `skills/core/confidence-review-loop/SKILL.md`
- `design-system-guardian` -> `skills/frontend/design-system-guardian/SKILL.md`
- `security-baseline-review` -> `skills/security/security-baseline-review/SKILL.md`
- `full-feature-validation` -> `skills/frontend/full-feature-validation/SKILL.md`

Planning and ambiguity:

- Use `grill-with-docs` when requirements, product behavior, domain language, or architecture decisions are unclear.
- Use `domain-modeling` when work changes domain terms, business rules, entity relationships, permissions, statuses, workflow states, or glossary vocabulary.
- Use custom `confidence-review-loop` when the user asks for loophole review, strategy review, "are you sure?", or high-risk plan validation.

Code exploration:

- Do not route to `zoom-out` until that skill becomes available. For unfamiliar code or multi-module changes, inspect relevant files and docs directly.

Bug fixing:

- Use Matt `diagnosing-bugs` for bugs, failing tests, performance regressions, production errors, inconsistent behavior, and unclear runtime failures.
- `diagnosing-bugs` must reproduce the issue or create a feedback loop before fixing.

Implementation:

- Use `tdd` for feature work or bug fixes where behavior can be built in vertical slices.
- Adapt `tdd` to this project by preferring integration, end-to-end, and full-feature checks when supported.
- Do not create brittle tests that only assert implementation details.

Architecture:

- Use `codebase-design` when designing or restructuring modules, public interfaces, seams, adapters, boundaries between UI/API/domain/data, or testability improvements.
- Do not run broad architecture refactors unless explicitly requested.

UI/design:

- Use custom `design-system-guardian` for React UI, Tailwind, shadcn/ui, Lucide icons, responsive behavior, accessibility, visual consistency, and `DESIGN.md` compliance.
- Use custom `visual-regression-design-loop` only if that skill is installed and screenshots, mockups, or visual parity requirements exist.
- Use Matt `prototype` when a UI, state, or logic question should be answered with throwaway code before production implementation.

Security:

- Use custom `security-baseline-review` for auth, API routes, user data, permissions, secrets, logs, CORS, rate limits, RLS, public forms, and production readiness.

Validation:

- Use custom `full-feature-validation` before marking a feature complete.
- Prefer complete user flows, integration tests, end-to-end tests, browser checks, and build/lint/test evidence over micro-tests.
- Use Matt `code-review` before merge or before presenting a substantial diff as done.

Docs and planning artifacts:

- Use `to-prd` when the current conversation or spec needs to become a structured PRD.
- Use `to-issues` when a plan or PRD must be broken into vertical, agent-ready issues.
- Use `handoff` before ending a long session, switching agents, or handing work to a fresh context.
- Use `writing-great-skills` when creating or improving reusable skills.

Knowledge capture:

- At the end of meaningful work, evaluate whether `tasks/lessons.md` should be updated.
- Update lessons only for reusable lessons, repeated mistakes, durable project rules, or debugging discoveries.
- Do not add generic advice.

Subagents:

- Use subagents only when explicitly asked or when the task naturally splits into independent audits.
- Suggested audits: security review, UI/design review, test/verification review, and documentation/context review.
- Each subagent must return findings, evidence, risk level, and recommended fixes.
- The main agent must consolidate results before editing.

## Project memory routing

- Read `CONTEXT.md` for domain goals, business rules, entities, workflows, and unresolved product questions.
- Read `DESIGN.md` before UI, visual, template, or content-structure decisions.
- Read `docs/OPERATING_DOCTRINE.md`, `docs/DATA_MODEL.md`, and `docs/SOURCE_CLASSIFICATION.md` before changing source status, verification, or public reuse behavior.
- Read `docs/SCRAPER_ARCHITECTURE.md` and `docs/SCRAPING_POLICY.md` before scraper or collector work.
- Read `docs/QUALITY_CHECKS.md` and `scripts/lint/README.md` before changing lint behavior.

## Lessons/update policy

Update `tasks/lessons.md` only after repeated mistakes, direct user corrections, or durable debugging discoveries. Keep lessons repo-specific, short, and operational.
