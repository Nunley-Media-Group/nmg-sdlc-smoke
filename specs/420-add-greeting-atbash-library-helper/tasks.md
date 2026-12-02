# Tasks: Add greeting_atbash library helper

**Issue**: #420
**Date**: 2026-12-02
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_atbash

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_atbash(name: str) -> str` exactly as in design.md, immediately after `greeting_rot47` (AC1, AC2, AC3, AC4, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_atbash as greeting_atbash` immediately after the `greeting_rot47` import;
  - add the `__all__` entry `"greeting_atbash"` immediately after `"greeting_rot47"`;
  - remove no existing export (AC5, FR3).
- In README `## Library`:
  - add `greeting_atbash,` after `greeting_rot47,` in the import list;
  - add `greeting_atbash("Ada")  # "Svool, Zwz"` after the `greeting_rot47("Ada")` example;
  - add the exact `greeting_atbash` prose line from design.md immediately after the `greeting_rot47` prose line (AC5, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_atbash_library_helper.feature`, `tests/features/steps/test_greeting_atbash_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the five tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_atbash_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_rot47_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_atbash("Ada")` is a `str` equal to `"Svool, Zwz"` and `greeting_atbash("R2-D2")` equals `"Svool, I2-W2"`.
- `@SCN002` (AC2): assert `greeting_atbash("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` equals `"Svool, Al\N{LATIN SMALL LETTER E WITH DIAERESIS}"`.
- `@SCN003` (AC3): with a test-local reference `str.maketrans` table that maps the literal `"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"` to `"ZYXWVUTSRQPONMLKJIHGFEDCBAzyxwvutsrqponmlkjihgfedcba"`, assert `greeting_atbash(name).translate(table) == greet(name)` for `Ada`, `R2-D2`, `Zoë`, and `Mary Ann`.
- `@SCN004` (AC4): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN005` (AC5):
  - `from nmg_sdlc_smoke import greeting_atbash` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_atbash("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "Svool, Zwz\n", "")`;
  - `"greeting_atbash" in nmg_sdlc_smoke.__all__`, and every name in the `PRIOR_EXPORTS` tuple copied from `test_greeting_rot47_steps.py`, plus `greeting_rot47`, remains in `__all__`;
  - the exact `greeting_atbash` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_atbash_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #420 | 2026-12-02 | Initial feature tasks |
