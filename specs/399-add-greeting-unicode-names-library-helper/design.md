# Design: Add greeting_unicode_names library helper

**Issue**: #399
**Date**: 2026-11-30
**Status**: Approved
**Author**: NMG

## Overview

The new helper follows `greeting_codepoints`. It calls `greet(name)`, which validates the name, then looks up each code point of the completed greeting with `unicodedata.name`. A code point with no name gets a `U+XXXX` placeholder instead. The helper is exported from the package root and documented in the README Library section. `unicodedata` is already imported in `greet.py`, so it needs no new import, no new module, and no runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_codepoints` and before `greeting_utf16_length`, matching the spacing of the neighbouring helpers:

```python
def greeting_unicode_names(name: str) -> list[str]:
    return [unicodedata.name(ch, f"U+{ord(ch):04X}") for ch in greet(name)]
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Lookup.** Iterating a `str` yields one code point at a time, so a character outside the Basic Multilingual Plane is one entry. The default argument of `unicodedata.name` is returned for any code point without a name, such as a control character or an unassigned code point, so the call never raises for a valid name.
- **Placeholder.** `f"U+{ord(ch):04X}"` gives uppercase hexadecimal zero-padded to at least four digits, for example `U+0001` and `U+0378`.
- **No normalization.** The greeting is used as given, so decomposed input keeps its combining marks as separate entries.
- **Unicode version.** Names come from the Unicode database bundled with the running Python. The specified inputs have the same names in every database bundled with Python 3.12 and later.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_unicode_names as greeting_unicode_names` immediately after the `greeting_codepoints` import line;
- add `"greeting_unicode_names"` to `__all__` immediately after `"greeting_codepoints"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_unicode_names,` to the import list immediately after `greeting_codepoints,`;
- add the example `greeting_unicode_names("Ada")[-1]  # 'LATIN SMALL LETTER A'` immediately after the `greeting_codepoints("Ada")` example line;
- add this exact prose line immediately after the `greeting_codepoints` prose line, separated by one blank line:

```markdown
`greeting_unicode_names` returns a new `list[str]` with the Unicode character name of each code point of the complete greeting (not the name alone), including the `Hello, ` prefix, so a character outside the Basic Multilingual Plane contributes exactly one name (for example the last entry for `Ada` is `LATIN SMALL LETTER A`); a code point with no Unicode name, such as a control character or an unassigned code point, is given as a `U+XXXX` placeholder in uppercase hexadecimal with at least four digits (for example `U+0001`); no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: five acceptance scenarios go in `tests/features/add_greeting_unicode_names_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_unicode_names_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_unicode_names(name: str) -> list[str]` | Valid nonblank string name | `list[str]`. Invalid input raises `ValueError("name must not be blank")` | One Unicode name per code point of `greet(name)`; `"Ada"` ends with `LATIN SMALL LETTER A`; unnamed code points become `U+XXXX` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `unicodedata.name(ch, f"U+{ord(ch):04X}")` per code point | Selected | Standard library, one line, never raises for a valid name |
| `unicodedata.name(ch)` without a default | Rejected | Raises `ValueError` for control and unassigned code points, which the issue rules out |
| `None` for unnamed code points | Rejected | The issue chose a `U+XXXX` placeholder and a `list[str]` result |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #399 | 2026-11-30 | Initial feature design |
