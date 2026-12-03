# Design: Add greeting_without_vowels library helper

**Issue**: #425
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Overview

The new helper sits next to `greeting_vowel_count`, which counts the same vowel set. It calls `greet(name)`, which validates the name, then filters the ten ASCII vowels out of the completed greeting. It is exported from the package root and documented in the README Library section. It adds no new module, import, or runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_vowel_count` and before `greeting_consonant_count`, using the same two-blank-line spacing as the neighbouring helpers:

```python
def greeting_without_vowels(name: str) -> str:
    return "".join(character for character in greet(name) if character not in "aeiouAEIOU")
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Filtering.** Membership is tested per code point against the literal `aeiouAEIOU`. No case folding or Unicode normalization is applied, so `y`, `Y`, `ë`, and other non-ASCII letters are kept. The comma and space of the `Hello, ` prefix are always kept, so the result is never empty.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_without_vowels as greeting_without_vowels` immediately after the `greeting_vowel_count` import line;
- add `"greeting_without_vowels"` to `__all__` immediately after `"greeting_vowel_count"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_without_vowels,` to the import list immediately after `greeting_vowel_count,`;
- add the example `greeting_without_vowels("Ada")  # "Hll, d"` immediately after the `greeting_vowel_count("Ada")  # 4` example line;
- add this exact prose line on the line immediately after the `greeting_vowel_count` prose line:

```markdown
`greeting_without_vowels` returns the complete greeting (not the name alone), including the `Hello, ` prefix, as a `str` with every one of the ten ASCII vowels `a e i o u A E I O U` removed and all other characters kept in order (for example `Ada` gives `Hll, d`); `y`, accented, and fullwidth letters are kept, no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_without_vowels_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_without_vowels_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_without_vowels(name: str) -> str` | Valid nonblank string name | Vowel-free greeting `str`. Invalid input raises `ValueError("name must not be blank")` | `greet(name)` with every character in `aeiouAEIOU` removed |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Generator filter against the literal `aeiouAEIOU` | Selected | Mirrors `greeting_vowel_count`, standard library, preserves order |
| `str.translate` with a deletion table | Rejected | Same result with an extra module-level table; less consistent with neighbouring helpers |
| Also remove `y` or accented vowels | Rejected | The issue fixes the ten-ASCII-vowel set and keeps `y` and non-ASCII letters |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #425 | 2026-12-03 | Initial feature design |
