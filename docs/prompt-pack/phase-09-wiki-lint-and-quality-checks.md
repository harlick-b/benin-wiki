# PHASE 9 — IMPLEMENTATION — Wiki lint and quality checks

Implement quality checks for the wiki.

Before starting:

1. Inspect package/tooling.
2. Prefer simple scripts.
3. If Node.js exists, add npm scripts.
4. If no Node.js project exists, use Python scripts and document commands.

Create checks under:

```text
scripts/lint/
```

Required checks:

1. Missing frontmatter.
2. Missing `sensitivity`.
3. Missing `source_classification`.
4. Missing `verification_status`.
5. Missing `public_reuse`.
6. Seed-derived page not marked pending.
7. Page marked verified without source reference.
8. Opportunity without mapped capability.
9. Signal without actor.
10. Signal without source.
11. Confidential content appearing in editorial/public-output folders.
12. Broken wiki links if feasible.
13. Unknown source classification.
14. Unknown verification status.
15. Unknown opportunity lifecycle status.

Add commands to package scripts if possible:

```text
lint:wiki
check:sources
check:confidential
check:seed
check:links
```

If using Python, document equivalent commands in:

```text
docs/QUALITY_CHECKS.md
```

Create:

```text
scripts/lint/README.md
```

Checks must be conservative:

* Fail when a required field is missing.
* Warn when a source is unverified.
* Fail when confidential or restricted content appears in editorial published/public-safe folders.
* Fail when seed-derived pages are used as verified.

Acceptance criteria:

* quality checks run locally
* errors are readable
* checks do not require internet
* checks do not modify files
* docs explain how to fix common failures

At the end, run the checks and report results.

---

