# Tasks: Add greeting_rot47 library helper

**Issue**: #417
**Date**: 2026-12-02
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_rot47

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_rot47(name: str) -> str` exactly as in design.md, immediately after `greeting_rot13` (AC1, AC2, AC3, AC4, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_rot47 as greeting_rot47` immediately after the `greeting_rot13` import;
  - add the `__all__` entry `"greeting_rot47"` immediately after `"greeting_rot13"`;
  - remove no existing export (AC5, FR3).
- In README `## Library`:
  - add `greeting_rot47,` after `greeting_rot13,` in the import list;
  - add `greeting_rot47("Ada")  # "w6==@[ p52"` after the `greeting_rot13("Ada")` example;
  - add the exact `greeting_rot47` prose line from design.md immediately after the `greeting_rot13` prose line (AC5, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_rot47_library_helper.feature`, `tests/features/steps/test_greeting_rot47_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the five tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_rot47_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_reversed_words_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_rot47("Ada")` is a `str` equal to `"w6==@[ p52"` and `greeting_rot47("R2-D2")` equals `"w6==@[ #a\\sa"`.
- `@SCN002` (AC2): assert `greeting_rot47("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` equals `"w6==@[ +@\N{LATIN SMALL LETTER E WITH DIAERESIS}"`.
- `@SCN003` (AC3): with a test-local reference `str.maketrans` table built from `"".join(chr(c) for c in range(33, 127))` and the same characters rotated by 47, assert `greeting_rot47(name).translate(table) == greet(name)` for `Ada`, `R2-D2`, `Zoë`, and `Mary Ann`.
- `@SCN004` (AC4): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN005` (AC5):
  - `from nmg_sdlc_smoke import greeting_rot47` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_rot47("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "w6==@[ p52\n", "")`;
  - `"greeting_rot47" in nmg_sdlc_smoke.__all__`, and every name in the `PRIOR_EXPORTS` tuple copied from `test_greeting_reversed_words_steps.py`, plus the names that file adds to it and `greeting_reversed_words`, remains in `__all__`;
  - the exact `greeting_rot47` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_rot47_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #417 | 2026-12-02 | Initial feature tasks |
