# PHASE 0 — PLAN MODE — Operating doctrine and architecture plan

Use Codex Plan mode.

Do not implement anything yet.

Task:
Produce a complete implementation plan for the Benin Gov Wiki.

The plan must include:

1. Recommended repository structure.
2. Data model using markdown plus structured JSON.
3. Folder structure for:

   * raw sources
   * compiled wiki
   * internal intelligence
   * Cactuce references
   * outputs
   * scripts
   * docs
4. Markdown frontmatter conventions.
5. Source classification rules.
6. Actor taxonomy.
7. People/account monitoring model.
8. ASIN priority rule.
9. Cactuce reference handling rules.
10. Opportunity scoring model.
11. Watchlist model.
12. Thought-leadership/article workflow.
13. Scraping architecture as a later phase only.
14. Validation/linting rules.
15. Acceptance criteria for the first implementation.
16. Risks and safeguards.
17. What must not be implemented yet.

Important:
The project has an uploaded seed file named `datawarehouse_v2.html` that describes actors of the digital ecosystem in Benin and their connections. It must be treated as `INTERNAL_CONTEXT`, useful for seeding the wiki graph, but not as verified truth.

Every generated page from this seed file must later have:

```yaml
verification_status: pending
source_classification: INTERNAL_CONTEXT
public_reuse: forbidden_until_verified
```

Output:
Only produce the plan. Do not create files.

---

