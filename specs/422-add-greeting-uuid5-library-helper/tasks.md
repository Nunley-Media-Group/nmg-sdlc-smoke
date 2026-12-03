# Tasks: Add greeting_uuid5 library helper

**Issue**: #422
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_uuid5

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `import uuid` between `import unicodedata` and `import zlib`, and add `greeting_uuid5(name: str) -> str` exactly as in design.md, immediately after `greeting_crc_hqx` (AC1, AC2, AC3, AC4, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_uuid5 as greeting_uuid5` immediately after the `greeting_utf32_length` import;
  - add the `__all__` entry `"greeting_uuid5"` immediately after `"greeting_utf32_length"`;
  - remove no existing export (AC5, FR3).
- In README `## Library`:
  - add `greeting_uuid5,` after `greeting_utf32_length,` in the import list;
  - add `greeting_uuid5("Ada")  # "088ae7fb-68a3-5967-9be2-ac26c7c30231"` after the `greeting_crc_hqx("Ada")` example;
  - add the exact `greeting_uuid5` prose line from design.md immediately after the `greeting_crc_hqx` prose line (AC5, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_uuid5_library_helper.feature`, `tests/features/steps/test_greeting_uuid5_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the five tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_uuid5_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_rot47_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_uuid5("Ada")` is a `str` equal to `"088ae7fb-68a3-5967-9be2-ac26c7c30231"` and `greeting_uuid5("R2-D2")` equals `"b7c2ecf6-7a8f-5295-b181-765fc378f457"`.
- `@SCN002` (AC2): assert `greeting_uuid5("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")` equals `"b51e61ea-a172-5ac8-8146-327774e2705d"`; for each of `Ada`, `R2-D2`, `Zoë`, and `Mary Ann`, assert the result has length 36, equals its own `.lower()`, has `uuid.UUID(result).version == 5`, and equals `str(uuid.uuid5(uuid.NAMESPACE_URL, greet(name)))`.
- `@SCN003` (AC3): assert two `greeting_uuid5("Ada")` calls are equal and `greeting_uuid5("Ada ")` differs from them.
- `@SCN004` (AC4): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN005` (AC5):
  - `from nmg_sdlc_smoke import greeting_uuid5` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_uuid5("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "088ae7fb-68a3-5967-9be2-ac26c7c30231\n", "")`;
  - `"greeting_uuid5" in nmg_sdlc_smoke.__all__`, and every name in the `PRIOR_EXPORTS` and `NEW_EXPORTS` tuples copied from `test_greeting_rot47_steps.py`, plus `greeting_rot47`, remains in `__all__`;
  - the exact `greeting_uuid5` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_uuid5_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #422 | 2026-12-03 | Initial feature tasks |
