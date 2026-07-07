---
name: diagnose
description: Diagnose bugs, failing tests, regressions, slow behavior, or unclear runtime behavior. Use when work must reproduce a problem, identify a feedback loop, test hypotheses, fix the root cause, and verify the fix.
---

# Diagnose

## When to use

Use this skill for bugs, failing tests, regressions, performance problems, unexplained runtime behavior, or user reports that something is broken.

## Inputs to inspect

- The user-reported symptom and expected behavior.
- Relevant tests, logs, commands, traces, screenshots, or fixtures.
- `AGENTS.md` for project commands and constraints.
- `CONTEXT.md` and relevant ADRs when the bug depends on product or domain rules.
- Recent diffs and nearby code paths.

## Workflow steps

1. Reproduce the problem before fixing it.
2. Identify the fastest reliable feedback loop that can show the bug and later prove the fix.
3. Minimize the repro until the remaining inputs and steps are load-bearing.
4. Form multiple falsifiable hypotheses and rank them.
5. Instrument only when it tests a specific hypothesis; tag temporary debug output so it can be removed.
6. Fix the root cause, not only the visible symptom.
7. Add regression coverage when the project has a suitable test seam.
8. Re-run the original feedback loop and relevant broader checks.
9. Remove temporary logs, probes, fixtures, and debug code unless they are intentionally retained as tests.

## Evidence required

- Reproduction command or steps.
- Observed failure output or symptom.
- Hypotheses considered and the evidence that selected the root cause.
- Fix summary tied to the cause.
- Verification output after the fix.

## Done criteria

- The original symptom no longer reproduces.
- Regression coverage exists, or the missing test seam is explicitly reported.
- Relevant checks pass or remaining failures are explained.
- Temporary instrumentation is removed.

## Failure/stop conditions

- Stop and ask for missing artifacts if the issue cannot be reproduced after reasonable attempts.
- Stop before guessing if there is no feedback loop that can verify the symptom.
- Stop before changing unrelated code to make the symptom disappear.
