# Tasks: Add greeting_train_case library helper

**Issue**: #447
**Date**: 2026-12-07
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_train_case

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_train_case(name: str) -> str` exactly as in design.md, immediately after `greeting_constant_case` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_train_case as greeting_train_case` between the `greeting_titlecase` and `greeting_unicode_names` imports;
  - add the `__all__` entry `"greeting_train_case"` between `"greeting_titlecase"` and `"greeting_unicode_names"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_train_case,` after `greeting_constant_case,` in the import list;
  - add `greeting_train_case("Ada Lovelace")  # "Hello-Ada-Lovelace"` after the `greeting_constant_case("Ada Lovelace")` example;
  - add the exact `greeting_train_case` prose line from design.md immediately after the `greeting_constant_case` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_train_case_library_helper.feature`, `tests/features/steps/test_greeting_train_case_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_train_case_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_constant_case_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_train_case("Ada")` is a `str` equal to `"Hello-Ada"`, `greeting_train_case("Ada Lovelace")` equals `"Hello-Ada-Lovelace"`, and `greeting_train_case(" Ada ")` equals `"Hello-Ada"`.
- `@SCN002` (AC2):
  - assert `greeting_train_case("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` equals `"Hello-Zoe"`, `greeting_train_case("O'Brien")` equals `"Hello-O-Brien"`, and `greeting_train_case("R2-D2")` equals `"Hello-R2-D2"`;
  - assert `greeting_train_case("2pac")` equals `"Hello-2pac"`, `greeting_train_case("a\tb")` equals `"Hello-A-B"`, and `greeting_train_case("\N{CJK UNIFIED IDEOGRAPH-674E}")` equals `"Hello"`;
  - for each of these six names, assert `result.replace("-", "") == greeting_pascal_case(name)` and `result.lower() == greeting_slug(name)`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_train_case` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_train_case("Ada Lovelace"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "Hello-Ada-Lovelace\n", "")`;
  - `"greeting_train_case" in nmg_sdlc_smoke.__all__`;
  - every name in the export set checked by `test_greeting_constant_case_steps.py` (copied into the new file), plus `"greeting_constant_case"`, remains in `__all__`;
  - the exact `greeting_train_case` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_train_case_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #447 | 2026-12-07 | Initial feature tasks |
