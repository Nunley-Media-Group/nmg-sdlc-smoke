# Design: Add greeting_codepoint_sum library helper

**Issue**: #465
**Date**: 2026-12-08
**Status**: Approved
**Author**: NMG

## Overview

`greeting_codepoint_sum` is a pure, character-level helper. It sits next to `greeting_codepoints` in `src/nmg_sdlc_smoke/greet.py`. It builds the greeting once with `greet(name)` and sums `ord()` over its characters. Validation comes unchanged from `greet`. It adds no new module, import, or runtime dependency. It is exported from the package root and documented in the README Library section.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add this function immediately after `greeting_codepoints` and before `greeting_bigrams`:

```python
def greeting_codepoint_sum(name: str) -> int:
    return sum(ord(ch) for ch in greet(name))
```

- **Validation.** `greet(name)` runs first, so invalid names raise `ValueError("name must not be blank")` unchanged.
- **Type.** `sum` over `int` values returns a plain `int`.
- **Unicode.** `ord` works on Python `str` code points with no normalization. Precomposed `ë` (U+00EB) contributes 235; `e` plus U+0308 contributes 101 + 776.

In `src/nmg_sdlc_smoke/__init__.py`:

- add `from .greet import greeting_codepoint_sum as greeting_codepoint_sum` between the `greeting_cobol_case` and `greeting_codepoints` imports;
- add `"greeting_codepoint_sum"` to `__all__` between `"greeting_cobol_case"` and `"greeting_codepoints"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:

- add `greeting_codepoint_sum,` to the import list immediately before `greeting_codepoints,`;
- add the example line `greeting_codepoint_sum("Ada")  # 838` right after the `greeting_codepoints("Ada")` example line;
- add this exact prose line on the line right after the `greeting_codepoints` prose line:

```markdown
`greeting_codepoint_sum` returns the `int` sum of the `ord()` values of every character of the complete greeting (not the name alone), including the `Hello, ` prefix, so it always equals `sum(greeting_codepoints(name))` (for example `Ada` gives `838`); no Unicode normalization or case change is applied, so precomposed and decomposed forms of the same visible name give different sums, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_codepoint_sum_library_helper.feature`. Their steps go in `tests/features/steps/test_greeting_codepoint_sum_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_codepoint_sum(name: str) -> int` | Valid non-blank string name | `int` sum of the greeting's code points. Invalid input raises `ValueError("name must not be blank")` | `sum(ord(ch) for ch in greet(name))` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `sum(ord(ch) for ch in greet(name))` | Selected | Matches FR1 literally and needs no other helper |
| Sum over UTF-8 bytes | Rejected | Out of scope for #465; differs from `greeting_codepoints` |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #465 | 2026-12-08 | Initial feature design |
