# Design: Add greeting_snake_case library helper

**Issue**: #435
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Overview

The new helper sits next to `greeting_slug`, which already performs the required normalization with `-` as the separator. `greeting_slug` output contains only `a`–`z`, `0`–`9`, and single interior `-` characters, so replacing each `-` with `_` gives exactly the snake_case contract. Validation comes from `greet(name)` through `greeting_slug`. It is exported from the package root and documented in the README Library section. It adds no new module, import, or runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_slug` and before `greeting_word_count`, using the same two-blank-line spacing as the neighbouring helpers:

```python
def greeting_snake_case(name: str) -> str:
    return greeting_slug(name).replace("-", "_")
```

- **Validation.** `greeting_slug` calls `greet(name)` first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Normalization.** NFKD decomposition, combining-mark removal, lowercasing, `[^a-z0-9]+` collapsing, and edge trimming are all inherited from `greeting_slug`. Because the prefix `Hello` always survives, the result always starts with `hello` and never has a leading or trailing `_`.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_snake_case as greeting_snake_case` immediately after the `greeting_slug` import line;
- add `"greeting_snake_case"` to `__all__` immediately after `"greeting_slug"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_snake_case,` to the import list immediately after `greeting_slug,`;
- add the example `greeting_snake_case("Ada Lovelace")  # "hello_ada_lovelace"` immediately after the `greeting_slug("Ada Lovelace")  # "hello-ada-lovelace"` example line;
- add this exact prose line on the line immediately after the `greeting_slug` prose line:

```markdown
`greeting_snake_case` returns the complete greeting (not the name alone) as a lowercase ASCII snake_case `str`: it applies the same normalization as `greeting_slug` but uses `_` as the separator, so it applies Unicode NFKD normalization and drops combining marks (so `Zoë` gives `hello_zoe`), lowercases, replaces every run of characters other than `a`–`z` and `0`–`9` with a single `_`, and trims leading and trailing `_` (for example `Ada Lovelace` gives `hello_ada_lovelace`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_snake_case_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_snake_case_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_snake_case(name: str) -> str` | Valid nonblank string name | Lowercase ASCII snake_case `str`. Invalid input raises `ValueError("name must not be blank")` | `greeting_slug(name)` with every `-` replaced by `_` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Reuse `greeting_slug` and replace `-` with `_` | Selected | Single source of normalization; the slug alphabet makes the replacement exact |
| Duplicate the NFKD/regex pipeline with `_` | Rejected | Two copies of the same rules could drift apart |
| Keep Unicode letters via `str.lower` | Rejected | The issue requires the `greeting_slug` ASCII rules (`Zoë` gives `hello_zoe`) |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #435 | 2026-12-03 | Initial feature design |
