# Design: Add greeting_atbash library helper

**Issue**: #420
**Date**: 2026-12-02
**Status**: Approved
**Author**: NMG

## Overview

The new helper goes right after `greeting_rot47`. It calls `greet(name)`, which validates the name, then translates the completed greeting through an Atbash table built from the already-imported `string` module. It is exported from the package root and documented in the README Library section. It needs no new import, no new module, and no runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_rot47` and before `greeting_url_encoded`, using the same two-blank-line spacing as the neighbouring helpers:

```python
def greeting_atbash(name: str) -> str:
    return greet(name).translate(
        str.maketrans(
            string.ascii_uppercase + string.ascii_lowercase,
            string.ascii_uppercase[::-1] + string.ascii_lowercase[::-1],
        )
    )
```

- **Validation.** `greet(name)` runs first, so invalid names raise its `ValueError("name must not be blank")` unchanged.
- **Mirroring.** Only `A`–`Z` and `a`–`z` are mapped, each to the letter at the mirrored position in the same case. Every other character passes through. The mapping is its own inverse.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_atbash as greeting_atbash` immediately after the `greeting_rot47` import line;
- add `"greeting_atbash"` to `__all__` immediately after `"greeting_rot47"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_atbash,` to the import list immediately after `greeting_rot47,`;
- add the example `greeting_atbash("Ada")  # "Svool, Zwz"` immediately after the `greeting_rot47("Ada")` example line;
- add this exact prose line on the line immediately after the `greeting_rot47` prose line:

```markdown
`greeting_atbash` applies the Atbash cipher to the complete greeting (not the name alone), mirroring each ASCII letter within its case (`A`↔`Z`, `B`↔`Y`, …, `a`↔`z`) and leaving every other character, including digits, punctuation, the space, and non-ASCII characters, unchanged; applying Atbash again restores the greeting, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the five acceptance scenarios go in `tests/features/add_greeting_atbash_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_atbash_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_atbash(name: str) -> str` | Valid nonblank string name | Atbash-encoded greeting as `str`. Invalid input raises `ValueError("name must not be blank")` | Mirrors ASCII letters of `greet(name)` within their case and leaves all other characters unchanged |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `str.translate` with a `str.maketrans` table built from `string` constants inside the function | Selected | Short and explicit. `string` is already imported, and there is no module-level state |
| Module-level translation table | Rejected | Adds module-level state for no behavioral gain |
| Per-character arithmetic generator | Rejected | Needs separate case branches and is harder to read than a translation table |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #420 | 2026-12-02 | Initial feature design |
