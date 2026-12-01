# Design: Add greeting_punycode library helper

**Issue**: #405
**Date**: 2026-12-01
**Status**: Approved
**Author**: NMG

## Overview

The new helper follows `greeting_shell_quoted`. It calls `greet(name)`, which validates the name, then encodes the completed greeting with the standard-library `punycode` codec and decodes the ASCII bytes back to `str`. It is exported from the package root and documented in the README Library section. It needs no new import, no new module, and no runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_shell_quoted` and before `greeting_quoted_printable`, matching the two-blank-line spacing of the neighbouring helpers:

```python
def greeting_punycode(name: str) -> str:
    return greet(name).encode("punycode").decode("ascii")
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Encoding.** The `punycode` codec (RFC 3492) emits only ASCII bytes: the basic code points in order, then `-`, then the encoded insertions. The `-` is always present because every greeting contains basic code points, so `"Ada"` gives `Hello, Ada-` and `"Zoë"` gives `Hello, Zo-34a`.
- **Round trip.** `greeting_punycode(name).encode("ascii").decode("punycode") == greet(name)` for every valid name.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_punycode as greeting_punycode` immediately after the `greeting_punctuation_count` import line and before the `greeting_quoted_printable` import line;
- add `"greeting_punycode"` to `__all__` immediately after `"greeting_punctuation_count"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_punycode,` to the import list immediately after `greeting_punctuation_count,`;
- add the example `greeting_punycode("Zoë")  # "Hello, Zo-34a"` immediately after the `greeting_shell_quoted("Ada")` example line;
- add this exact prose line on the line immediately after the `greeting_shell_quoted` prose line:

```markdown
`greeting_punycode` returns the Punycode encoding of the complete greeting (not the name alone), including the `Hello, ` prefix, as an ASCII `str`: ASCII characters are kept in order, followed by `-` and the encoded non-ASCII characters (for example `Ada` gives `Hello, Ada-` and `Zoë` gives `Hello, Zo-34a`); decoding it with the `punycode` codec returns the greeting, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: four acceptance scenarios go in `tests/features/add_greeting_punycode_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_punycode_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_punycode(name: str) -> str` | Valid nonblank string name | ASCII `str`. Invalid input raises `ValueError("name must not be blank")` | `greet(name).encode("punycode").decode("ascii")`; `"Ada"` gives `Hello, Ada-` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Standard-library `punycode` codec | Selected | One line, RFC 3492, no dependency |
| `idna` codec / `xn--` labels | Rejected | Splits on dots, applies nameprep, and rejects some names; out of scope |
| Hand-written RFC 3492 encoder | Rejected | Duplicates the standard library |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #405 | 2026-12-01 | Initial feature design |
