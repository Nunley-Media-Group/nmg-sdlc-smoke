# Design: Add greeting_sorted_chars library helper

**Issue**: #473
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## Overview

`greeting_sorted_chars` is a pure, character-level helper. It sits next to `greeting_codepoint_sum` in `src/nmg_sdlc_smoke/greet.py`. It builds the greeting once with `greet(name)`, sorts its characters with the built-in `sorted()`, which compares single-character strings by code point, and joins them back into a `str`. Validation comes unchanged from `greet`. The helper adds no new module, import, or runtime dependency. It is exported from the package root and documented in the README Library section.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add this function immediately after `greeting_codepoint_sum`, using the same single-blank-line spacing as its neighbours:

```python
def greeting_sorted_chars(name: str) -> str:
    return "".join(sorted(greet(name)))
```

- **Validation.** `greet(name)` runs first, so invalid names raise `ValueError("name must not be blank")` unchanged.
- **Order.** `sorted()` on a `str` compares characters by code point. Duplicates are kept, there is no case folding, and there is no normalization. The precomposed `ë` (U+00EB) and the combining diaeresis (U+0308) both sort after every ASCII character.
- **Type.** `"".join` returns a plain `str`.

In `src/nmg_sdlc_smoke/__init__.py`:

- add `from .greet import greeting_sorted_chars as greeting_sorted_chars` between the `greeting_snake_case` and `greeting_space_count` imports;
- add `"greeting_sorted_chars"` to `__all__` between `"greeting_snake_case"` and `"greeting_space_count"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:

- add `greeting_sorted_chars,` to the import list immediately after `greeting_snake_case,`;
- add the example line `greeting_sorted_chars("Ada")  # " ,AHadello"` right after the `greeting_codepoint_sum("Ada")  # 838` example line;
- add this exact prose line, as its own paragraph, right after the `greeting_codepoint_sum` prose line:

```markdown
`greeting_sorted_chars` returns the characters of the complete greeting (not the name alone), including the `Hello, ` prefix, sorted in ascending Unicode code-point order as a `str` with duplicates kept (for example `Ada` gives ` ,AHadello`), so spaces and punctuation sort before uppercase letters, which sort before lowercase letters; no case folding or Unicode normalization is applied, so a combining mark sorts as its own code point, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the five acceptance scenarios go in `tests/features/add_greeting_sorted_chars_library_helper.feature`. Their steps go in `tests/features/steps/test_greeting_sorted_chars_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_sorted_chars(name: str) -> str` | Valid non-blank string name | `str` of the greeting's characters in ascending code-point order. Invalid input raises `ValueError("name must not be blank")` | Code-point sort over the full greeting; duplicates kept; no case folding or normalization |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `"".join(sorted(greet(name)))` | Selected | Plain code-point order matches FR1 and FR2 and the issue's expected values |
| Sort with `key=str.casefold` or after NFC normalization | Rejected | Contradicts FR2; out of scope for #473 |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #473 | 2026-12-09 | Initial feature design |
