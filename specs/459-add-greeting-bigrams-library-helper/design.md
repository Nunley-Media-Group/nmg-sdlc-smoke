# Design: Add greeting_bigrams library helper

**Issue**: #459
**Date**: 2026-12-08
**Status**: Approved
**Author**: NMG

## Overview

`greeting_bigrams` is a pure, character-level helper. It sits next to `greeting_codepoints` in `src/nmg_sdlc_smoke/greet.py`. It builds the greeting once with `greet(name)` and slices consecutive two-code-point windows. Validation comes unchanged from `greet`. It adds no new module, import, or runtime dependency. It is exported from the package root and documented in the README Library section.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add this function immediately after `greeting_codepoints` and before `greeting_unicode_names`:

```python
def greeting_bigrams(name: str) -> list[str]:
    greeting = greet(name)
    return [greeting[i : i + 2] for i in range(len(greeting) - 1)]
```

- **Validation.** `greet(name)` runs first, so invalid names raise `ValueError("name must not be blank")` unchanged.
- **Length.** A valid greeting is always at least 8 code points (`Hello, ` plus one non-blank character). The result is therefore never empty, and its length is `len(greet(name)) - 1`.
- **Unicode.** Slicing works on Python `str` code points with no normalization. Precomposed `ë` is one code point, so `Zoë` ends with the bigram `oë`.

In `src/nmg_sdlc_smoke/__init__.py`:

- add `from .greet import greeting_bigrams as greeting_bigrams` between the `greeting_base85` and `greeting_binary` imports;
- add `"greeting_bigrams"` to `__all__` between `"greeting_base85"` and `"greeting_binary"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:

- add `greeting_bigrams,` to the import list right after `greeting_base85,`;
- add the example line `greeting_bigrams("Ada")  # ["He", "el", "ll", "lo", "o,", ", ", " A", "Ad", "da"]` right after the `greeting_codepoints("Ada")` example line;
- add this exact prose line on the line right after the `greeting_codepoints` prose line:

```markdown
`greeting_bigrams` returns a new `list[str]` of the overlapping two-character substrings of the complete greeting (not the name alone), including the `Hello, ` prefix, in greeting order with duplicates kept, so its length is always one less than the greeting's length in code points (for example `Ada` gives `['He', 'el', 'll', 'lo', 'o,', ', ', ' A', 'Ad', 'da']`); no Unicode normalization or case change is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_bigrams_library_helper.feature`. Their steps go in `tests/features/steps/test_greeting_bigrams_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_bigrams(name: str) -> list[str]` | Valid non-blank string name | New `list[str]` of `len(greet(name)) - 1` two-code-point strings. Invalid input raises `ValueError("name must not be blank")` | `[g[i : i + 2] for i in range(len(g) - 1)]` with `g = greet(name)` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Index slicing over `greet(name)` | Selected | Matches FR1 literally and reads clearly |
| `["".join(p) for p in zip(g, g[1:])]` or `itertools.pairwise` | Rejected | Same result but less direct than the FR1 formula |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #459 | 2026-12-08 | Initial feature design |
