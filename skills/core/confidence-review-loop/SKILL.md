---
name: confidence-review-loop
description: Review a strategy or plan for loopholes, weak assumptions, missing validation, security risks, design regressions, migration risks, and maintainability problems. Use for risky plans, architectural uncertainty, or "are you sure?" reviews.
---

# Confidence Review Loop

## When to use

Use this skill when a user asks whether a strategy is reliable, asks for loopholes, or needs a plan reviewed before implementation.

## Inputs to inspect

- The proposed plan or strategy.
- `AGENTS.md` for repo constraints and verification expectations.
- `CONTEXT.md`, `DESIGN.md`, ADRs, and task docs when relevant.
- Existing tests, commands, schemas, interfaces, and migration paths touched by the plan.

## Workflow steps

1. State that certainty is bounded; do not claim 100% certainty.
2. Search for loopholes, weak assumptions, missing tests, security risks, design regressions, migration risks, and maintainability problems.
3. Classify each finding as blocking, non-blocking, or informational.
4. Propose a concrete fix for every blocking or material non-blocking risk.
5. Revise the plan to incorporate those fixes.
6. Repeat the review until no known blocking risk remains.
7. State remaining uncertainty honestly.

## Evidence required

- Sources inspected.
- Risks found and their evidence.
- Fixes applied to the revised plan.
- Remaining uncertainty and why it cannot be eliminated locally.

## Done criteria

- No known blocking risk remains.
- The revised plan is decision-complete enough for implementation.
- Remaining uncertainty is explicit and honest.

## Failure/stop conditions

- Stop if a blocker requires user intent or external access that is unavailable.
- Stop if the plan depends on unverified facts that cannot be checked locally.
- Stop if review would require destructive or production-impacting actions.
