# Tasks: Add greeting_nato library helper

**Issue**: #479
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_nato

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `_NATO_CODE_WORDS` and `greeting_nato(name: str) -> str` exactly as in design.md, immediately after `greeting_morse` (AC1, AC2, AC3, AC4, FR1, FR2, FR3, FR4).
- In `__init__.py`:
  - add `from .greet import greeting_nato as greeting_nato` between the `greeting_morse` and `greeting_nfc` imports;
  - add the `__all__` entry `"greeting_nato"` between `"greeting_morse"` and `"greeting_nfc"`;
  - remove no existing export (AC5, FR5).
- In README `## Library`:
  - add `greeting_nato,` immediately after `greeting_morse,` in the import list;
  - add `greeting_nato("Ada")  # "Hotel Echo Lima Lima Oscar Alfa Delta Alfa"` after the `greeting_morse("Ada")` example line;
  - add the exact `greeting_nato` prose line from design.md immediately after the `greeting_morse` prose line (AC5, FR6).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_nato_library_helper.feature`, `tests/features/steps/test_greeting_nato_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the five tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_nato_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_morse_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_nato("Ada")` has `type(...) is str` and equals `"Hotel Echo Lima Lima Oscar Alfa Delta Alfa"`.
- `@SCN002` (AC2): assert `"x2y"`, `"O'Neil"`, `"ada LOVELACE"`, and `"Ada\N{SLIGHTLY SMILING FACE}"` give the four exact strings in requirements.md AC2, respectively.
- `@SCN003` (AC3): assert `ValueError` with the exact message `greeting contains letters without NATO code words` for `"Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"`, `"\N{LATIN SMALL LETTER DOTLESS I}"`, and `"\N{LATIN SMALL LETTER LONG S}"`.
- `@SCN004` (AC4): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN005` (AC5):
  - `from nmg_sdlc_smoke import greeting_nato` succeeds;
  - `"greeting_nato" in nmg_sdlc_smoke.__all__`;
  - every name in a `PRIOR_EXPORTS` tuple remains in `__all__`. The tuple is a literal copy of `nmg_sdlc_smoke.__all__` as it was before this issue;
  - the exact `greeting_nato` prose line from design.md is one of the lines of `README.md`, resolved from `Path(__file__).resolve().parents[2]`.
- Run `python -m pytest tests/features/steps/test_greeting_nato_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #479 | 2026-12-09 | Initial feature tasks |
