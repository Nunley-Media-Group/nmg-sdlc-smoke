# Tasks: Add greeting_constant_case library helper

**Issue**: #444
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_constant_case

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_constant_case(name: str) -> str` exactly as in design.md, immediately after `greeting_pascal_case` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_constant_case as greeting_constant_case` between the `greeting_consonant_count` and `greeting_crc32` imports;
  - add the `__all__` entry `"greeting_constant_case"` between `"greeting_consonant_count"` and `"greeting_crc32"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_constant_case,` after `greeting_pascal_case,` in the import list;
  - add `greeting_constant_case("Ada Lovelace")  # "HELLO_ADA_LOVELACE"` after the `greeting_pascal_case("Ada Lovelace")` example;
  - add the exact `greeting_constant_case` prose line from design.md immediately after the `greeting_pascal_case` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_constant_case_library_helper.feature`, `tests/features/steps/test_greeting_constant_case_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_constant_case_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_pascal_case_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_constant_case("Ada")` is a `str` equal to `"HELLO_ADA"`, `greeting_constant_case("Ada Lovelace")` equals `"HELLO_ADA_LOVELACE"`, and `greeting_constant_case(" Ada ")` equals `"HELLO_ADA"`.
- `@SCN002` (AC2):
  - assert `greeting_constant_case("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` equals `"HELLO_ZOE"`, `greeting_constant_case("O'Brien")` equals `"HELLO_O_BRIEN"`, and `greeting_constant_case("R2-D2")` equals `"HELLO_R2_D2"`;
  - assert `greeting_constant_case("2pac")` equals `"HELLO_2PAC"`, `greeting_constant_case("a\tb")` equals `"HELLO_A_B"`, and `greeting_constant_case("\N{CJK UNIFIED IDEOGRAPH-674E}")` equals `"HELLO"`;
  - for each of these six names, assert the result equals `greeting_snake_case(name).upper()`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_constant_case` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_constant_case("Ada Lovelace"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "HELLO_ADA_LOVELACE\n", "")`;
  - `"greeting_constant_case" in nmg_sdlc_smoke.__all__`;
  - every name in the export set checked by `test_greeting_pascal_case_steps.py` (copied into the new file), plus `"greeting_pascal_case"`, remains in `__all__`;
  - the exact `greeting_constant_case` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_constant_case_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #444 | 2026-12-03 | Initial feature tasks |
