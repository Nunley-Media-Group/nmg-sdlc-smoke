# Tasks: Add greeting_crc_hqx library helper

**Issue**: #390
**Date**: 2026-11-28
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_crc_hqx

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`:
  - add `import binascii` after `import base64`;
  - add `greeting_crc_hqx(name: str) -> int` exactly as in design.md, immediately after `greeting_adler32` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_crc_hqx as greeting_crc_hqx` immediately after the `greeting_crc32` import;
  - add the `__all__` entry `"greeting_crc_hqx"` immediately after `"greeting_crc32"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_crc_hqx,` after `greeting_crc32,` in the import list;
  - add `greeting_crc_hqx("Ada")  # 30200` after the `greeting_adler32("Ada")  # 312279879` example;
  - add the exact `greeting_crc_hqx` prose line from design.md after the `greeting_adler32` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_crc_hqx_library_helper.feature`, `tests/features/steps/test_greeting_crc_hqx_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_crc_hqx_library_helper.feature")` and public `nmg_sdlc_smoke` imports. Follow `tests/features/steps/test_greeting_adler32_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1):
  - assert `30200` for `"Ada"`, `23782` for `"Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"`, `27226` for `"\N{CJK UNIFIED IDEOGRAPH-674E}\N{CJK UNIFIED IDEOGRAPH-96F7}"`, and `59236` for `"Ada \N{GRINNING FACE}"`;
  - assert `type(result) is int` and `0 <= result <= 65535` for each;
  - assert each result equals `binascii.crc_hqx(greet(name).encode("utf-8"), 0)`.
- `@SCN002` (AC2): assert `61560` for `"Zoe\N{COMBINING DIAERESIS}"` and that it differs from the precomposed result `23782`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_crc_hqx` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_crc_hqx("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "30200\n", "")`;
  - `"greeting_crc_hqx" in nmg_sdlc_smoke.__all__`, and every name previously in `__all__` remains, including `greeting_crc32`, `greeting_adler32`, and `greeting_alnum_count`;
  - the exact `greeting_crc_hqx` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_crc_hqx_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #390 | 2026-11-28 | Initial feature tasks |
