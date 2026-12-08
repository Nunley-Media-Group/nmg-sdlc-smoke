# Tasks: Add greeting_path_case library helper

**Issue**: #453
**Date**: 2026-12-07
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_path_case

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_path_case(name: str) -> str` exactly as in design.md, immediately after `greeting_dot_case` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_path_case as greeting_path_case` between the `greeting_pascal_case` and `greeting_punctuation_count` imports;
  - add the `__all__` entry `"greeting_path_case"` between `"greeting_pascal_case"` and `"greeting_punctuation_count"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_path_case,` after `greeting_dot_case,` in the import list;
  - add `greeting_path_case("Ada Lovelace")  # "hello/ada/lovelace"` after the `greeting_dot_case("Ada Lovelace")` example;
  - add the exact `greeting_path_case` prose line from design.md immediately after the `greeting_dot_case` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_path_case_library_helper.feature`, `tests/features/steps/test_greeting_path_case_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_path_case_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_dot_case_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_path_case("Ada")` is a `str` equal to `"hello/ada"`, `greeting_path_case("Ada Lovelace")` equals `"hello/ada/lovelace"`, and `greeting_path_case(" Ada ")` equals `"hello/ada"`.
- `@SCN002` (AC2):
  - assert `greeting_path_case("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` equals `"hello/zoe"`, `greeting_path_case("O'Brien")` equals `"hello/o/brien"`, and `greeting_path_case("R2-D2")` equals `"hello/r2/d2"`;
  - assert `greeting_path_case("2pac")` equals `"hello/2pac"`, `greeting_path_case("a\tb")` equals `"hello/a/b"`, `greeting_path_case("a/b")` equals `"hello/a/b"`, and `greeting_path_case("\N{CJK UNIFIED IDEOGRAPH-674E}")` equals `"hello"`;
  - for each of these seven names, assert the result does not start or end with `/`, does not contain `//`, `result.replace("/", "_") == greeting_snake_case(name)`, and `result.replace("/", ".") == greeting_dot_case(name)`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_path_case` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_path_case("Ada Lovelace"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "hello/ada/lovelace\n", "")`;
  - `"greeting_path_case" in nmg_sdlc_smoke.__all__`;
  - every name in the export sets checked by `test_greeting_dot_case_steps.py` (copied into the new file), plus `"greeting_dot_case"`, remains in `__all__`;
  - the exact `greeting_path_case` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_path_case_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #453 | 2026-12-07 | Initial feature tasks |
