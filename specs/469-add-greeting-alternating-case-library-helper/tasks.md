# Tasks: Add greeting_alternating_case library helper

**Issue**: #469
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_alternating_case

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_alternating_case(name: str) -> str` exactly as in design.md, immediately after `greeting_swapcase` (AC1, AC2, AC3, FR1, FR2, FR3, FR4).
- In `__init__.py`:
  - add `from .greet import greeting_alternating_case as greeting_alternating_case` between the `greeting_alnum_count` and `greeting_ascii85` imports;
  - add the `__all__` entry `"greeting_alternating_case"` between `"greeting_alnum_count"` and `"greeting_ascii85"`;
  - remove no existing export (AC4, FR5).
- In README `## Library`:
  - add `greeting_alternating_case,` immediately after `greeting_alnum_count,` in the import list;
  - add `greeting_alternating_case("Ada")  # "hElLo, AdA"` after the `greeting_swapcase("Ada")` example line;
  - add the exact `greeting_alternating_case` prose line from design.md immediately after the `greeting_swapcase` prose line (AC4, FR6).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_alternating_case_library_helper.feature`, `tests/features/steps/test_greeting_alternating_case_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_alternating_case_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_codepoint_sum_steps.py`. Write non-ASCII inputs and expected values as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_alternating_case("Ada")` has `type(...) is str` and equals `"hElLo, AdA"`.
- `@SCN002` (AC2): for `"Ada Lovelace"`, `"R2-D2"`, `"Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"`, `"Zoe\N{COMBINING DIAERESIS}"`, and `"\N{CJK UNIFIED IDEOGRAPH-674E} Ada"`:
  - assert the results are `"hElLo, AdA lOvElAcE"`, `"hElLo, R2-d2"`, `"hElLo, Zo\N{LATIN CAPITAL LETTER E WITH DIAERESIS}"`, `"hElLo, ZoE\N{COMBINING DIAERESIS}"`, and `"hElLo, \N{CJK UNIFIED IDEOGRAPH-674E} aDa"` respectively;
  - assert `result.lower() == greet(name).lower()` for each.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_alternating_case` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_alternating_case("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "hElLo, AdA\n", "")`;
  - `"greeting_alternating_case" in nmg_sdlc_smoke.__all__`;
  - every name in a `PRIOR_EXPORTS` tuple remains in `__all__`. The tuple is a literal copy of `nmg_sdlc_smoke.__all__` as it was before this issue;
  - the exact `greeting_alternating_case` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_alternating_case_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #469 | 2026-12-09 | Initial feature tasks |
