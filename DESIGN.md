# Design Memory

No confirmed frontend stack, application UI, CSS framework, Tailwind setup, shadcn usage, component library, icon set, or design system exists in this repository.

This repository's current user-facing surface is a Markdown wiki plus JSON-backed registries and local Python tooling.

## Confirmed Content Structure

- Preserve YAML frontmatter at the top of wiki pages.
- Use semantic Markdown headings.
- Keep facts, sources, interpretation, and confidentiality notes separate.
- Preserve source provenance for factual claims.
- Label interpretations explicitly.
- Keep internal Cactuce references separate from public evidence.
- Use the templates in `wiki/_templates/` as the current reusable content structures.
- Opportunity content should include Cactuce capability mapping.

## Current Wiki Patterns

Confirmed reusable structures include templates for:

- actor
- person
- account
- source
- signal
- project
- opportunity
- watchlist
- weekly brief
- actor brief
- tender analysis
- article idea
- article source pack
- Cactuce reference
- manual source intake

## Needs Design Decision

The following are not confirmed by the repo and should not be invented without a design decision:

- Typography
- Color palette
- Spacing scale
- Border radius
- Shadows and elevation
- Icon library
- Component library
- Responsive layout rules
- Accessibility target
- Navigation model
- Dashboard or app-shell structure
- Public publishing theme

## Safe Defaults For Future UI Work

If a future UI is added, first document the actual stack and design choices here. Until then, treat visual decisions as unresolved and keep content changes aligned with existing Markdown templates and quality checks.
