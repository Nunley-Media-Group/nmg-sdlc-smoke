# Design: Add greeting_utf32_length library helper

**Issue**: #396
**Date**: 2026-11-30
**Status**: Approved
**Author**: NMG

## Overview

The new helper follows `greeting_utf16_length`. It calls `greet(name)`, which validates the name, then encodes the completed greeting with the BOM-free `utf-32-le` codec and returns the byte length divided by four. It is exported from the package root and documented in the README Library section. It needs no new import, no new module, and no runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_utf8_length` and before `greeting_is_ascii`, matching the spacing of the neighbouring length helpers:

```python
def greeting_utf32_length(name: str) -> int:
    return len(greet(name).encode("utf-32-le")) // 4
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Encoding.** `utf-32-le` emits no byte-order mark, so every code point is exactly four bytes and the result equals the code-point count. No Unicode normalization. Lone surrogates are not among the specified inputs.
- **Return type.** Integer floor division of an `int` is an `int`.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_utf32_length as greeting_utf32_length` immediately after the `greeting_utf16_length` import line;
- add `"greeting_utf32_length"` to `__all__` immediately after `"greeting_utf16_length"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_utf32_length,` to the import list immediately after `greeting_utf8_length,`;
- add the example `greeting_utf32_length("Ada")  # 10` immediately after `greeting_utf8_length("Ada")  # 10`;
- add this exact prose line immediately after the `greeting_utf8_length` prose line, separated by one blank line:

```markdown
`greeting_utf32_length` returns the number of UTF-32 code units in the complete greeting (not the name alone), including the `Hello, ` prefix and excluding any byte-order mark, so every code point, including a character outside the Basic Multilingual Plane, counts as one unit (for example `Ada` gives `10` and `😀` gives `8`); no Unicode normalization is applied, so precomposed and decomposed spellings of a name can produce different lengths, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: four acceptance scenarios go in `tests/features/add_greeting_utf32_length_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_utf32_length_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_utf32_length(name: str) -> int` | Valid nonblank string name | `int`. Invalid input raises `ValueError("name must not be blank")` | UTF-32 code units of `greet(name)`: `"Ada"` → `10`, `"😀"` → `8` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `len(greet(name).encode("utf-32-le")) // 4` | Selected | Standard library, one line, mirrors `greeting_utf16_length` |
| `len(greet(name))` | Rejected | Same result, but hides the encoding contract the helper names |
| `encode("utf-32")` | Rejected | Prepends a 4-byte byte-order mark, giving one extra unit |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #396 | 2026-11-30 | Initial feature design |
