# Tasks: Add greeting_trigrams library helper

**Issue**: #462
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## Implementation Tasks

### T001: Implement, export, and document greeting_trigrams

**File(s)**: `src/nmg_sdlc_smoke/greet.py`, `src/nmg_sdlc_smoke/__init__.py`, `README.md`
**Type**: Modify
**Depends**: none
**Acceptance**:
- In `greet.py`, add `greeting_trigrams(name: str) -> list[str]` exactly as in design.md, immediately after `greeting_bigrams` (AC1, AC2, AC3, FR1, FR2, FR3).
- In `__init__.py`:
  - add `from .greet import greeting_trigrams as greeting_trigrams` between the `greeting_train_case` and `greeting_unicode_names` imports;
  - add the `__all__` entry `"greeting_trigrams"` between `"greeting_train_case"` and `"greeting_unicode_names"`;
  - remove no existing export (AC4, FR4).
- In README `## Library`:
  - add `greeting_trigrams,` after `greeting_bigrams,` in the import list;
  - add `greeting_trigrams("Ada")  # ["Hel", "ell", "llo", "lo,", "o, ", ", A", " Ad", "Ada"]` after the `greeting_bigrams("Ada")` example line;
  - add the exact `greeting_trigrams` prose line from design.md immediately after the `greeting_bigrams` prose line (AC4, FR5).
- `python -m ruff check .` passes.

### T002: Implement the `feature.gherkin` scenarios

**File(s)**: `tests/features/add_greeting_trigrams_library_helper.feature`, `tests/features/steps/test_greeting_trigrams_steps.py`
**Type**: Create
**Depends**: T001
**Acceptance**:
- Copy the four tagged scenarios from this spec's `feature.gherkin` into the executable `.feature`, without frontmatter or source comments.
- Implement deterministic steps with `scenarios("../add_greeting_trigrams_library_helper.feature")` and public `nmg_sdlc_smoke` imports, following `tests/features/steps/test_greeting_bigrams_steps.py`. Write non-ASCII inputs as Python `\N{...}` escapes.
- `@SCN001` (AC1): assert `greeting_trigrams("Ada")` has `type(...) is list` and equals `["Hel", "ell", "llo", "lo,", "o, ", ", A", " Ad", "Ada"]`.
- `@SCN002` (AC2): for each of `"Ada Lovelace"`, `"Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"`, and `"  Ada"`, with `g = greet(name)`:
  - assert the result is a `list` whose items are all `str` with length 3;
  - assert its length is `len(g) - 2`;
  - assert `result[i] == g[i:i + 3]` for every index;
  - assert the Zoë result's last item is `"Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"`.
- `@SCN003` (AC3): assert `ValueError` with the exact message `name must not be blank` for `""`, `" \t"`, `None`, and `42`.
- `@SCN004` (AC4):
  - `from nmg_sdlc_smoke import greeting_trigrams` succeeds;
  - read the first fenced `python` block of `README.md`, resolved from `Path(__file__).resolve().parents[3]`;
  - append `print(greeting_trigrams("Ada"))` and run the result with `sys.executable -c` and `encoding="utf-8"`, with `PYTHONIOENCODING=utf-8` in the child environment;
  - the run gives `(returncode, stdout, stderr) == (0, "['Hel', 'ell', 'llo', 'lo,', 'o, ', ', A', ' Ad', 'Ada']\n", "")`;
  - `"greeting_trigrams" in nmg_sdlc_smoke.__all__`;
  - every name in a `PRIOR_EXPORTS` tuple remains in `__all__`. The tuple is a literal copy of `nmg_sdlc_smoke.__all__` as it was before this issue;
  - the exact `greeting_trigrams` prose line from design.md is one of the lines of `README.md`.
- Run `python -m pytest tests/features/steps/test_greeting_trigrams_steps.py`.

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #462 | 2026-12-09 | Initial feature tasks |
