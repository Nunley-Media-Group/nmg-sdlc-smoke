# Tasks: Add greeting_bigrams library helper

**Issue**: #459
**Date**: 2026-12-08
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_bigrams

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_bigrams(name: str) -> list[str]` exactly as in design.md, immediately after `greeting_codepoints` (AC1, AC2, AC3, FR1, FR2).
- In `__init__.py`:
  - add `from .greet import greeting_bigrams as greeting_bigrams` between the `greeting_base85` and `greeting_binary` imports;
  - add the `__all__` entry `"greeting_bigrams"` between `"greeting_base85"` and `"greeting_binary"`;
  - remove no existing export (AC4, FR3).
- In README `## Library`:
  - add `greeting_bigrams,` after `greeting_base85,` in the import list;
  - add `greeting_bigrams("Ada")  # ["He", "el", "ll", "lo", "o,", ", ", " A", "Ad", "da"]` after the `greeting_codepoints("Ada")` example line;
  - add the exact `greeting_bigrams` prose line from design.md immediately after the `greeting_codepoints` prose line (AC4, FR4).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_bigrams_library_helper.feature`, `tests/features/steps/test_greeting_bigrams_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_bigrams_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_cobol_case_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_bigrams("Ada")` has `type(...) is list` and equals `["He", "el", "ll", "lo", "o,", ", ", " A", "Ad", "da"]`.
- `@SCN002` (AC2): for each of `"Ada Lovelace"`, `"Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"`, and `"  Ada  "`, with `g = greet(name)`:
  - assert the result is a `list` whose items are all `str` with length 2;
  - assert its length is `len(g) - 1`;
  - assert `result[i] == g[i:i + 2]` for every index;
  - assert the Zoë result's last item is `"o\N{LATIN SMALL LETTER E WITH DIAERESIS}"`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_bigrams` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_bigrams("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "['He', 'el', 'll', 'lo', 'o,', ', ', ' A', 'Ad', 'da']\n", "")`;
  - `"greeting_bigrams" in nmg_sdlc_smoke.__all__`;
  - every name in a `PRIOR_EXPORTS` tuple remains in `__all__`. The tuple is a literal copy of `nmg_sdlc_smoke.__all__` as it was before this issue;
  - the exact `greeting_bigrams` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_bigrams_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #459 | 2026-12-08 | Initial feature tasks |
