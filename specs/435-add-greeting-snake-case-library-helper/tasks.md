# Tasks: Add greeting_snake_case library helper

**Issue**: #435
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_snake_case

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_snake_case(name: str) -> str` exactly as in design.md, immediately after `greeting_slug` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_snake_case as greeting_snake_case` immediately after the `greeting_slug` import;
  - add the `__all__` entry `"greeting_snake_case"` immediately after `"greeting_slug"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_snake_case,` after `greeting_slug,` in the import list;
  - add `greeting_snake_case("Ada Lovelace")  # "hello_ada_lovelace"` after the `greeting_slug("Ada Lovelace")` example;
  - add the exact `greeting_snake_case` prose line from design.md immediately after the `greeting_slug` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_snake_case_library_helper.feature`, `tests/features/steps/test_greeting_snake_case_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_snake_case_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_without_whitespace_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_snake_case("Ada")` is a `str` equal to `"hello_ada"`, `greeting_snake_case("Ada Lovelace")` equals `"hello_ada_lovelace"`, and `greeting_snake_case(" Ada ")` equals `"hello_ada"`.
- `@SCN002` (AC2):
  - assert `greeting_snake_case("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` equals `"hello_zoe"` and `greeting_snake_case("O'Brien")` equals `"hello_o_brien"`;
  - assert `greeting_snake_case("R2-D2")` equals `"hello_r2_d2"`, `greeting_snake_case("a\tb")` equals `"hello_a_b"`, and `greeting_snake_case("\N{CJK UNIFIED IDEOGRAPH-674E}")` equals `"hello"`;
  - for each of these five names, assert the result equals `greeting_slug(name).replace("-", "_")`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_snake_case` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_snake_case("Ada Lovelace"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "hello_ada_lovelace\n", "")`;
  - `"greeting_snake_case" in nmg_sdlc_smoke.__all__`, and every name in the `PRIOR_EXPORTS` and `NEW_EXPORTS` tuples copied from `test_greeting_without_whitespace_steps.py`, plus `greeting_without_whitespace`, remains in `__all__`;
  - the exact `greeting_snake_case` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_snake_case_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #435 | 2026-12-03 | Initial feature tasks |
