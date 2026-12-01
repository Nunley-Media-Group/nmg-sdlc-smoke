# Tasks: Add greeting_punycode library helper

**Issue**: #405
**Date**: 2026-12-01
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_punycode

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_punycode(name: str) -> str` exactly as in design.md, immediately after `greeting_shell_quoted` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_punycode as greeting_punycode` immediately after the `greeting_punctuation_count` import;
  - add the `__all__` entry `"greeting_punycode"` immediately after `"greeting_punctuation_count"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_punycode,` after `greeting_punctuation_count,` in the import list;
  - add `greeting_punycode("Zoë")  # "Hello, Zo-34a"` after the `greeting_shell_quoted("Ada")` example;
  - add the exact `greeting_punycode` prose line from design.md immediately after the `greeting_shell_quoted` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_punycode_library_helper.feature`, `tests/features/steps/test_greeting_punycode_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_punycode_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_shell_quoted_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_punycode("Ada") == "Hello, Ada-"`, `greeting_punycode("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}") == "Hello, Zo-34a"`, and `greeting_punycode("\N{CJK UNIFIED IDEOGRAPH-674E}") == "Hello, -045o"`, and that each result is a `str` with `isascii()` true.
- `@SCN002` (AC2): for `Ada`, `Zoë`, `李`, and `O'Brien`, assert `greeting_punycode(name).encode("ascii").decode("punycode") == greet(name)`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_punycode` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_punycode("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "Hello, Zo-34a\n", "")`;
  - `"greeting_punycode" in nmg_sdlc_smoke.__all__`, and every name in the `PRIOR_EXPORTS` tuple copied from `test_greeting_shell_quoted_steps.py`, plus `greeting_unicode_names` and `greeting_shell_quoted`, remains in `__all__`;
  - the exact `greeting_punycode` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_punycode_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #405 | 2026-12-01 | Initial feature tasks |
