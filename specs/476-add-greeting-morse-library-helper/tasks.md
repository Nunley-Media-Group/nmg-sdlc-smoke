# Tasks: Add greeting_morse library helper

**Issue**: #476
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_morse

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `_MORSE_CODES` and `greeting_morse(name: str) -> str` exactly as in design.md, immediately after `greeting_rot47` (AC1, AC2, AC3, AC4, FR1, FR2, FR3, FR4, FR5).
- In `__init__.py`:
  - add `from .greet import greeting_morse as greeting_morse` between the `greeting_md5` and `greeting_nfc` imports;
  - add the `__all__` entry `"greeting_morse"` between `"greeting_md5"` and `"greeting_nfc"`;
  - remove no existing export (AC5, FR6).
- In README `## Library`:
  - add `greeting_morse,` immediately after `greeting_md5,` in the import list;
  - add `greeting_morse("Ada")  # ".... . .-.. .-.. --- --..-- / .- -.. .-"` after the `greeting_rot47("Ada")  # "w6==@[ p52"` example line;
  - add the exact `greeting_morse` prose line from design.md immediately after the `greeting_rot47` prose line (AC5, FR7).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_morse_library_helper.feature`, `tests/features/steps/test_greeting_morse_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the five tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_morse_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_rot47_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_morse("Ada")` has `type(...) is str` and equals `".... . .-.. .-.. --- --..-- / .- -.. .-"`.
- `@SCN002` (AC2): assert `"Ada Lovelace"`, `"x2y"`, `"O'Neil"`, and `"Ada \t Lovelace"` give the four exact strings in requirements.md AC2, respectively.
- `@SCN003` (AC3): assert `ValueError` with the exact message `greeting contains characters without Morse code` for `"Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"`, `"Ada\N{SLIGHTLY SMILING FACE}"`, `"\N{LATIN SMALL LETTER DOTLESS I}"`, and `"\N{LATIN SMALL LETTER LONG S}"`.
- `@SCN004` (AC4): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN005` (AC5):
  - `from nmg_sdlc_smoke import greeting_morse` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_morse("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, ".... . .-.. .-.. --- --..-- / .- -.. .-\n", "")`;
  - `"greeting_morse" in nmg_sdlc_smoke.__all__`;
  - every name in a `PRIOR_EXPORTS` tuple remains in `__all__`. The tuple is a literal copy of `nmg_sdlc_smoke.__all__` as it was before this issue;
  - the exact `greeting_morse` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_morse_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #476 | 2026-12-09 | Initial feature tasks |
