# Tasks: Add greeting_alternating_case library helper

**Issue**: #468
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_alternating_case

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_alternating_case(name: str) -> str` exactly as in design.md, immediately after `greeting_swapcase` (AC1, AC2, AC3, AC4, FR1, FR2, FR3).
- In `__init__.py`:
  - add `from .greet import greeting_alternating_case as greeting_alternating_case` between the `greeting_alnum_count` and `greeting_ascii85` imports;
  - add the `__all__` entry `"greeting_alternating_case"` between `"greeting_alnum_count"` and `"greeting_ascii85"`;
  - remove no existing export (AC5, FR4).
- In README `## Library`:
  - add `greeting_alternating_case,` immediately after `greeting_alnum_count,` in the import list;
  - add `greeting_alternating_case("Ada")  # "HeLlO, aDa"` after the `greeting_swapcase("Ada")` example line;
  - add the exact `greeting_alternating_case` prose line from design.md as its own paragraph immediately after the `greeting_swapcase` prose line (AC5, FR5).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_alternating_case_library_helper.feature`, `tests/features/steps/test_greeting_alternating_case_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the five tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_alternating_case_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_swapcase_steps.py`. Write non-ASCII inputs and expected values as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_alternating_case("Ada")` has `type(...) is str` and equals `"HeLlO, aDa"`.
- `@SCN002` (AC2): assert `"ADA"`, `"Ada Lovelace"`, and `"x2y"` give `"HeLlO, aDa"`, `"HeLlO, aDa LoVeLaCe"`, and `"HeLlO, x2Y"` respectively.
- `@SCN003` (AC3):
  - assert `"Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"` gives `"HeLlO, zO\N{LATIN SMALL LETTER E WITH DIAERESIS}"`;
  - assert `"Zoe\N{COMBINING DIAERESIS}"` gives `"HeLlO, zOe\N{COMBINING DIAERESIS}"`;
  - assert the two results are not equal (no normalization).
- `@SCN004` (AC4): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN005` (AC5):
  - `from nmg_sdlc_smoke import greeting_alternating_case` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_alternating_case("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "HeLlO, aDa\n", "")`;
  - `"greeting_alternating_case" in nmg_sdlc_smoke.__all__`;
  - every name in a `PRIOR_EXPORTS` tuple remains in `__all__`. The tuple is a literal copy of `nmg_sdlc_smoke.__all__` as it was before this issue;
  - the exact `greeting_alternating_case` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_alternating_case_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #468 | 2026-12-09 | Initial feature tasks |
