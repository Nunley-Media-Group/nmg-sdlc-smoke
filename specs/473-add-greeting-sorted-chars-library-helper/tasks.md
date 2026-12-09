# Tasks: Add greeting_sorted_chars library helper

**Issue**: #473
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_sorted_chars

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_sorted_chars(name: str) -> str` exactly as in design.md, immediately after `greeting_codepoint_sum` (AC1, AC2, AC3, AC4, FR1, FR2, FR3).
- In `__init__.py`:
  - add `from .greet import greeting_sorted_chars as greeting_sorted_chars` between the `greeting_snake_case` and `greeting_space_count` imports;
  - add the `__all__` entry `"greeting_sorted_chars"` between `"greeting_snake_case"` and `"greeting_space_count"`;
  - remove no existing export (AC5, FR4).
- In README `## Library`:
  - add `greeting_sorted_chars,` immediately after `greeting_snake_case,` in the import list;
  - add `greeting_sorted_chars("Ada")  # " ,AHadello"` after the `greeting_codepoint_sum("Ada")  # 838` example line;
  - add the exact `greeting_sorted_chars` prose line from design.md as its own paragraph immediately after the `greeting_codepoint_sum` prose line (AC5, FR5).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_sorted_chars_library_helper.feature`, `tests/features/steps/test_greeting_sorted_chars_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the five tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_sorted_chars_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_codepoint_sum_steps.py`. Write non-ASCII inputs and expected values as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_sorted_chars("Ada")` has `type(...) is str` and equals `" ,AHadello"`.
- `@SCN002` (AC2): assert `"Ada Lovelace"` and `"x2y"` give `"  ,AHLaacdeeellloov"` and `" ,2Helloxy"` respectively.
- `@SCN003` (AC3):
  - assert `"Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"` gives `" ,HZelloo\N{LATIN SMALL LETTER E WITH DIAERESIS}"`;
  - assert `"Zoe\N{COMBINING DIAERESIS}"` gives `" ,HZeello\N{COMBINING DIAERESIS}"`;
  - assert the two results are not equal (no normalization).
- `@SCN004` (AC4): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN005` (AC5):
  - `from nmg_sdlc_smoke import greeting_sorted_chars` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_sorted_chars("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, " ,AHadello\n", "")`;
  - `"greeting_sorted_chars" in nmg_sdlc_smoke.__all__`;
  - every name in a `PRIOR_EXPORTS` tuple remains in `__all__`. The tuple is a literal copy of `nmg_sdlc_smoke.__all__` as it was before this issue;
  - the exact `greeting_sorted_chars` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_sorted_chars_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #473 | 2026-12-09 | Initial feature tasks |
