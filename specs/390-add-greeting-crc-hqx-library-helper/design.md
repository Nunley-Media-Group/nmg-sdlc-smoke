# Design: Add greeting_crc_hqx library helper

**Issue**: #390
**Date**: 2026-11-28
**Status**: Approved
**Author**: NMG

## Overview

The new helper follows `greeting_crc32` and `greeting_adler32`. It calls `greet(name)`, which validates the name, then encodes the completed greeting as UTF-8 and returns `binascii.crc_hqx(data, 0)`. It is exported from the package root and documented in the README Library section. The only new import is the standard-library `binascii` module. There is no new module and no runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`:
- add `import binascii` immediately after `import base64`;
- add the following immediately after `greeting_adler32`, with two blank lines on each side:

```python
def greeting_crc_hqx(name: str) -> int:
    return binascii.crc_hqx(greet(name).encode("utf-8"), 0)
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Encoding.** UTF-8 with no Unicode normalization.
- **Return type.** `binascii.crc_hqx` returns an `int` in `0`–`65535`. The initial value is fixed at `0` (the XMODEM variant).

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_crc_hqx as greeting_crc_hqx` immediately after the `greeting_crc32` import line;
- add `"greeting_crc_hqx"` to `__all__` immediately after `"greeting_crc32"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_crc_hqx,` to the import list immediately after `greeting_crc32,`;
- add the example `greeting_crc_hqx("Ada")  # 30200` immediately after `greeting_adler32("Ada")  # 312279879`;
- add this exact prose line immediately after the `greeting_adler32` prose line:

```markdown
`greeting_crc_hqx` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its 16-bit CRC-CCITT (XMODEM, initial value 0) checksum from `binascii.crc_hqx` as an `int` between `0` and `65535`; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different checksums, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: four acceptance scenarios go in `tests/features/add_greeting_crc_hqx_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_crc_hqx_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_crc_hqx(name: str) -> int` | Valid nonblank string name | `int` in `0`–`65535`. Invalid input raises `ValueError("name must not be blank")` | CRC-CCITT (XMODEM) of the UTF-8 bytes of `greet(name)`: `"Ada"` → `30200` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `binascii.crc_hqx(data, 0)` | Selected | Standard library; one line; matches the sibling checksum helpers |
| Initial value `0xFFFF` (CCITT-FALSE) | Rejected | Initial value `0` was the issue's decision |
| Configurable initial value parameter | Rejected | Out of scope; keeps the single-argument helper signature |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #390 | 2026-11-28 | Initial feature design |
