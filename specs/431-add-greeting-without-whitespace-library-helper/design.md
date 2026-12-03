# Design: Add greeting_without_whitespace library helper

**Issue**: #431
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Overview

The new helper sits next to `greeting_without_punctuation`, the most recent character-removal helper. It calls `greet(name)`, which validates the name, then keeps only the characters of the completed greeting for which `str.isspace()` is `False`. It is exported from the package root and documented in the README Library section. It adds no new module, import, or runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_without_punctuation` and before `greeting_unique_char_count`, using the same two-blank-line spacing as the neighbouring helpers:

```python
def greeting_without_whitespace(name: str) -> str:
    return "".join(
        character for character in greet(name) if not character.isspace()
    )
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Filtering.** Each code point is tested with `str.isspace()`, so ASCII whitespace and Unicode whitespace such as U+00A0 are removed. Zero-width characters such as U+200B are not whitespace under `str.isspace()` and are kept. Because `greet` rejects blank names, the result always contains `Hello,` plus at least one non-whitespace name character.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_without_whitespace as greeting_without_whitespace` immediately after the `greeting_without_punctuation` import line;
- add `"greeting_without_whitespace"` to `__all__` immediately after `"greeting_without_punctuation"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_without_whitespace,` to the import list immediately after `greeting_without_punctuation,`;
- add the example `greeting_without_whitespace("Ada")  # "Hello,Ada"` immediately after the `greeting_without_punctuation("Ada")  # "Hello Ada"` example line;
- add this exact prose line on the line immediately after the `greeting_without_punctuation` prose line:

```markdown
`greeting_without_whitespace` returns the complete greeting (not the name alone), including the `Hello, ` prefix, as a `str` with every character for which `str.isspace()` is `True` removed and all other characters kept in order (for example `Ada` gives `Hello,Ada`); ASCII and Unicode whitespace such as tabs, newlines, and the non-breaking space U+00A0 are removed, punctuation and non-ASCII letters are kept, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_without_whitespace_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_without_whitespace_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_without_whitespace(name: str) -> str` | Valid nonblank string name | Whitespace-free greeting `str`. Invalid input raises `ValueError("name must not be blank")` | `greet(name)` with every `str.isspace()` character removed |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Generator filter with `str.isspace()` | Selected | Mirrors `greeting_without_punctuation`, standard library, preserves order, covers Unicode whitespace |
| `"".join(greet(name).split())` | Rejected | Same result but less explicit about the per-character contract |
| Filter against `string.whitespace` (ASCII only) | Rejected | The issue requires removing Unicode whitespace such as U+00A0 |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #431 | 2026-12-03 | Initial feature design |
