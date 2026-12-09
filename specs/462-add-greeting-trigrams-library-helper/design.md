# Design: Add greeting_trigrams library helper

**Issue**: #462
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## Overview

`greeting_trigrams` is a pure, character-level helper. It sits next to `greeting_bigrams` in `src/nmg_sdlc_smoke/greet.py`. It builds the greeting once with `greet(name)` and slices consecutive three-code-point windows. Validation comes unchanged from `greet`. It adds no new module, import, or runtime dependency. It is exported from the package root and documented in the README Library section.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add this function immediately after `greeting_bigrams` and before `greeting_unicode_names`:

```python
def greeting_trigrams(name: str) -> list[str]:
    greeting = greet(name)
    return [greeting[i : i + 3] for i in range(len(greeting) - 2)]
```

- **Validation.** `greet(name)` runs first, so invalid names raise `ValueError("name must not be blank")` unchanged.
- **Length.** A valid greeting is always at least 8 code points (`Hello, ` plus one non-blank character). The result is therefore never empty, and its length is `len(greet(name)) - 2`.
- **Unicode.** Slicing works on Python `str` code points with no normalization. Precomposed `ë` is one code point, so `Zoë` ends with the trigram `Zoë`.

In `src/nmg_sdlc_smoke/__init__.py`:

- add `from .greet import greeting_trigrams as greeting_trigrams` between the `greeting_train_case` and `greeting_unicode_names` imports;
- add `"greeting_trigrams"` to `__all__` between `"greeting_train_case"` and `"greeting_unicode_names"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:

- add `greeting_trigrams,` to the import list right after `greeting_bigrams,`;
- add the example line `greeting_trigrams("Ada")  # ["Hel", "ell", "llo", "lo,", "o, ", ", A", " Ad", "Ada"]` right after the `greeting_bigrams("Ada")` example line;
- add this exact prose line on the line right after the `greeting_bigrams` prose line:

```markdown
`greeting_trigrams` returns a new `list[str]` of the overlapping three-character substrings of the complete greeting (not the name alone), including the `Hello, ` prefix, in greeting order with duplicates kept, so its length is always two less than the greeting's length in code points (for example `Ada` gives `['Hel', 'ell', 'llo', 'lo,', 'o, ', ', A', ' Ad', 'Ada']`); no Unicode normalization or case change is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_trigrams_library_helper.feature`. Their steps go in `tests/features/steps/test_greeting_trigrams_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_trigrams(name: str) -> list[str]` | Valid non-blank string name | New `list[str]` of `len(greet(name)) - 2` three-code-point strings. Invalid input raises `ValueError("name must not be blank")` | `[g[i : i + 3] for i in range(len(g) - 2)]` with `g = greet(name)` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Index slicing over `greet(name)` | Selected | Matches FR1 literally and mirrors `greeting_bigrams` |
| Generalize to a shared n-gram helper | Rejected | Out of scope for #462; changes no existing helper |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #462 | 2026-12-09 | Initial feature design |
