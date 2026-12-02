# Tasks: Add greeting_reversed_words library helper

**Issue**: #414
**Date**: 2026-12-02
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_reversed_words

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_reversed_words(name: str) -> str` exactly as in design.md, immediately after `greeting_reversed` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_reversed_words as greeting_reversed_words` immediately after the `greeting_reversed` import;
  - add the `__all__` entry `"greeting_reversed_words"` immediately after `"greeting_reversed"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_reversed_words,` after `greeting_reversed,` in the import list;
  - add `greeting_reversed_words("Mary Ann")  # "Ann Mary Hello,"` after the `greeting_reversed("Ada")` example;
  - add the exact `greeting_reversed_words` prose line from design.md immediately after the `greeting_reversed` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_reversed_words_library_helper.feature`, `tests/features/steps/test_greeting_reversed_words_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_reversed_words_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_octal_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_reversed_words("Ada")` is a `str` equal to `Ada Hello,` and `greeting_reversed_words("Mary Ann")` equals `Ann Mary Hello,`.
- `@SCN002` (AC2):
  - `greeting_reversed_words("Ada  \t Lovelace")` equals `Lovelace Ada Hello,`;
  - `greeting_reversed_words("\N{CJK UNIFIED IDEOGRAPH-674E} \N{CJK UNIFIED IDEOGRAPH-5C0F}\N{CJK UNIFIED IDEOGRAPH-9F99}")` equals `"\N{CJK UNIFIED IDEOGRAPH-5C0F}\N{CJK UNIFIED IDEOGRAPH-9F99} \N{CJK UNIFIED IDEOGRAPH-674E} Hello,"`;
  - for `Ada`, `Mary Ann`, `O'Brien`, and that CJK name, `result.split() == list(reversed(greeting_words(name)))` and `result == " ".join(result.split())`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_reversed_words` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_reversed_words("Mary Ann"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "Ann Mary Hello,\n", "")`;
  - `"greeting_reversed_words" in nmg_sdlc_smoke.__all__`, and every name in the `PRIOR_EXPORTS` tuple copied from `test_greeting_octal_steps.py`, plus the names that file adds to it and `greeting_octal`, remains in `__all__`;
  - the exact `greeting_reversed_words` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_reversed_words_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #414 | 2026-12-02 | Initial feature tasks |
