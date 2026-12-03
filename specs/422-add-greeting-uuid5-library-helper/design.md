# Design: Add greeting_uuid5 library helper

**Issue**: #422
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Overview

The new helper sits at the end of the checksum helpers, after `greeting_crc_hqx`. It calls `greet(name)`, which validates the name, then derives a version-5 UUID from the completed greeting in the URL namespace with the standard-library `uuid` module. It is exported from the package root and documented in the README Library section. It adds no new module and no runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`:
- add `import uuid` between `import unicodedata` and `import zlib`;
- add the following immediately after `greeting_crc_hqx` and before `greeting_has_semicolon`, using the same two-blank-line spacing as the neighbouring helpers:

```python
def greeting_uuid5(name: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_URL, greet(name)))
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Derivation.** `uuid.uuid5` hashes the namespace bytes plus the UTF-8 encoding of the greeting with SHA-1 and sets the version-5 and RFC 4122 variant bits; `str()` gives the canonical lowercase hyphenated 36-character form. No Unicode normalization is applied.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_uuid5 as greeting_uuid5` immediately after the `greeting_utf32_length` import line;
- add `"greeting_uuid5"` to `__all__` immediately after `"greeting_utf32_length"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_uuid5,` to the import list immediately after `greeting_utf32_length,`;
- add the example `greeting_uuid5("Ada")  # "088ae7fb-68a3-5967-9be2-ac26c7c30231"` immediately after the `greeting_crc_hqx("Ada")` example line;
- add this exact prose line on the line immediately after the `greeting_crc_hqx` prose line:

```markdown
`greeting_uuid5` returns the version-5 UUID of the complete greeting (not the name alone), including the `Hello, ` prefix, in the URL namespace (`uuid.NAMESPACE_URL`) as a lowercase hyphenated 36-character `str`, so the same name always gives the same UUID and different names give different UUIDs; no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the five acceptance scenarios go in `tests/features/add_greeting_uuid5_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_uuid5_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_uuid5(name: str) -> str` | Valid nonblank string name | Canonical UUID5 string. Invalid input raises `ValueError("name must not be blank")` | `str(uuid.uuid5(uuid.NAMESPACE_URL, greet(name)))` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `uuid.uuid5` with `NAMESPACE_URL`, returned as `str` | Selected | Standard library, deterministic, matches the string-returning helper pattern |
| Return a `uuid.UUID` object | Rejected | Every encoding helper returns plain built-in types |
| `NAMESPACE_DNS` or a custom namespace | Rejected | The issue fixes the URL namespace and its oracle values |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #422 | 2026-12-03 | Initial feature design |
