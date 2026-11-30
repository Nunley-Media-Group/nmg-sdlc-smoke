# Design: Add greeting_utf8_length library helper

**Issue**: #393
**Date**: 2026-11-29
**Status**: Approved
**Author**: NMG

## Overview

The new helper follows `greeting_utf16_length`. It calls `greet(name)`, which validates the name, then encodes the completed greeting as UTF-8 and returns the length of the resulting bytes. It is exported from the package root and documented in the README Library section. It needs no new import, no new module, and no runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_utf16_length` and before `greeting_is_ascii`, with one blank line on each side to match the neighbouring helpers:

```python
def greeting_utf8_length(name: str) -> int:
    return len(greet(name).encode("utf-8"))
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Encoding.** Strict UTF-8 with no Unicode normalization. Every valid `str` from `greet` encodes, except one that contains lone surrogates. Lone surrogates are not among the specified inputs.
- **Return type.** `len()` of `bytes` is an `int`.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_utf8_length as greeting_utf8_length` immediately after the `greeting_utf16_length` import line;
- add `"greeting_utf8_length"` to `__all__` immediately after `"greeting_utf16_length"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_utf8_length,` to the import list immediately after `greeting_utf16_length,`;
- add the example `greeting_utf8_length("Ada")  # 10` immediately after `greeting_utf16_length("Ada")  # 10`;
- add this exact prose line immediately after the `greeting_utf16_length` prose line, separated by one blank line:

```markdown
`greeting_utf8_length` returns the number of bytes in the UTF-8 encoding of the complete greeting (not the name alone), including the `Hello, ` prefix, so a non-ASCII character counts as its multi-byte UTF-8 width (for example `Ada` gives `10` and `😀` gives `11`); no Unicode normalization is applied, so precomposed and decomposed spellings of a name can produce different lengths, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: four acceptance scenarios go in `tests/features/add_greeting_utf8_length_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_utf8_length_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_utf8_length(name: str) -> int` | Valid nonblank string name | `int`. Invalid input raises `ValueError("name must not be blank")` | Byte length of `greet(name).encode("utf-8")`: `"Ada"` → `10`, `"😀"` → `11` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `len(greet(name).encode("utf-8"))` | Selected | Standard library, one line, matches `greeting_utf16_length` |
| `len(greeting_bytes(name))` | Rejected | Couples the helper to another helper's encoding contract. The direct form mirrors the sibling |
| Configurable encoding parameter | Rejected | Out of scope; keeps the single-argument helper signature |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #393 | 2026-11-29 | Initial feature design |
