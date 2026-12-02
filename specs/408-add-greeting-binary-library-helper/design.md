# Design: Add greeting_binary library helper

**Issue**: #408
**Date**: 2026-12-01
**Status**: Approved
**Author**: NMG

## Overview

The new helper follows `greeting_punycode`. It calls `greet(name)`, which validates the name. It then encodes the completed greeting as UTF-8 and formats each byte with `f"{b:08b}"`, joined by single spaces. It is exported from the package root and documented in the README Library section. It needs no new import, no new module, and no runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_punycode` and before `greeting_quoted_printable`, using the same two-blank-line spacing as the neighbouring helpers:

```python
def greeting_binary(name: str) -> str:
    return " ".join(f"{b:08b}" for b in greet(name).encode("utf-8"))
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Formatting.** `08b` zero-pads every byte to exactly 8 binary digits. Tokens are joined by one ASCII space, with no leading or trailing whitespace. `"Ada"` gives 10 octets; `"Zoë"` gives 11, because `ë` is the two UTF-8 bytes `C3 AB`; `"李"` gives 10, because `李` is the three UTF-8 bytes `E6 9D 8E`.
- **Round trip.** `bytes(int(t, 2) for t in greeting_binary(name).split(" ")).decode("utf-8") == greet(name)` for every valid name.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_binary as greeting_binary` immediately after the `greeting_base85` import line and before the `greeting_blake2b` import line;
- add `"greeting_binary"` to `__all__` immediately after `"greeting_base85"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_binary,` to the import list immediately after `greeting_base85,`;
- add the example `greeting_binary("Hi")  # "01001000 01100101 01101100 01101100 01101111 00101100 00100000 01001000 01101001"` immediately after the `greeting_punycode("Zoë")` example line;
- add this exact prose line on the line immediately after the `greeting_punycode` prose line:

```markdown
`greeting_binary` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its bytes as space-separated, zero-padded 8-bit binary octets in a `str` (for example `Hi` gives `01001000 01100101 01101100 01101100 01101111 00101100 00100000 01001000 01101001`); non-ASCII characters produce one octet per UTF-8 byte, no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_binary_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_binary_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_binary(name: str) -> str` | Valid nonblank string name | Space-separated 8-bit binary octets as `str`. Invalid input raises `ValueError("name must not be blank")` | `" ".join(f"{b:08b}" for b in greet(name).encode("utf-8"))` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `f"{b:08b}"` per UTF-8 byte, space-joined | Selected | One line, byte-aligned, readable, no dependency |
| `bin(int.from_bytes(...))` contiguous bit string | Rejected | Drops leading zeros and octet boundaries; contiguous form is out of scope |
| Per-code-point binary (`ord(c)`) | Rejected | Variable width; does not show UTF-8 bytes |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #408 | 2026-12-01 | Initial feature design |
