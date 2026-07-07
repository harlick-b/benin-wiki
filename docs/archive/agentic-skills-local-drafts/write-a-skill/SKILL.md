---
name: write-a-skill
description: Create or update focused reusable skills from repeated workflows. Use when a workflow should become durable agent guidance with clear triggers, minimal scope, and composable steps.
---

# Write A Skill

## When to use

Use this skill when creating or updating reusable agent skills, especially after a workflow has repeated enough to deserve durable guidance.

## Inputs to inspect

- The repeated workflow or user request that motivates the skill.
- Existing related skills and `AGENTS.md` routing.
- `CONTEXT.md`, `DESIGN.md`, ADRs, and `tasks/lessons.md` only when the skill needs to reference project memory.
- Skill validation tooling available in the environment.

## Workflow steps

1. Confirm the skill is justified by a repeated or reusable workflow.
2. Define a narrow trigger and a focused outcome.
3. Choose a lowercase hyphenated skill name.
4. Keep the skill composable; avoid combining unrelated workflows.
5. Put trigger information in the frontmatter description.
6. Keep the body concise and procedural.
7. Add scripts or references only when they clearly reduce repeated work or prevent fragile reimplementation.
8. Validate the skill structure.

## Evidence required

- The workflow or repeated pattern that justifies the skill.
- The chosen trigger and why it is distinct.
- Validation result.
- Any known limitations or follow-up improvements.

## Done criteria

- The skill has a clear name, description, workflow, evidence requirements, done criteria, and stop conditions.
- The skill stays focused and does not duplicate unrelated guidance.
- Validation passes or failures are reported.

## Failure/stop conditions

- Stop if the workflow is one-off and does not justify a durable skill.
- Stop if the proposed skill overlaps heavily with an existing skill and should instead update that skill.
- Stop if required behavior is too ambiguous to define a reliable trigger.
