# Design: Add greeting_reversed_words library helper

**Issue**: #414
**Date**: 2026-12-02
**Status**: Approved
**Author**: NMG

## Overview

The new helper sits next to `greeting_reversed`. It calls `greet(name)`, which validates the name, splits the completed greeting with `str.split()`, reverses the word list, and joins it with single spaces. It is exported from the package root and documented in the README Library section. It needs no new import, no new module, and no runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_reversed` and before `greeting_slug`, using the same two-blank-line spacing as the neighbouring helpers:

```python
def greeting_reversed_words(name: str) -> str:
    return " ".join(reversed(greet(name).split()))
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Splitting.** `str.split()` with no argument splits on runs of Unicode whitespace and drops empty strings, exactly as `greeting_words` does, so `"Ada  \t Lovelace"` yields three words and the result `Lovelace Ada Hello,`.
- **Joining.** Words are joined by one ASCII space, with no leading or trailing whitespace. Characters inside each word, including the comma in `Hello,` and non-ASCII characters, keep their order.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_reversed_words as greeting_reversed_words` immediately after the `greeting_reversed` import line and before the `greeting_rot13` import line;
- add `"greeting_reversed_words"` to `__all__` immediately after `"greeting_reversed"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_reversed_words,` to the import list immediately after `greeting_reversed,`;
- add the example `greeting_reversed_words("Mary Ann")  # "Ann Mary Hello,"` immediately after the `greeting_reversed("Ada")` example line;
- add this exact prose line on the line immediately after the `greeting_reversed` prose line:

```markdown
`greeting_reversed_words` splits the complete greeting (not the name alone), including the `Hello,` word, on runs of whitespace and returns its words in reverse order joined by single spaces in a `str` (for example `Mary Ann` gives `Ann Mary Hello,`); characters inside each word keep their order, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_reversed_words_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_reversed_words_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_reversed_words(name: str) -> str` | Valid nonblank string name | Word-reversed greeting as `str`. Invalid input raises `ValueError("name must not be blank")` | `" ".join(reversed(greet(name).split()))` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `str.split()` then reverse and single-space join | Selected | One line, matches `greeting_words` splitting, no dependency |
| Preserve original whitespace runs (`re.split(r"(\s+)")`) | Rejected | Out of scope |
| Return a list of words | Rejected | Out of scope; `greeting_words` already returns a list |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #414 | 2026-12-02 | Initial feature design |
