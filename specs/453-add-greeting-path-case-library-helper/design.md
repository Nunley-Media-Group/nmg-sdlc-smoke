# Design: Add greeting_path_case library helper

**Issue**: #453
**Date**: 2026-12-07
**Status**: Approved
**Author**: NMG

## Overview

The new helper goes right after `greeting_dot_case` and builds on `greeting_snake_case`, like the other case helpers. For a valid name, that output is never empty, because it always starts with `hello`. It holds only `a`–`z`, `0`–`9`, and single interior `_` characters. Replacing each `_` with `/` therefore gives the path/case contract, with no leading, trailing, or repeated slashes.

Validation comes from `greet(name)` through `greeting_snake_case`. The helper is exported from the package root and documented in the README Library section. It returns a plain `str`: no `pathlib` object and no filesystem access. It adds no new module, import, or runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add this function immediately after `greeting_dot_case` and before `greeting_word_count`. Use the same two-blank-line spacing as the helpers around it:

```python
def greeting_path_case(name: str) -> str:
    return greeting_snake_case(name).replace("_", "/")
```

- **Validation.** `greeting_snake_case` calls `greet(name)` first, through `greeting_slug`. Invalid names therefore raise its `ValueError("name must not be blank")` unchanged.
- **Normalization.** NFKD decomposition, combining-mark removal, lowercasing, `[^a-z0-9]+` collapsing (which includes any `/` in the name), and edge trimming all come from `greeting_snake_case`. The output never contains `_`, `.`, or `-`. Swapping `/` back for `_` gives the snake_case result, and swapping `/` for `.` gives the `greeting_dot_case` result.

In `src/nmg_sdlc_smoke/__init__.py`:

- add `from .greet import greeting_path_case as greeting_path_case` in alphabetical position, between the `greeting_pascal_case` and `greeting_punctuation_count` imports;
- add `"greeting_path_case"` to `__all__` between `"greeting_pascal_case"` and `"greeting_punctuation_count"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:

- add `greeting_path_case,` to the import list immediately after `greeting_dot_case,`;
- add the example `greeting_path_case("Ada Lovelace")  # "hello/ada/lovelace"` immediately after the `greeting_dot_case("Ada Lovelace")  # "hello.ada.lovelace"` example line;
- add this exact prose line on the line immediately after the `greeting_dot_case` prose line:

```markdown
`greeting_path_case` returns the complete greeting (not the name alone) as a path/case ASCII `str`: it joins the words of the `greeting_snake_case` result with `/`, so it inherits the same normalization (for example `Ada Lovelace` gives `hello/ada/lovelace`, `Zoë` gives `hello/zoe`, and `R2-D2` gives `hello/r2/d2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_path_case_library_helper.feature`. Their steps go in `tests/features/steps/test_greeting_path_case_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_path_case(name: str) -> str` | Valid nonblank string name | ASCII path/case `str`. Invalid input raises `ValueError("name must not be blank")` | `greeting_snake_case(name).replace("_", "/")` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Replace `_` with `/` in `greeting_snake_case(name)` | Selected | One source for the normalization, and the same derivation style as `greeting_dot_case` |
| `"/".join(greeting_words(...))` or `pathlib.PurePosixPath` | Rejected | Would skip the shared normalization, or return a non-`str` object whose behavior depends on the platform |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #453 | 2026-12-07 | Initial feature design |
