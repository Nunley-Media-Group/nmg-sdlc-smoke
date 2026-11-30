# Verification Report

**Issue**: #399
**Verification head**: ae00eb6edfe6c927a70ecf3f1aa4699b568f73c0

## Implementation Status: Pass

## Executive Summary

`greeting_unicode_names(name)` is implemented in `src/nmg_sdlc_smoke/greet.py:36-37` as `[unicodedata.name(ch, f"U+{ord(ch):04X}") for ch in greet(name)]`. It is re-exported from `nmg_sdlc_smoke` and documented in the README. The full review of source head `0f0c3bf8d02f4dea2e80f45bde58f4553eca9f55` returned one `minor` finding (F1) and three `info` notes. Repair commit `9083d2b` fixed F1 inside the one file it named, replacing the literal U+0378 character in the AC3 step with the `"A͸"` escape. Because the repair stayed inside that file, the review was not repeated. The gate head `ae00eb6` adds only the version step (`VERSION` 3.103.0 to 3.104.0) and the `CHANGELOG.md` entry.

The registered pre-merge gate ran once at this head. It completed with `ok: true`, coverage `declared: 0, recorded: 0, complete: true`, and the warning `no_validation_registered`. `steering/manifest.json` registers no validation, so **the gate ran no validations**. No result was run, reused or carried. The only evidence that tests ran is the implement handoff's own account (see Test Results).

Architecture average: 4.8 / 5.

## Issue Scope

<!-- nmg-sdlc-issue-scope: {"issueNumber":399,"specPath":"specs/399-add-greeting-unicode-names-library-helper","status":"implicit_single_issue","delivery":{"acceptanceCriteria":["AC1","AC2","AC3","AC4","AC5"],"functionalRequirements":["FR1","FR2","FR3","FR4","FR5"],"tasks":["T001","T002"],"scenarios":["SCN001","SCN002","SCN003","SCN004","SCN005"]},"regression":{"acceptanceCriteria":[],"functionalRequirements":[],"scenarios":[]}} -->

- Active issue: #399
- Spec: `specs/399-add-greeting-unicode-names-library-helper`
- Manifest: implicit single issue
- Resolver status: `implicit_single_issue`
- Delivery: AC [AC1, AC2, AC3, AC4, AC5]; FR [FR1, FR2, FR3, FR4, FR5]; tasks [T001, T002]; scenarios [SCN001, SCN002, SCN003, SCN004, SCN005]
- Regression: none declared

## Delivery Validation

- Local verification: Pass (the registered gate is complete but runs zero validations)
- PR evidence: Not required

## Deterministic Steering Artifact and Ceiling

- Artifact: `.nmg-sdlc/verification/399.json`, head `ae00eb6edfe6c927a70ecf3f1aa4699b568f73c0`, run started 2026-11-30T07:48:58.436Z, took 52 ms
- Ceiling: none
- Coverage: declared 0, recorded 0, complete true; nothing missing, duplicated or unknown
- Selection: none declared. No change selection exists, so no selection call or coverage run took place.
- Warnings: `no_validation_registered`: steering/manifest.json registers no validation, so the gate ran nothing

## Acceptance Criteria

Source: the review record `.nmg-sdlc/verification/399-review.json` (full mode, reviewed head 0f0c3bf), plus the F1 repair at 9083d2b.

- [x] AC1: Returns one Unicode name per code point of the greeting. `greet.py:36-37`; SCN001 calls the public helper and checks the names, including GRINNING FACE as one tail entry. Exercised through the real entry point.
- [x] AC2: Combining marks are separate entries and the input is not normalized. SCN002 checks that `"Zoe\N{COMBINING DIAERESIS}"` gives COMBINING DIAERESIS as its own entry. Exercised through the real entry point.
- [x] AC3: Code points with no name get the `U+XXXX` placeholder. `greet.py:37` passes it as the `unicodedata.name` default. SCN003 checks the control character U+0001 and the unassigned U+0378, which since 9083d2b is written as the `"A͸"` escape (step line 218). Exercised through the real entry point.
- [x] AC4: Invalid names raise `ValueError("name must not be blank")`, because `greet(name)` runs first. SCN004 checks four invalid inputs. Exercised through the real entry point.
- [x] AC5: The helper is exported and documented: `__init__.py:84,181` and `README.md:37,123,247`. SCN005 checks the export, the README example and the prose line. Exercised through the real entry point.

No criterion has tests that mock the path under test.

## Requirements and Design Paths

- FR1 to FR5: pass (greet.py:36-37; the placeholder default at greet.py:37; validation delegated to `greet`; __init__.py:84/181; README.md:37/123/247)
- DP1, invalid-name propagation: pass. DP2, unnamed code points take the placeholder: pass. DP3, astral code points count as single entries: pass. DP4, combining marks are not normalized: pass.
- Consumers CN1 to CN3 (the package export, the README, the feature and its steps): pass. CN4, the CHANGELOG and VERSION: not applicable at review. Both are now prepared at the gate head.

## Architecture Review

| Area | Score (1-5) |
|------|-------------|
| SOLID Principles | 5 |
| Security | 5 |
| Performance | 5 |
| Testability | 4 |
| Error Handling | 5 |

Average: 4.8. Testability was scored 4 at review because of F1, the invisible literal U+0378 in a step input. That finding is now repaired.

## Test Coverage

| AC | Scenario | Implementation | Status |
|----|----------|----------------|--------|
| AC1 | `@SCN001` | `tests/features/steps/test_greeting_unicode_names_steps.py` | Implemented |
| AC2 | `@SCN002` | `tests/features/steps/test_greeting_unicode_names_steps.py` | Implemented |
| AC3 | `@SCN003` | `tests/features/steps/test_greeting_unicode_names_steps.py` | Implemented |
| AC4 | `@SCN004` | `tests/features/steps/test_greeting_unicode_names_steps.py` | Implemented |
| AC5 | `@SCN005` | `tests/features/steps/test_greeting_unicode_names_steps.py` | Implemented |

- Test-layer findings: none. The only kept layer is `bdd`, and every added test is a scenario implementation. The implement handoff lists no `justifiedTests`.
- Test execution: Pass, as reported by implement (see below). The gate did not run it.

## Test Results

| Validation | Tier | Selection | Status | Duration | Source |
|------------|------|-----------|--------|----------|--------|
| (none registered) | n/a | n/a | n/a | n/a | gate at ae00eb6: 0 declared, 0 recorded |
| scenario file `test_greeting_unicode_names_steps.py` | none | none | 5 passed | not recorded | implement handoff at 9083d2b; self-reported, no log |
| `python -m pytest` | none | none | 1159 passed, 2 skipped | not recorded | implement handoff at 9083d2b; self-reported, no log |
| `python -m pytest tests/features` | none | none | 469 passed, 2 skipped | not recorded | implement handoff at 9083d2b; self-reported, no log |
| `python -m ruff check .` | none | none | passed | not recorded | implement handoff at 9083d2b; self-reported, no log |

No result was carried, because there are no registered results to carry. The implement runs listed above took place at 9083d2b. The only later change is `VERSION` and `CHANGELOG.md`, and neither is executable source. This gate did not re-run those commands.

## Smoke Lifecycle Evidence

Not applicable. Neither `repository.nmg-sdlc-smoke` nor `project.nmg-sdlc-smoke` is registered in `steering/manifest.json`.

## Fixes Applied

| Finding | Severity | Fix | Routing |
|---------|----------|-----|---------|
| F1: the AC3 step passed a literal invisible U+0378 character | minor | Replaced it with the `"A͸"` escape in commit 9083d2b | implement |

## Remaining Issues

| Severity | Category | Location | Issue | Reason Not Fixed |
|----------|----------|----------|-------|------------------|
| info | Verification | `steering/manifest.json` | No validation is registered, so the pre-merge gate runs nothing. The test evidence comes only from implement's own report. | This is project steering configuration and outside the scope of #399 |
| info | Design | `src/nmg_sdlc_smoke/__init__.py` | The import and the `__all__` entry sit in ruff-sorted position, not literally after `greeting_codepoints` as the design says | Ruff sorting rules (I001, RUF022) require this order |
| info | Docs | `README.md:246,248` | The new prose line has blank lines on both sides, where neighbouring helper lines are contiguous | It renders the same, and the design's one-blank-line rule is met |

## Recommendation

Ready for PR. Registering pytest and ruff validations in `steering/manifest.json` would give future gates independent evidence.
