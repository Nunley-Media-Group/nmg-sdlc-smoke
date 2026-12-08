# Design: Add greeting_train_case library helper

**Issue**: #447
**Date**: 2026-12-07
**Status**: Approved
**Author**: NMG

## Overview

The new helper sits next to `greeting_constant_case` and, like the other case helpers, builds on `greeting_snake_case`. That output is never empty for a valid name, because it always starts with `hello`. It contains only `a`–`z`, `0`–`9` and single interior `_` characters, so every `_`-separated part is non-empty. Uppercasing each part's first character and joining with `-` gives the Train-Case contract. A part that starts with a digit is unchanged by `str.upper()`, so `2pac` stays `2pac`. Validation comes from `greet(name)` through `greeting_snake_case`. The helper is exported from the package root and documented in the README Library section. It adds no new module, import, or runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_constant_case` and before `greeting_word_count`, with the same two-blank-line spacing as the helpers around it:

```python
def greeting_train_case(name: str) -> str:
    return "-".join(
        part[0].upper() + part[1:] for part in greeting_snake_case(name).split("_")
    )
```

- **Validation.** `greeting_snake_case` calls `greet(name)` first (through `greeting_slug`), so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Normalization.** NFKD decomposition, combining-mark removal, lowercasing, `[^a-z0-9]+` collapsing, and edge trimming all come from `greeting_snake_case`. Per-part capitalization matches `greeting_pascal_case`, so removing the hyphens gives the PascalCase result, and lowercasing gives the `greeting_slug` result.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_train_case as greeting_train_case` in alphabetical position between the `greeting_titlecase` and `greeting_unicode_names` imports;
- add `"greeting_train_case"` to `__all__` between `"greeting_titlecase"` and `"greeting_unicode_names"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_train_case,` to the import list immediately after `greeting_constant_case,`;
- add the example `greeting_train_case("Ada Lovelace")  # "Hello-Ada-Lovelace"` immediately after the `greeting_constant_case("Ada Lovelace")  # "HELLO_ADA_LOVELACE"` example line;
- add this exact prose line on the line immediately after the `greeting_constant_case` prose line:

```markdown
`greeting_train_case` returns the complete greeting (not the name alone) as a Train-Case ASCII `str`: it capitalizes the first character of each word of the `greeting_snake_case` result and joins the words with hyphens, so it inherits the same normalization (for example `Ada Lovelace` gives `Hello-Ada-Lovelace`, `Zoë` gives `Hello-Zoe`, and `R2-D2` gives `Hello-R2-D2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_train_case_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_train_case_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_train_case(name: str) -> str` | Valid nonblank string name | ASCII Train-Case `str`. Invalid input raises `ValueError("name must not be blank")` | `"-".join(part[0].upper() + part[1:] for part in greeting_snake_case(name).split("_"))` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Capitalize each part of `greeting_snake_case(name)` and join with `-` | Selected | One source for the normalization; same per-part rule as `greeting_pascal_case` |
| `greeting_slug(name).title()` | Rejected | `str.title()` capitalizes after digits (`2pac` → `2Pac`, `r2` → `R2`, `d2` → `D2`), which breaks the PascalCase invariant |
| Split `greeting_pascal_case` on capitals | Rejected | Loses digit-led boundaries such as `2pac` |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #447 | 2026-12-07 | Initial feature design |
