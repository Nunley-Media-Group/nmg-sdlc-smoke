# Design: Add greeting_alternating_case library helper

**Issue**: #469
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## Overview

`greeting_alternating_case` is a pure, character-level case helper. It sits next to `greeting_swapcase` in `src/nmg_sdlc_smoke/greet.py`. It builds the greeting once with `greet(name)`, then walks it with a counter of alphabetic characters seen so far. Validation comes unchanged from `greet`. It adds no new module, import, or runtime dependency. It is exported from the package root and documented in the README Library section.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add this function immediately after `greeting_swapcase` and before `greeting_titlecase`:

```python
def greeting_alternating_case(name: str) -> str:
    chars = []
    letter_index = 0
    for ch in greet(name):
        if ch.isalpha():
            chars.append(ch.upper() if letter_index % 2 else ch.lower())
            letter_index += 1
        else:
            chars.append(ch)
    return "".join(chars)
```

- **Validation.** `greet(name)` runs first, so invalid names raise `ValueError("name must not be blank")` unchanged.
- **Alternation.** Only `str.isalpha()` characters advance `letter_index`. Spaces, `,`, digits, `-`, and combining marks such as U+0308 are appended unchanged.
- **Unicode.** No normalization is applied. Precomposed `ë` (the 8th letter, odd index) becomes `Ë`. Uncased letters such as `李` count toward the alternation but `lower()`/`upper()` return them unchanged.

In `src/nmg_sdlc_smoke/__init__.py`:

- add `from .greet import greeting_alternating_case as greeting_alternating_case` between the `greeting_alnum_count` and `greeting_ascii85` imports;
- add `"greeting_alternating_case"` to `__all__` between `"greeting_alnum_count"` and `"greeting_ascii85"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:

- add `greeting_alternating_case,` to the import list immediately after `greeting_alnum_count,`;
- add the example line `greeting_alternating_case("Ada")  # "hElLo, AdA"` right after the `greeting_swapcase("Ada")` example line;
- add this exact prose line on the line right after the `greeting_swapcase` prose line:

```markdown
`greeting_alternating_case` returns the complete greeting (not the name alone), including the `Hello, ` prefix, with its letters in alternating case: the first character for which `str.isalpha()` is true is lowercased, the second uppercased, and so on, while spaces, punctuation, digits, and combining marks are copied unchanged and do not advance the alternation (for example `Ada` gives `hElLo, AdA` and `R2-D2` gives `hElLo, R2-d2`); uncased letters such as `李` still advance the alternation, no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_alternating_case_library_helper.feature`. Their steps go in `tests/features/steps/test_greeting_alternating_case_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_alternating_case(name: str) -> str` | Valid non-blank string name | `str` greeting with alternating letter case. Invalid input raises `ValueError("name must not be blank")` | Letter k (0-based, `str.isalpha()` only) is `lower()` when k is even and `upper()` when odd; other characters are unchanged |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Counter over `str.isalpha()` characters only | Selected | Matches FR1 and FR2; punctuation and spaces do not disturb the pattern |
| Alternate by character position | Rejected | Out of scope for #469; spaces and punctuation would break the visible pattern |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #469 | 2026-12-09 | Initial feature design |
