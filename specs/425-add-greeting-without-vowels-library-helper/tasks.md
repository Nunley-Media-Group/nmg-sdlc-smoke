# Tasks: Add greeting_without_vowels library helper

**Issue**: #425
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_without_vowels

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_without_vowels(name: str) -> str` exactly as in design.md, immediately after `greeting_vowel_count` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_without_vowels as greeting_without_vowels` immediately after the `greeting_vowel_count` import;
  - add the `__all__` entry `"greeting_without_vowels"` immediately after `"greeting_vowel_count"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_without_vowels,` after `greeting_vowel_count,` in the import list;
  - add `greeting_without_vowels("Ada")  # "Hll, d"` after the `greeting_vowel_count("Ada")` example;
  - add the exact `greeting_without_vowels` prose line from design.md immediately after the `greeting_vowel_count` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_without_vowels_library_helper.feature`, `tests/features/steps/test_greeting_without_vowels_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_without_vowels_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_uuid5_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_without_vowels("Ada")` is a `str` equal to `"Hll, d"`, `greeting_without_vowels("Mary Ann")` equals `"Hll, Mry nn"`, and `greeting_without_vowels("R2-D2")` equals `"Hll, R2-D2"`.
- `@SCN002` (AC2):
  - assert `greeting_without_vowels("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` equals `"Hll, Z\N{LATIN SMALL LETTER E WITH DIAERESIS}"`;
  - assert `greeting_without_vowels("Yuri")` equals `"Hll, Yr"` and `greeting_without_vowels("Aeiou")` equals `"Hll, "`;
  - for each of these three names, assert the result equals `"".join(c for c in greet(name) if c not in "aeiouAEIOU")`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_without_vowels` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_without_vowels("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "Hll, d\n", "")`;
  - `"greeting_without_vowels" in nmg_sdlc_smoke.__all__`, and every name in the `PRIOR_EXPORTS` and `NEW_EXPORTS` tuples copied from `test_greeting_uuid5_steps.py`, plus `greeting_rot47` and `greeting_uuid5`, remains in `__all__`;
  - the exact `greeting_without_vowels` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_without_vowels_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #425 | 2026-12-03 | Initial feature tasks |
