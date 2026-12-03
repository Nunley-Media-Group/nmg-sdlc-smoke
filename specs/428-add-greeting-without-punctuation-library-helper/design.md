# Design: Add greeting_without_punctuation library helper

**Issue**: #428
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Overview

The new helper sits next to `greeting_punctuation_count`, which counts the same punctuation set. It calls `greet(name)`, which validates the name, then filters the characters of `string.punctuation` out of the completed greeting. It is exported from the package root and documented in the README Library section. It adds no new module or runtime dependency; `string` is already imported in `greet.py`.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_punctuation_count` and before `greeting_unique_char_count`, using the same two-blank-line spacing as the neighbouring helpers:

```python
def greeting_without_punctuation(name: str) -> str:
    return "".join(
        character for character in greet(name) if character not in string.punctuation
    )
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Filtering.** Membership is tested per code point against `string.punctuation`. No Unicode category check or normalization is applied, so whitespace, `¡`, `—`, `ë`, and other non-ASCII characters are kept. Whitespace is not collapsed or trimmed, so the space after the removed comma always remains and the result is never empty.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_without_punctuation as greeting_without_punctuation` immediately after the `greeting_punctuation_count` import line;
- add `"greeting_without_punctuation"` to `__all__` immediately after `"greeting_punctuation_count"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_without_punctuation,` to the import list immediately after `greeting_punctuation_count,`;
- add the example `greeting_without_punctuation("Ada")  # "Hello Ada"` immediately after the `greeting_punctuation_count("O'Brien")  # 2` example line;
- add this exact prose line on the line immediately after the `greeting_punctuation_count` prose line:

```markdown
`greeting_without_punctuation` returns the complete greeting (not the name alone), including the `Hello, ` prefix, as a `str` with every one of the 32 ASCII punctuation characters in Python's `string.punctuation` removed and all other characters kept in order (for example `Ada` gives `Hello Ada`); whitespace is kept without collapsing, non-ASCII characters such as `¡`, `—`, and accented letters are kept, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_without_punctuation_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_without_punctuation_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_without_punctuation(name: str) -> str` | Valid nonblank string name | Punctuation-free greeting `str`. Invalid input raises `ValueError("name must not be blank")` | `greet(name)` with every character in `string.punctuation` removed |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Generator filter against `string.punctuation` | Selected | Mirrors `greeting_punctuation_count` and `greeting_without_vowels`, standard library, preserves order |
| `str.translate` with a deletion table | Rejected | Same result with an extra module-level table; less consistent with neighbouring helpers |
| Remove Unicode punctuation (category `P*`) too | Rejected | The issue fixes the ASCII `string.punctuation` set and keeps non-ASCII characters |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #428 | 2026-12-03 | Initial feature design |
