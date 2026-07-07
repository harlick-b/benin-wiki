# Wiki Lint Checks

Run local quality checks from the repository root:

```bash
scripts/lint/wiki_lint.py all
```

Equivalent commands for requested check groups:

```bash
scripts/lint/wiki_lint.py wiki
scripts/lint/wiki_lint.py sources
scripts/lint/wiki_lint.py confidential
scripts/lint/wiki_lint.py seed
scripts/lint/wiki_lint.py links
```

These checks are read-only, require no internet access, and do not modify files.

## What Fails

- Missing frontmatter.
- Missing `sensitivity`, `source_classification`, `verification_status`, or `public_reuse`.
- Unknown source classification.
- Unknown verification status.
- Unknown opportunity lifecycle status.
- Seed-derived pages marked as non-pending.
- Verified pages without a source reference.
- Opportunities without capability mapping.
- Signals without actor or source linkage.
- Confidential/restricted content in public-output folders.
- Broken local wiki links.

Warnings report pages that remain unverified or partially verified.

## Fixing Common Failures

- Add required frontmatter fields to the page.
- Keep seed-derived records `verification_status: pending`.
- Add a `## Sources` section before marking a page `verified`.
- Add `mapped_capabilities` or a capability-map link to opportunity pages.
- Add actor and source links to signal pages.
- Move confidential material out of public/editorial output folders.
