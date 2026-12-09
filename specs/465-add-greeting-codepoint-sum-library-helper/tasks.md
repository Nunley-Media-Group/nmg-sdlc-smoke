# Tasks: Add greeting_codepoint_sum library helper

**Issue**: #465
**Date**: 2026-12-08
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_codepoint_sum

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_codepoint_sum(name: str) -> int` exactly as in design.md, immediately after `greeting_codepoints` (AC1, AC2, AC3, FR1, FR2, FR3).
- In `__init__.py`:
  - add `from .greet import greeting_codepoint_sum as greeting_codepoint_sum` between the `greeting_cobol_case` and `greeting_codepoints` imports;
  - add the `__all__` entry `"greeting_codepoint_sum"` between `"greeting_cobol_case"` and `"greeting_codepoints"`;
  - remove no existing export (AC4, FR4).
- In README `## Library`:
  - add `greeting_codepoint_sum,` immediately before `greeting_codepoints,` in the import list;
  - add `greeting_codepoint_sum("Ada")  # 838` after the `greeting_codepoints("Ada")` example line;
  - add the exact `greeting_codepoint_sum` prose line from design.md immediately after the `greeting_codepoints` prose line (AC4, FR5).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_codepoint_sum_library_helper.feature`, `tests/features/steps/test_greeting_codepoint_sum_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_codepoint_sum_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_trigrams_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_codepoint_sum("Ada")` has `type(...) is int` and equals `838`.
- `@SCN002` (AC2): for `"Ada Lovelace"`, `"Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"`, and `"Zoe\N{COMBINING DIAERESIS}"`:
  - assert each result has `type(...) is int`;
  - assert each result equals `sum(greeting_codepoints(name))`;
  - assert the results are `1681`, `1012`, and `1654` respectively.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_codepoint_sum` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_codepoint_sum("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "838\n", "")`;
  - `"greeting_codepoint_sum" in nmg_sdlc_smoke.__all__`;
  - every name in a `PRIOR_EXPORTS` tuple remains in `__all__`. The tuple is a literal copy of `nmg_sdlc_smoke.__all__` as it was before this issue;
  - the exact `greeting_codepoint_sum` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_codepoint_sum_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #465 | 2026-12-08 | Initial feature tasks |
