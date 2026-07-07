---
name: security-baseline-review
description: Review security-sensitive changes involving auth, APIs, user data, secrets, public forms, permissions, RLS, CORS, rate limits, logs, headers, dependencies, or production exposure. Use when security claims require evidence.
---

# Security Baseline Review

## When to use

Use this skill for auth, authorization, APIs, user data, secrets, public forms, permissions, RLS, CORS, rate limits, headers, logs, dependencies, or production security concerns.

## Inputs to inspect

- Security-sensitive code paths and configuration.
- API handlers, schemas, validation, storage, logs, and error responses.
- Auth, authorization, permission, CORS, rate limit, and header settings.
- Dependency manifests or lockfiles when present.
- `AGENTS.md`, ADRs, and relevant security or operational docs.

## Workflow steps

1. Identify the protected assets, trust boundaries, and exposed entrypoints.
2. Check authentication and authorization on the server side.
3. Treat client-side validation as UX only; verify server-side validation.
4. Check secrets handling, logs, error messages, and API responses for data exposure.
5. Check CORS, rate limits, public forms, security headers, dependency risks, and storage permissions where applicable.
6. Tie every security claim to code, config, docs, or command output.
7. Rank findings by risk and recommend concrete fixes.

## Evidence required

- Files, settings, or endpoints inspected.
- Risk level for each finding.
- Evidence for each security claim.
- Recommended fix and verification step.

## Done criteria

- Relevant security surfaces are inspected.
- Findings are evidence-backed and risk-ranked.
- No security claim is made without evidence.
- Remaining unknowns are explicit.

## Failure/stop conditions

- Stop if required production configuration or deployment context is unavailable.
- Stop before assuming client-side checks protect data.
- Stop if validation would require unauthorized access, live attack traffic, or destructive testing.
