# Tasks: Add greeting_without_whitespace library helper

**Issue**: #431
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_without_whitespace

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_without_whitespace(name: str) -> str` exactly as in design.md, immediately after `greeting_without_punctuation` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_without_whitespace as greeting_without_whitespace` immediately after the `greeting_without_punctuation` import;
  - add the `__all__` entry `"greeting_without_whitespace"` immediately after `"greeting_without_punctuation"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_without_whitespace,` after `greeting_without_punctuation,` in the import list;
  - add `greeting_without_whitespace("Ada")  # "Hello,Ada"` after the `greeting_without_punctuation("Ada")` example;
  - add the exact `greeting_without_whitespace` prose line from design.md immediately after the `greeting_without_punctuation` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_without_whitespace_library_helper.feature`, `tests/features/steps/test_greeting_without_whitespace_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_without_whitespace_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_without_punctuation_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_without_whitespace("Ada")` is a `str` equal to `"Hello,Ada"`, `greeting_without_whitespace("Mary Ann")` equals `"Hello,MaryAnn"`, and `greeting_without_whitespace(" Ada ")` equals `"Hello,Ada"`.
- `@SCN002` (AC2):
  - assert `greeting_without_whitespace("a\tb\nc")` equals `"Hello,abc"` and `greeting_without_whitespace("Ana\N{NO-BREAK SPACE}Lu")` equals `"Hello,AnaLu"`;
  - assert `greeting_without_whitespace("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` equals `"Hello,Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"` and `greeting_without_whitespace("O'Brien")` equals `"Hello,O'Brien"`;
  - for each of these four names, assert the result equals `"".join(c for c in greet(name) if not c.isspace())`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_without_whitespace` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_without_whitespace("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "Hello,Ada\n", "")`;
  - `"greeting_without_whitespace" in nmg_sdlc_smoke.__all__`, and every name in the `PRIOR_EXPORTS` and `NEW_EXPORTS` tuples copied from `test_greeting_without_punctuation_steps.py`, plus `greeting_rot47`, `greeting_uuid5`, `greeting_without_vowels`, and `greeting_without_punctuation`, remains in `__all__`;
  - the exact `greeting_without_whitespace` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_without_whitespace_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #431 | 2026-12-03 | Initial feature tasks |
