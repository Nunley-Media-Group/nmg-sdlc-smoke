# Tasks: Add greeting_pascal_case library helper

**Issue**: #441
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_pascal_case

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_pascal_case(name: str) -> str` exactly as in design.md, immediately after `greeting_camel_case` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_pascal_case as greeting_pascal_case` in alphabetical position after the `greeting_octal` import;
  - add the `__all__` entry `"greeting_pascal_case"` after `"greeting_octal"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_pascal_case,` after `greeting_camel_case,` in the import list;
  - add `greeting_pascal_case("Ada Lovelace")  # "HelloAdaLovelace"` after the `greeting_camel_case("Ada Lovelace")` example;
  - add the exact `greeting_pascal_case` prose line from design.md immediately after the `greeting_camel_case` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_pascal_case_library_helper.feature`, `tests/features/steps/test_greeting_pascal_case_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_pascal_case_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_camel_case_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_pascal_case("Ada")` is a `str` equal to `"HelloAda"`, `greeting_pascal_case("Ada Lovelace")` equals `"HelloAdaLovelace"`, and `greeting_pascal_case(" Ada ")` equals `"HelloAda"`.
- `@SCN002` (AC2):
  - assert `greeting_pascal_case("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` equals `"HelloZoe"`, `greeting_pascal_case("O'Brien")` equals `"HelloOBrien"`, and `greeting_pascal_case("R2-D2")` equals `"HelloR2D2"`;
  - assert `greeting_pascal_case("2pac")` equals `"Hello2pac"`, `greeting_pascal_case("a\tb")` equals `"HelloAB"`, and `greeting_pascal_case("\N{CJK UNIFIED IDEOGRAPH-674E}")` equals `"Hello"`;
  - for each of these six names, take `parts = greeting_snake_case(name).split("_")` and assert the result equals `"".join(p[0].upper() + p[1:] for p in parts)`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_pascal_case` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_pascal_case("Ada Lovelace"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "HelloAdaLovelace\n", "")`;
  - `"greeting_pascal_case" in nmg_sdlc_smoke.__all__`;
  - every name in the export set checked by `test_greeting_camel_case_steps.py` (copied into the new file), plus `"greeting_camel_case"`, remains in `__all__`;
  - the exact `greeting_pascal_case` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_pascal_case_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #441 | 2026-12-03 | Initial feature tasks |
