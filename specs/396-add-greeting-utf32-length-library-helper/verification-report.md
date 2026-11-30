# Verification Report

**Issue**: #396
**Verification head**: 3a50ccaf6dd93285b4b13efad0d0ef78c3e302fd

## Implementation Status: Pass

## Executive Summary

`greeting_utf32_length(name)` is implemented in `src/nmg_sdlc_smoke/greet.py` as `len(greet(name).encode("utf-32-le")) // 4`. It is re-exported from `nmg_sdlc_smoke` and documented in the README. The review of source head `965e968544a30a7b6a796479f6b155295d1e332b` was a full review and passed with no finding above `info`. The gate head `3a50cca` adds only the version step (`VERSION` 3.103.0) and the `CHANGELOG.md` entry on top of the reviewed source.

The registered pre-merge gate ran once at this head. It completed with `ok: true`, coverage `declared: 0, recorded: 0, complete: true`, and the warning `no_validation_registered`. `steering/manifest.json` registers no validation, so **the gate ran no validations**. No result was run, reused or carried. The only evidence that tests ran is the implement handoff's own account (see Test Results).

Architecture average: 4.8 / 5.

## Issue Scope

<!-- nmg-sdlc-issue-scope: {"issueNumber":396,"specPath":"specs/396-add-greeting-utf32-length-library-helper","status":"implicit_single_issue","delivery":{"acceptanceCriteria":["AC1","AC2","AC3","AC4"],"functionalRequirements":["FR1","FR2","FR3","FR4"],"tasks":["T001","T002"],"scenarios":["SCN001","SCN002","SCN003","SCN004"]},"regression":{"acceptanceCriteria":[],"functionalRequirements":[],"scenarios":[]}} -->

- Active issue: #396
- Spec: `specs/396-add-greeting-utf32-length-library-helper`
- Manifest: implicit single issue
- Resolver status: `implicit_single_issue`
- Delivery: AC [AC1, AC2, AC3, AC4]; FR [FR1, FR2, FR3, FR4]; tasks [T001, T002]; scenarios [SCN001, SCN002, SCN003, SCN004]
- Regression: none declared

## Delivery Validation

- Local verification: Pass (the registered gate is complete but runs zero validations)
- PR evidence: Not required

## Deterministic Steering Artifact and Ceiling

- Artifact: `.nmg-sdlc/verification/396.json`, head `3a50ccaf6dd93285b4b13efad0d0ef78c3e302fd`, run started 2026-11-30T06:51:22.043Z, took 43 ms
- Ceiling: none
- Coverage: declared 0, recorded 0, complete true; nothing missing, duplicated or unknown
- Selection: none declared. No change selection exists, so no selection call or coverage run took place.
- Warnings: `no_validation_registered`: steering/manifest.json registers no validation, so the gate ran nothing

## Acceptance Criteria

Source: the review record `.nmg-sdlc/verification/396-review.json` (full mode, reviewed head 965e968).

- [x] AC1: Returns the UTF-32 code-unit count of the greeting: `greet.py:42-43`. SCN001 drives the public import and checks Ada, Zoë, 李雷, "Ada 😀" and 😀, expecting [10, 10, 9, 12, 8]. Exercised through the real entry point.
- [x] AC2: Counts code points, with no surrogate pairs and no normalization. SCN002 expects 8 for U+1F600, where `greeting_utf16_length` gives 9, and 11 for decomposed "Zoë". Exercised through the real entry point.
- [x] AC3: Invalid names raise `ValueError("name must not be blank")`, because `greet(name)` runs first. SCN003 checks "", " \t", None and 42. Exercised through the real entry point.
- [x] AC4: The helper is exported and documented in `__init__.py:90,186` and `README.md:108,125,249`. SCN004 runs the README example in a subprocess, checks that `__all__` still holds all 93 earlier exports, and checks the prose line. Exercised through the real entry point.

No criterion has tests that mock the path under test.

## Requirements and Design Paths

- FR1 to FR4: pass (greet.py:42-43; greet.py:43 delegates validation; __init__.py:90/186; README.md:108/125/249)
- DP1, invalid-name propagation: pass. DP2, encoding without a BOM via `utf-32-le`: pass. "Ada" giving 10 rules out a BOM.
- Consumers C1 to C3: pass. C4, the CHANGELOG and VERSION: not applicable at review. Both are now prepared at the gate head.

## Architecture Review

| Area | Score (1-5) |
|------|-------------|
| SOLID Principles | 5 |
| Security | 5 |
| Performance | 5 |
| Testability | 5 |
| Error Handling | 4 |

Average: 4.8. Error handling: a lone surrogate passes `greet()` and then raises `UnicodeEncodeError`, not `ValueError` (finding F3, info). The design leaves this out of scope, and the sibling helpers behave the same way.

## Test Coverage

| AC | Scenario | Implementation | Status |
|----|----------|----------------|--------|
| AC1 | `@SCN001` | `tests/features/steps/test_greeting_utf32_length_steps.py` | Implemented |
| AC2 | `@SCN002` | `tests/features/steps/test_greeting_utf32_length_steps.py` | Implemented |
| AC3 | `@SCN003` | `tests/features/steps/test_greeting_utf32_length_steps.py` | Implemented |
| AC4 | `@SCN004` | `tests/features/steps/test_greeting_utf32_length_steps.py` | Implemented |

- Test-layer findings: none. The only kept layer is `bdd`, and every added test is a scenario implementation. The implement handoff lists no `justifiedTests`.
- Test execution: Pass, as reported by implement (see below). The gate did not run it.

## Test Results

| Validation | Tier | Selection | Status | Duration | Source |
|------------|------|-----------|--------|----------|--------|
| (none registered) | n/a | n/a | n/a | n/a | gate at 3a50cca: 0 declared, 0 recorded |
| `python -m pytest` | none | none | 1154 passed, 2 skipped | not recorded | implement handoff at 965e968; self-reported, no log |
| `python -m pytest tests/features` | none | none | 464 passed, 2 skipped | not recorded | implement handoff at 965e968; self-reported, no log |
| `python -m ruff check .` | none | none | passed | not recorded | implement handoff at 965e968; self-reported, no log |

No result was carried, because there are no registered results to carry. The implement runs listed above took place at 965e968. The only later change is `VERSION` and `CHANGELOG.md`, and neither is executable source. This gate did not re-run those commands.

## Smoke Lifecycle Evidence

Not applicable. Neither `repository.nmg-sdlc-smoke` nor `project.nmg-sdlc-smoke` is registered in `steering/manifest.json`.

## Fixes Applied

None. The gate phase does not edit source.

## Remaining Issues

| Severity | Category | Location | Issue | Reason Not Fixed |
|----------|----------|----------|-------|------------------|
| info | Verification | `steering/manifest.json` | No validation is registered, so the pre-merge gate runs nothing. The test evidence comes only from implement's own report. | This is project steering configuration and outside the scope of #396 |
| info | Docs | `README.md` | The utf32 prose line runs straight into the swapcase line with no blank line between them. This was already true before this change. | The design requires only the blank line before the new line |
| info | Error handling | `src/nmg_sdlc_smoke/greet.py` | A lone surrogate raises `UnicodeEncodeError` | Out of spec; the sibling helpers behave the same way |

## Recommendation

Ready for PR. Registering pytest and ruff validations in `steering/manifest.json` would give future gates independent evidence.
