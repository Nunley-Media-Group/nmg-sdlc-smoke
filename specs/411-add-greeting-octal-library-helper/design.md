# Design: Add greeting_octal library helper

**Issue**: #411
**Date**: 2026-12-02
**Status**: Approved
**Author**: NMG

## Overview

The new helper follows `greeting_binary`. It calls `greet(name)`, which validates the name. It then encodes the completed greeting as UTF-8 and formats each byte with `f"{b:03o}"`, joined by single spaces. It is exported from the package root and documented in the README Library section. It needs no new import, no new module, and no runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_binary` and before `greeting_quoted_printable`, using the same two-blank-line spacing as the neighbouring helpers:

```python
def greeting_octal(name: str) -> str:
    return " ".join(f"{b:03o}" for b in greet(name).encode("utf-8"))
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Formatting.** `03o` zero-pads every byte to exactly 3 octal digits. A byte holds at most 255, which is `377` in octal, so 3 digits always suffice. Tokens are joined by one ASCII space, with no leading or trailing whitespace. `"Ada"` gives 10 values; `"Zoë"` gives 11, because `ë` is the two UTF-8 bytes `C3 AB` (`303 253`); `"李"` gives 10, because `李` is the three UTF-8 bytes `E6 9D 8E` (`346 235 216`).
- **Round trip.** `bytes(int(t, 8) for t in greeting_octal(name).split(" ")).decode("utf-8") == greet(name)` for every valid name.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_octal as greeting_octal` immediately after the `greeting_non_ascii_count` import line and before the `greeting_punctuation_count` import line;
- add `"greeting_octal"` to `__all__` immediately after `"greeting_non_ascii_count"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_octal,` to the import list immediately after `greeting_non_ascii_count,`;
- add the example `greeting_octal("Hi")  # "110 145 154 154 157 054 040 110 151"` immediately after the `greeting_binary("Hi")` example line;
- add this exact prose line on the line immediately after the `greeting_binary` prose line:

```markdown
`greeting_octal` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its bytes as space-separated, zero-padded 3-digit octal values in a `str` (for example `Hi` gives `110 145 154 154 157 054 040 110 151`); non-ASCII characters produce one octal value per UTF-8 byte, no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_octal_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_octal_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_octal(name: str) -> str` | Valid nonblank string name | Space-separated 3-digit octal values as `str`. Invalid input raises `ValueError("name must not be blank")` | `" ".join(f"{b:03o}" for b in greet(name).encode("utf-8"))` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `f"{b:03o}"` per UTF-8 byte, space-joined | Selected | One line, fixed width, mirrors `greeting_binary`, no dependency |
| Backslash escapes (`\110\145...`) | Rejected | Out of scope; harder to tokenize |
| `0o`-prefixed values (`oct(b)`) | Rejected | Out of scope; variable width |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #411 | 2026-12-02 | Initial feature design |
