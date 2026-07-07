---
name: grill-with-docs
description: Challenge plans, product decisions, or architecture against repository memory and docs. Use for product/domain ambiguity, risky assumptions, unclear requirements, or when a plan needs sharper documented decisions.
---

# Grill With Docs

## When to use

Use this skill when a plan, feature, domain model, or architecture choice needs to be challenged against documented project facts before implementation.

## Inputs to inspect

- `CONTEXT.md`
- `AGENTS.md`
- Relevant ADRs in `docs/adr/`
- Relevant task docs, plans, PRDs, or issue text.
- Existing domain, workflow, data model, and operating doctrine docs.

## Workflow steps

1. Restate the proposed goal and success criteria.
2. Compare the proposal against repository memory and documented decisions.
3. Identify contradictions, missing assumptions, vague terms, and open decisions.
4. Separate repo-confirmed facts from guesses and preferences.
5. Ask only questions that materially change the plan and cannot be answered from local docs.
6. Recommend concrete changes to make the plan decision-complete.
7. If a durable decision emerges, recommend an ADR or task-doc update.

## Evidence required

- File references or quoted identifiers for the docs inspected.
- List of confirmed facts used to challenge the plan.
- List of unresolved assumptions or decisions.
- Required plan changes, ordered by risk.

## Done criteria

- The plan's facts, assumptions, risks, and open decisions are explicit.
- Known contradictions are resolved or clearly marked as blockers.
- Any needed doc updates are identified.

## Failure/stop conditions

- Stop if required product intent cannot be inferred from docs and would materially change implementation.
- Stop if the plan conflicts with a documented decision and no override has been approved.
