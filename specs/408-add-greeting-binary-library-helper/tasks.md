# Tasks: Add greeting_binary library helper

**Issue**: #408
**Date**: 2026-12-01
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_binary

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_binary(name: str) -> str` exactly as in design.md, immediately after `greeting_punycode` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_binary as greeting_binary` immediately after the `greeting_base85` import;
  - add the `__all__` entry `"greeting_binary"` immediately after `"greeting_base85"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_binary,` after `greeting_base85,` in the import list;
  - add `greeting_binary("Hi")  # "01001000 01100101 01101100 01101100 01101111 00101100 00100000 01001000 01101001"` after the `greeting_punycode("Zoë")` example;
  - add the exact `greeting_binary` prose line from design.md immediately after the `greeting_punycode` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_binary_library_helper.feature`, `tests/features/steps/test_greeting_binary_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_binary_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_punycode_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert that `greeting_binary("Ada")` is a `str` equal to `01001000 01100101 01101100 01101100 01101111 00101100 00100000 01000001 01100100 01100001`.
- `@SCN002` (AC2):
  - `greeting_binary("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` ends with `01011010 01101111 11000011 10101011` and splits into 11 tokens;
  - `greeting_binary("\N{CJK UNIFIED IDEOGRAPH-674E}")` ends with `11100110 10011101 10001110` and splits into 10 tokens;
  - for `Ada`, `Zoë`, `李`, and `O'Brien`, every token matches `[01]{8}` and `bytes(int(t, 2) for t in result.split(" ")).decode("utf-8") == greet(name)`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_binary` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_binary("Hi"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "01001000 01100101 01101100 01101100 01101111 00101100 00100000 01001000 01101001\n", "")`;
  - `"greeting_binary" in nmg_sdlc_smoke.__all__`, and every name in the `PRIOR_EXPORTS` tuple copied from `test_greeting_punycode_steps.py`, plus `greeting_unicode_names`, `greeting_shell_quoted`, and `greeting_punycode`, remains in `__all__`;
  - the exact `greeting_binary` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_binary_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #408 | 2026-12-01 | Initial feature tasks |
