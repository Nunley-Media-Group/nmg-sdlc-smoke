# Design: Add greeting_alternating_case library helper

**Issue**: #468
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## Overview

`greeting_alternating_case` is a pure, character-level case helper. It sits next to `greeting_swapcase` in `src/nmg_sdlc_smoke/greet.py`. It builds the greeting once with `greet(name)`, walks its characters, and keeps a counter of letters seen. Letters at even counter values are uppercased and letters at odd values are lowercased; every other character is copied unchanged. Validation comes unchanged from `greet`. The helper adds no new module, import, or runtime dependency. It is exported from the package root and documented in the README Library section.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add this function immediately after `greeting_swapcase`, following that function's blank-line spacing:

```python
def greeting_alternating_case(name: str) -> str:
    chars = []
    letter_index = 0
    for ch in greet(name):
        if ch.isalpha():
            chars.append(ch.upper() if letter_index % 2 == 0 else ch.lower())
            letter_index += 1
        else:
            chars.append(ch)
    return "".join(chars)
```

- **Validation.** `greet(name)` runs first, so invalid names raise `ValueError("name must not be blank")` unchanged.
- **Letters.** `str.isalpha()` is true for `ë` (U+00EB) and false for the combining diaeresis U+0308. So `"Zoë"` gives `"HeLlO, zOë"`: the mark is copied unchanged and the counter does not move.
- **Type.** `"".join` returns a plain `str`.

In `src/nmg_sdlc_smoke/__init__.py`:

- add `from .greet import greeting_alternating_case as greeting_alternating_case` between the `greeting_alnum_count` and `greeting_ascii85` imports;
- add `"greeting_alternating_case"` to `__all__` between `"greeting_alnum_count"` and `"greeting_ascii85"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:

- add `greeting_alternating_case,` to the import list immediately after `greeting_alnum_count,`;
- add the example line `greeting_alternating_case("Ada")  # "HeLlO, aDa"` right after the `greeting_swapcase("Ada")` example line;
- add this exact prose line, as its own paragraph, right after the `greeting_swapcase` prose line:

```markdown
`greeting_alternating_case` returns the complete greeting (not the name alone), including the `Hello, ` prefix, with its letters (characters for which `str.isalpha()` is true) alternately uppercased and lowercased by per-character `str.upper()` and `str.lower()`, starting with an uppercase first letter, so the input case of the name is ignored (for example `Ada` and `ADA` both give `HeLlO, aDa`); spaces, punctuation, digits, and combining marks are returned unchanged and do not advance the alternation, no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the five acceptance scenarios go in `tests/features/add_greeting_alternating_case_library_helper.feature`. Their steps go in `tests/features/steps/test_greeting_alternating_case_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_alternating_case(name: str) -> str` | Valid non-blank string name | `str` greeting with alternating letter case. Invalid input raises `ValueError("name must not be blank")` | Letters-only alternation starting uppercase; non-letters unchanged |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Counter over letters only (`str.isalpha()`) | Selected | Matches FR1 and FR2 and the issue's expected values |
| Alternate by character index over the whole string | Rejected | Spaces and punctuation would shift the pattern; out of scope for #468 |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #468 | 2026-12-09 | Initial feature design |
