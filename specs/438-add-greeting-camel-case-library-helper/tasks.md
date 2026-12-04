# Tasks: Add greeting_camel_case library helper

**Issue**: #438
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_camel_case

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_camel_case(name: str) -> str` exactly as in design.md, immediately after `greeting_snake_case` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_camel_case as greeting_camel_case` immediately after the `greeting_snake_case` import;
  - add the `__all__` entry `"greeting_camel_case"` immediately after `"greeting_snake_case"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_camel_case,` after `greeting_snake_case,` in the import list;
  - add `greeting_camel_case("Ada Lovelace")  # "helloAdaLovelace"` after the `greeting_snake_case("Ada Lovelace")` example;
  - add the exact `greeting_camel_case` prose line from design.md immediately after the `greeting_snake_case` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_camel_case_library_helper.feature`, `tests/features/steps/test_greeting_camel_case_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_camel_case_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_snake_case_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_camel_case("Ada")` is a `str` equal to `"helloAda"`, `greeting_camel_case("Ada Lovelace")` equals `"helloAdaLovelace"`, and `greeting_camel_case(" Ada ")` equals `"helloAda"`.
- `@SCN002` (AC2):
  - assert `greeting_camel_case("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` equals `"helloZoe"`, `greeting_camel_case("O'Brien")` equals `"helloOBrien"`, and `greeting_camel_case("R2-D2")` equals `"helloR2D2"`;
  - assert `greeting_camel_case("2pac")` equals `"hello2pac"`, `greeting_camel_case("a\tb")` equals `"helloAB"`, and `greeting_camel_case("\N{CJK UNIFIED IDEOGRAPH-674E}")` equals `"hello"`;
  - for each of these six names, take `parts = greeting_snake_case(name).split("_")` and assert the result equals `parts[0] + "".join(p[0].upper() + p[1:] for p in parts[1:])`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_camel_case` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_camel_case("Ada Lovelace"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "helloAdaLovelace\n", "")`;
  - `"greeting_camel_case" in nmg_sdlc_smoke.__all__`;
  - every name in the `expected` export set built in `test_greeting_snake_case_steps.py` (`PRIOR_EXPORTS`, `NEW_EXPORTS` and its extra names, copied into the new file), plus `"greeting_snake_case"`, remains in `__all__`;
  - the exact `greeting_camel_case` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_camel_case_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #438 | 2026-12-03 | Initial feature tasks |
