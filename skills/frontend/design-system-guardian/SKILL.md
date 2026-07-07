---
name: design-system-guardian
description: Review or guide UI, layout, Tailwind, shadcn/ui, icons, accessibility, responsive behavior, spacing, typography, and visual consistency. Use before or after frontend changes that may affect user-visible design.
---

# Design System Guardian

## When to use

Use this skill for UI, layout, component, Tailwind, shadcn/ui, icon, accessibility, responsive, or visual consistency work.

## Inputs to inspect

- `DESIGN.md` first.
- Existing UI components, pages, styles, tokens, and templates when present.
- `AGENTS.md` for project constraints.
- Screenshots, browser output, component states, and responsive breakpoints when available.
- Relevant user request or design artifact.

## Workflow steps

1. Read `DESIGN.md` before evaluating or changing UI.
2. Identify the existing design system or confirm that none is present.
3. Prefer existing components, patterns, icons, and styling conventions.
4. Check responsive behavior, accessibility, spacing, typography, contrast, and state consistency.
5. Verify text fits its containers and UI elements do not overlap.
6. Flag unrelated redesigns and keep recommendations scoped to the requested surface.
7. Provide concrete fixes with evidence.

## Evidence required

- Files or UI surfaces inspected.
- Existing conventions found or confirmation that none exist.
- Screenshots, DOM observations, or code references when available.
- Specific design risks and recommended fixes.

## Done criteria

- The reviewed UI is consistent with documented or existing conventions.
- Responsive and accessibility concerns are either addressed or reported.
- Unrelated screens or components are not redesigned.

## Failure/stop conditions

- Stop if no UI surface or artifact is available to inspect.
- Stop before inventing a design system when `DESIGN.md` marks decisions as unresolved.
- Stop if validation requires a browser or asset access that is unavailable, and report the gap.
