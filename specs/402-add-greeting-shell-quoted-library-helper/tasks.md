# Tasks: Add greeting_shell_quoted library helper

**Issue**: #402
**Date**: 2026-11-30
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_shell_quoted

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`:
  - add `import shlex` between `import re` and `import string`;
  - add `greeting_shell_quoted(name: str) -> str` exactly as in design.md, immediately after `greeting_json` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_shell_quoted as greeting_shell_quoted` immediately after the `greeting_shake_256` import;
  - add the `__all__` entry `"greeting_shell_quoted"` immediately after `"greeting_shake_256"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_shell_quoted,` after `greeting_shake_256,` in the import list;
  - add `greeting_shell_quoted("Ada")  # "'Hello, Ada'"` after the `greeting_json("Ada")` example;
  - add the exact `greeting_shell_quoted` prose line from design.md immediately after the `greeting_json` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_shell_quoted_library_helper.feature`, `tests/features/steps/test_greeting_shell_quoted_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_shell_quoted_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_unicode_names_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_shell_quoted("Ada") == "'Hello, Ada'"` and `greeting_shell_quoted("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}") == "'Hello, Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}'"`, and that both results are `str`.
- `@SCN002` (AC2):
  - assert `greeting_shell_quoted("O'Brien") == "'Hello, O'\"'\"'Brien'"`, `greeting_shell_quoted("$HOME") == "'Hello, $HOME'"`, and `greeting_shell_quoted("a;b") == "'Hello, a;b'"`;
  - for each of the three names, assert `shlex.split(result) == [greet(name)]`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_shell_quoted` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_shell_quoted("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "'Hello, Ada'\n", "")`;
  - `"greeting_shell_quoted" in nmg_sdlc_smoke.__all__`, and every name in the `PRIOR_EXPORTS` tuple copied from `test_greeting_unicode_names_steps.py`, plus `greeting_unicode_names`, remains in `__all__`;
  - the exact `greeting_shell_quoted` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_shell_quoted_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #402 | 2026-11-30 | Initial feature tasks |
