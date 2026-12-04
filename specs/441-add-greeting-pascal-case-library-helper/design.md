# Design: Add greeting_pascal_case library helper

**Issue**: #441
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Overview

The new helper sits next to `greeting_camel_case` and, like it, builds on `greeting_snake_case`. That output contains only `a`–`z`, `0`–`9` and single interior `_` characters, and it always starts with `hello`, so splitting on `_` gives non-empty parts. Uppercasing the first character of every part gives exactly the PascalCase contract. A digit's uppercase form is the digit itself, so `2pac` stays `2pac`. Validation comes from `greet(name)` through `greeting_snake_case`. The helper is exported from the package root and documented in the README Library section. It adds no new module, import, or runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_camel_case` and before `greeting_word_count`, with the same two-blank-line spacing as the helpers around it:

```python
def greeting_pascal_case(name: str) -> str:
    return "".join(
        part[0].upper() + part[1:] for part in greeting_snake_case(name).split("_")
    )
```

- **Validation.** `greeting_snake_case` calls `greet(name)` first (through `greeting_slug`), so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Normalization.** NFKD decomposition, combining-mark removal, lowercasing, `[^a-z0-9]+` collapsing, and edge trimming all come from `greeting_snake_case`. Its parts are never empty, so `part[0]` is safe.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_pascal_case as greeting_pascal_case` in alphabetical position among the `from .greet import` lines (after `greeting_octal`);
- add `"greeting_pascal_case"` to `__all__` in the matching alphabetical position (after `"greeting_octal"`);
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_pascal_case,` to the import list immediately after `greeting_camel_case,`;
- add the example `greeting_pascal_case("Ada Lovelace")  # "HelloAdaLovelace"` immediately after the `greeting_camel_case("Ada Lovelace")  # "helloAdaLovelace"` example line;
- add this exact prose line on the line immediately after the `greeting_camel_case` prose line:

```markdown
`greeting_pascal_case` returns the complete greeting (not the name alone) as an UpperCamelCase (PascalCase) ASCII `str`: it splits the `greeting_snake_case` result on `_`, uppercases the first character of every part, and joins the parts with no separator, so it inherits the same normalization (for example `Ada Lovelace` gives `HelloAdaLovelace`, `Zoë` gives `HelloZoe`, and `R2-D2` gives `HelloR2D2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_pascal_case_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_pascal_case_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_pascal_case(name: str) -> str` | Valid nonblank string name | Uppercase-first ASCII PascalCase `str`. Invalid input raises `ValueError("name must not be blank")` | Parts of `greeting_snake_case(name)` joined, each starting with its uppercased first character |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Build from `greeting_snake_case` parts | Selected | One source for the normalization; parts are never empty |
| Uppercase the first character of `greeting_camel_case(name)` | Rejected | Works, but couples two derived helpers; splitting snake_case parts states the rule directly |
| Use `str.capitalize()` / `str.title()` on parts | Rejected | `"2pac".title()` gives `2Pac`, which breaks the required `Hello2pac` |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #441 | 2026-12-03 | Initial feature design |
