# Tasks: Add greeting_utf32_length library helper

**Issue**: #396
**Date**: 2026-11-30
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_utf32_length

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_utf32_length(name: str) -> int` exactly as in design.md, immediately after `greeting_utf8_length` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_utf32_length as greeting_utf32_length` immediately after the `greeting_utf16_length` import;
  - add the `__all__` entry `"greeting_utf32_length"` immediately after `"greeting_utf16_length"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_utf32_length,` after `greeting_utf8_length,` in the import list;
  - add `greeting_utf32_length("Ada")  # 10` after the `greeting_utf8_length("Ada")  # 10` example;
  - add the exact `greeting_utf32_length` prose line from design.md after the `greeting_utf8_length` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_utf32_length_library_helper.feature`, `tests/features/steps/test_greeting_utf32_length_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_utf32_length_library_helper.feature")` and public `nmg_sdlc_smoke` imports. Follow `tests/features/steps/test_greeting_utf8_length_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1):
  - assert `10` for `"Ada"`, `10` for `"Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"`, `9` for `"\N{CJK UNIFIED IDEOGRAPH-674E}\N{CJK UNIFIED IDEOGRAPH-96F7}"`, `12` for `"Ada \N{GRINNING FACE}"`, and `8` for `"\N{GRINNING FACE}"`;
  - assert `type(result) is int` for each;
  - assert each result equals `len(greet(name).encode("utf-32-le")) // 4`.
- `@SCN002` (AC2):
  - assert `8` for `"\N{GRINNING FACE}"` and that it differs from `greeting_utf16_length("\N{GRINNING FACE}")`, which is `9`;
  - assert `11` for `"Zoe\N{COMBINING DIAERESIS}"` and that it differs from the precomposed result `10`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_utf32_length` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_utf32_length("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "10\n", "")`;
  - `"greeting_utf32_length" in nmg_sdlc_smoke.__all__`, and every name previously in `__all__` remains, including `greeting_utf8_length`, `greeting_utf16_length`, `greeting_length`, and `greeting_crc_hqx`;
  - the exact `greeting_utf32_length` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_utf32_length_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #396 | 2026-11-30 | Initial feature tasks |
