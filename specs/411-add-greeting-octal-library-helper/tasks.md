# Tasks: Add greeting_octal library helper

**Issue**: #411
**Date**: 2026-12-02
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_octal

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_octal(name: str) -> str` exactly as in design.md, immediately after `greeting_binary` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_octal as greeting_octal` immediately after the `greeting_non_ascii_count` import;
  - add the `__all__` entry `"greeting_octal"` immediately after `"greeting_non_ascii_count"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_octal,` after `greeting_non_ascii_count,` in the import list;
  - add `greeting_octal("Hi")  # "110 145 154 154 157 054 040 110 151"` after the `greeting_binary("Hi")` example;
  - add the exact `greeting_octal` prose line from design.md immediately after the `greeting_binary` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_octal_library_helper.feature`, `tests/features/steps/test_greeting_octal_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_octal_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_binary_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert that `greeting_octal("Ada")` is a `str` equal to `110 145 154 154 157 054 040 101 144 141`.
- `@SCN002` (AC2):
  - `greeting_octal("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` ends with `132 157 303 253` and splits into 11 tokens;
  - `greeting_octal("\N{CJK UNIFIED IDEOGRAPH-674E}")` ends with `346 235 216` and splits into 10 tokens;
  - for `Ada`, `Zoë`, `李`, and `O'Brien`, every token matches `[0-7]{3}` and `bytes(int(t, 8) for t in result.split(" ")).decode("utf-8") == greet(name)`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_octal` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_octal("Hi"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "110 145 154 154 157 054 040 110 151\n", "")`;
  - `"greeting_octal" in nmg_sdlc_smoke.__all__`, and every name in the `PRIOR_EXPORTS` tuple copied from `test_greeting_binary_steps.py`, plus `greeting_unicode_names`, `greeting_shell_quoted`, `greeting_punycode`, and `greeting_binary`, remains in `__all__`;
  - the exact `greeting_octal` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_octal_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #411 | 2026-12-02 | Initial feature tasks |
