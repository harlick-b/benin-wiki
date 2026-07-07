---
name: full-feature-validation
description: Validate complete user-visible feature behavior before marking work complete. Use to check end-to-end flows, integration behavior, relevant lint/build/test commands, and remaining validation gaps.
---

# Full Feature Validation

## When to use

Use this skill before marking a feature complete or when a change must be validated as a whole user-visible workflow rather than isolated micro-actions.

## Inputs to inspect

- User request, acceptance criteria, and affected workflows.
- `AGENTS.md` for documented commands and verification rules.
- Relevant tests, docs, UI surfaces, API contracts, schemas, and logs.
- `CONTEXT.md` or `DESIGN.md` when product or UI behavior matters.

## Workflow steps

1. Identify the complete user-visible flow and expected outcome.
2. Map the changed code or docs to that flow.
3. Prefer end-to-end or integration-level checks where the project supports them.
4. Run relevant documented lint, build, test, or dry-run commands.
5. Confirm behavior through output, tests, screenshots, logs, or direct inspection.
6. Check important failure and edge cases for the flow.
7. Report any validation gap that could not be closed.

## Evidence required

- Flow or scenario validated.
- Commands run and outcomes.
- User-visible behavior observed.
- Gaps, skipped checks, or unsupported validation levels.

## Done criteria

- The main user-visible flow is validated.
- Relevant documented checks pass or failures are explained.
- Remaining risks and untested paths are explicit.

## Failure/stop conditions

- Stop if there is no way to observe or exercise the user-visible behavior.
- Stop before claiming completeness when only isolated checks were run.
- Stop if required commands are undocumented or unsafe, and report the missing confirmation.
