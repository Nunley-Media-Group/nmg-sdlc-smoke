# Design: Add greeting_rot47 library helper

**Issue**: #417
**Date**: 2026-12-02
**Status**: Approved
**Author**: NMG

## Overview

The new helper sits next to `greeting_rot13`. It calls `greet(name)`, which validates the name, then maps each character of the completed greeting through ROT47. It is exported from the package root and documented in the README Library section. It needs no new import, no new module, and no runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_rot13` and before `greeting_url_encoded`, using the same two-blank-line spacing as the neighbouring helpers:

```python
def greeting_rot47(name: str) -> str:
    return "".join(
        chr(33 + (ord(char) - 33 + 47) % 94) if "!" <= char <= "~" else char
        for char in greet(name)
    )
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Rotation.** Only characters `!` (33) through `~` (126) rotate, by 47 within that 94-character range; the space (32) and every non-ASCII character pass through. Because 47 is half of 94, the transform is its own inverse.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_rot47 as greeting_rot47` immediately after the `greeting_rot13` import line;
- add `"greeting_rot47"` to `__all__` immediately after `"greeting_rot13"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_rot47,` to the import list immediately after `greeting_rot13,`;
- add the example `greeting_rot47("Ada")  # "w6==@[ p52"` immediately after the `greeting_rot13("Ada")` example line;
- add this exact prose line on the line immediately after the `greeting_rot13` prose line:

```markdown
`greeting_rot47` applies ROT47 to the complete greeting (not the name alone), rotating every character from `!` through `~` (code points 33–126) by 47 places within that range, so letters, digits, and punctuation all change, and leaving every other character, including the space and non-ASCII characters, unchanged; applying ROT47 again restores the greeting, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the five acceptance scenarios go in `tests/features/add_greeting_rot47_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_rot47_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_rot47(name: str) -> str` | Valid nonblank string name | ROT47-encoded greeting as `str`. Invalid input raises `ValueError("name must not be blank")` | Rotates code points 33–126 of `greet(name)` by 47 within that range |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Per-character generator with the arithmetic formula | Selected | Short, explicit, no dependency or module-level state |
| `str.maketrans` table built at import | Rejected | Adds module-level state for no behavioral gain |
| `codecs` ROT47 codec | Rejected | The standard library has no ROT47 codec |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #417 | 2026-12-02 | Initial feature design |
