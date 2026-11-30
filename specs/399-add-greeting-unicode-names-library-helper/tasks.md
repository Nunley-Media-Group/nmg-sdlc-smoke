# Tasks: Add greeting_unicode_names library helper

**Issue**: #399
**Date**: 2026-11-30
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_unicode_names

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_unicode_names(name: str) -> list[str]` exactly as in design.md, immediately after `greeting_codepoints` (AC1, AC2, AC3, AC4, FR1, FR2, FR3).
- In `__init__.py`:
  - add `from .greet import greeting_unicode_names as greeting_unicode_names` immediately after the `greeting_codepoints` import;
  - add the `__all__` entry `"greeting_unicode_names"` immediately after `"greeting_codepoints"`;
  - remove no existing export (AC5, FR4).
- In README `## Library`:
  - add `greeting_unicode_names,` after `greeting_codepoints,` in the import list;
  - add `greeting_unicode_names("Ada")[-1]  # 'LATIN SMALL LETTER A'` after the `greeting_codepoints("Ada")` example;
  - add the exact `greeting_unicode_names` prose line from design.md after the `greeting_codepoints` prose line (AC5, FR5).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_unicode_names_library_helper.feature`, `tests/features/steps/test_greeting_unicode_names_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the five tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_unicode_names_library_helper.feature")` and public `nmg_sdlc_smoke` imports. Follow `tests/features/steps/test_greeting_utf32_length_steps.py`. Write non-ASCII inputs as Python `\N{...}` or `\u`/`\x` escapes.
- `@SCN001` (AC1):
  - for `"Ada"`, `"Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"`, `"\N{CJK UNIFIED IDEOGRAPH-674E}\N{CJK UNIFIED IDEOGRAPH-96F7}"`, and `"\N{GRINNING FACE}"`, assert the result is a `list` whose items are all `str`;
  - assert the first seven entries are `LATIN CAPITAL LETTER H`, `LATIN SMALL LETTER E`, `LATIN SMALL LETTER L`, `LATIN SMALL LETTER L`, `LATIN SMALL LETTER O`, `COMMA`, `SPACE`;
  - assert the remaining entries exactly as listed in AC1 for each name;
  - assert `len(result) == len(greet(name))` for each name.
- `@SCN002` (AC2): for `"Zoe\N{COMBINING DIAERESIS}"`, assert the last two entries are `LATIN SMALL LETTER E` and `COMBINING DIAERESIS` and the length is `11`, and that the precomposed spelling gives length `10`.
- `@SCN003` (AC3):
  - `"A\x01B"` does not raise, and its entries at indexes 7, 8, and 9 are `LATIN CAPITAL LETTER A`, `U+0001`, and `LATIN CAPITAL LETTER B`;
  - `"A\u0378"` does not raise, and its last entry is `U+0378`.
- `@SCN004` (AC4): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN005` (AC5):
  - `from nmg_sdlc_smoke import greeting_unicode_names` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_unicode_names("Ada")[-1])` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "LATIN SMALL LETTER A\n", "")`;
  - `"greeting_unicode_names" in nmg_sdlc_smoke.__all__`, and every name previously in `__all__` remains, including `greeting_codepoints`, `greeting_utf32_length`, `greeting_length`, and `greeting_crc_hqx`;
  - the exact `greeting_unicode_names` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_unicode_names_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #399 | 2026-11-30 | Initial feature tasks |
