# Tasks: Add greeting_cobol_case library helper

**Issue**: #456
**Date**: 2026-12-08
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_cobol_case

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_cobol_case(name: str) -> str` exactly as in design.md, immediately after `greeting_path_case` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_cobol_case as greeting_cobol_case` between the `greeting_char_frequency` and `greeting_codepoints` imports;
  - add the `__all__` entry `"greeting_cobol_case"` between `"greeting_char_frequency"` and `"greeting_codepoints"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_cobol_case,` after `greeting_path_case,` in the import list;
  - add `greeting_cobol_case("Ada Lovelace")  # "HELLO-ADA-LOVELACE"` after the `greeting_path_case("Ada Lovelace")` example;
  - add the exact `greeting_cobol_case` prose line from design.md immediately after the `greeting_path_case` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_cobol_case_library_helper.feature`, `tests/features/steps/test_greeting_cobol_case_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_cobol_case_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_path_case_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_cobol_case("Ada")` is a `str` equal to `"HELLO-ADA"`, `greeting_cobol_case("Ada Lovelace")` equals `"HELLO-ADA-LOVELACE"`, and `greeting_cobol_case(" Ada ")` equals `"HELLO-ADA"`.
- `@SCN002` (AC2):
  - assert `greeting_cobol_case("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` equals `"HELLO-ZOE"`, `greeting_cobol_case("O'Brien")` equals `"HELLO-O-BRIEN"`, and `greeting_cobol_case("R2-D2")` equals `"HELLO-R2-D2"`;
  - assert `greeting_cobol_case("2pac")` equals `"HELLO-2PAC"`, `greeting_cobol_case("a\tb")` equals `"HELLO-A-B"`, `greeting_cobol_case("a/b")` equals `"HELLO-A-B"`, and `greeting_cobol_case("\N{CJK UNIFIED IDEOGRAPH-674E}")` equals `"HELLO"`;
  - for each of these seven names, assert the result does not start or end with `-`, does not contain `--`, `result.lower() == greeting_slug(name)`, and `result.replace("-", "_") == greeting_constant_case(name)`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_cobol_case` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_cobol_case("Ada Lovelace"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "HELLO-ADA-LOVELACE\n", "")`;
  - `"greeting_cobol_case" in nmg_sdlc_smoke.__all__`;
  - every name in the export sets checked by `test_greeting_path_case_steps.py` (copied into the new file), plus `"greeting_path_case"`, remains in `__all__`;
  - the exact `greeting_cobol_case` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_cobol_case_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #456 | 2026-12-08 | Initial feature tasks |
