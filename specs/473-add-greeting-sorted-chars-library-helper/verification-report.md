## Verification Report

**Issue**: #473
**Verification head**: 41586e694cc37c463747827223b95593893963da

### Implementation Status: Pass

### Executive Summary

`greeting_sorted_chars(name)` is delivered in `src/nmg_sdlc_smoke/greet.py`, re-exported from `nmg_sdlc_smoke`, documented in the README, and covered by five pytest-bdd scenarios (`@SCN001`-`@SCN005`). The closed review (scoped, at `614ad6ef8e0f6384cba0c0864a5fcc6a57b9e2b2`) found no finding above `info`. The only commit after the reviewed head, `41586e6`, changes `VERSION` (3.126.0 -> 3.127.0) and `CHANGELOG.md` (the version step).

Important limitation: `steering/manifest.json` registers no validations, so the registered pre-merge gate ran nothing (`no_validation_registered`). The gate's coverage is complete because zero validations are declared, not because tests ran at this head. Test evidence comes only from implement's runs at `614ad6e` (see Test Results).

### Issue Scope

<!-- nmg-sdlc-issue-scope: {"issueNumber":473,"specPath":"specs/473-add-greeting-sorted-chars-library-helper","status":"implicit_single_issue","delivery":{"acceptanceCriteria":["AC1","AC2","AC3","AC4","AC5"],"functionalRequirements":["FR1","FR2","FR3","FR4","FR5"],"tasks":["T001","T002"],"scenarios":["SCN001","SCN002","SCN003","SCN004","SCN005"]},"regression":{"acceptanceCriteria":[],"functionalRequirements":[],"scenarios":[]}} -->

- Active issue: #473
- Spec: `specs/473-add-greeting-sorted-chars-library-helper`
- Manifest: implicit single issue
- Resolver status: `implicit_single_issue`
- Delivery: AC [AC1, AC2, AC3, AC4, AC5]; FR [FR1, FR2, FR3, FR4, FR5]; scenarios [SCN001, SCN002, SCN003, SCN004, SCN005]
- Regression: none

### Deterministic Steering Artifact and Ceiling

- Artifact: `.nmg-sdlc/verification/473.json`, head `41586e694cc37c463747827223b95593893963da`, generated 2026-12-09T07:20:19.693Z, duration 129 ms
- Ceiling: none
- Coverage: declared 0, recorded 0, complete true; missing/duplicate/unknown empty
- Selection: none declared (no top-level `selection` in `steering/manifest.json`)
- Warning: `no_validation_registered` - the manifest registers no validation, so the gate ran nothing
- Carried results: none (no results exist to carry)

### Acceptance Criteria

- [x] AC1: Sorted characters of an ASCII greeting - `greet.py:41-42`; `@SCN001` asserts `str` result `' ,AHadello'` via the public import (real entry point)
- [x] AC2: Duplicates kept, digits and spaces ordered by code point - `@SCN002` (real entry point)
- [x] AC3: Non-ASCII characters and combining marks, no normalization - `@SCN003` (real entry point). Delivered per FR1; the Approved spec's decomposed literal has a typo (see Remaining Issues)
- [x] AC4: Invalid names keep the existing error - `greet.py:42` delegates to `greet`; `@SCN004` covers `""`, whitespace, `None`, `42` (real entry point)
- [x] AC5: Public export and documentation - `__init__.py` import and `__all__`; README `## Library`; `@SCN005` runs the README example in a subprocess (real entry point)

No criterion's tests mock the path under test.

### Regression Obligations

None declared. The diff is additive: no existing export or behaviour was removed.

### Architecture Review

| Area | Score (1-5) |
|------|-------------|
| SOLID Principles | 5 |
| Security | 5 |
| Performance | 5 |
| Testability | 4 |
| Error Handling | 5 |

Average: 4.8. Testability is 4 because of info notes F5 and F6 (only SCN001 checks the exact `str` type; SCN004 asserts inside the When step; the README subprocess has no timeout).

### Test Coverage

| AC | Scenario | Implementation | Status |
|----|----------|----------------|--------|
| AC1 | `@SCN001` | `tests/features/steps/test_greeting_sorted_chars_steps.py` | Implemented |
| AC2 | `@SCN002` | `tests/features/steps/test_greeting_sorted_chars_steps.py` | Implemented |
| AC3 | `@SCN003` | `tests/features/steps/test_greeting_sorted_chars_steps.py` | Implemented |
| AC4 | `@SCN004` | `tests/features/steps/test_greeting_sorted_chars_steps.py` | Implemented |
| AC5 | `@SCN005` | `tests/features/steps/test_greeting_sorted_chars_steps.py` | Implemented |

- Test-layer findings: none. All new tests are `bdd` scenario implementations; no duplicate AC tests, no non-kept types. Implement `justifiedTests`: none.
- Test execution: registered gate ran nothing at this head.

### Test Results

| Validation | Tier | Selection | Result | Head | Duration |
|------------|------|-----------|--------|------|----------|
| Registered steering gate | n/a | n/a | Ran nothing (0 declared) | 41586e6 | 129 ms |
| `python -m pytest tests/features/steps/test_greeting_sorted_chars_steps.py` (implement) | not registered | n/a | 5 passed | 614ad6e | not recorded |
| `python -m pytest` (implement) | not registered | n/a | 1254 passed, 2 skipped | 614ad6e | not recorded |
| `python -m pytest tests/features` (implement) | not registered | n/a | 564 passed, 2 skipped | 614ad6e | not recorded |
| `python -m ruff check .` (implement) | not registered | n/a | clean | 614ad6e | not recorded |

The implement runs were on Python 3.14.7 and are recorded only in implement's scratchpad logs, not in the registered artifact. No test ran at `41586e6`; the only change since `614ad6e` is `VERSION` and `CHANGELOG.md`. GitHub Actions `Python CI` runs the same pytest and Ruff commands on the pull request.

### Smoke Lifecycle Evidence

No `repository.nmg-sdlc-smoke` or `project.nmg-sdlc-smoke` validation is registered in `steering/manifest.json`, so there is no smoke lifecycle result to report.

### Fixes Applied

| Severity | Category | Location | Issue | Fix | Routing |
|----------|----------|----------|-------|-----|---------|
| major | acceptance | `tests/features/steps/test_greeting_sorted_chars_steps.py:201` | Earlier review F1: decomposed AC3 expectation used the spec's one-`o` literal, which FR1 cannot produce | Implement changed the literal to `' ,HZeelloo'` + U+0308 in `614ad6e` | direct |

### Remaining Issues

| Severity | Category | Location | Issue | Reason Not Fixed |
|----------|----------|----------|-------|------------------|
| info | spec | `specs/473-.../requirements.md:38`, `tasks.md:39` | F3: decomposed AC3 literal `' ,HZeello'` + U+0308 has one `o`; FR1 gives `' ,HZeelloo'` + U+0308 | Spec files are read-only to verify and implement; the spec owner should correct them |
| info | configuration | `steering/manifest.json` | F2: no validations registered, so the pre-merge gate runs nothing | Existing project configuration, outside this issue's scope |
| info | style | `tests/features/steps/test_greeting_sorted_chars_steps.py:184-186` | F4: multi-line decorator is not `ruff format` output | Project requires only `ruff check`, which passes |
| info | testability | `tests/features/steps/test_greeting_sorted_chars_steps.py` | F5/F6: type check only in SCN001; SCN004 raise asserted in When step; README subprocess has no timeout | Not required by the spec; matches sibling step files |

### Recommendation

Ready for PR. Consider registering the pytest, pytest-bdd and Ruff commands as steering validations so the gate actually runs them.
