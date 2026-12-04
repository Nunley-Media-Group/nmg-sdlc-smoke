# Design: Add greeting_camel_case library helper

**Issue**: #438
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Overview

The new helper sits next to `greeting_snake_case`, which already produces the normalized parts. `greeting_snake_case` output contains only `a`–`z`, `0`–`9` and single interior `_` characters, and it always starts with `hello`. Splitting on `_` therefore gives non-empty parts. Uppercasing the first character of each later part gives exactly the lowerCamelCase contract. A digit's uppercase form is the digit itself, so `2pac` stays `2pac`. Validation comes from `greet(name)` through `greeting_snake_case`. The helper is exported from the package root and documented in the README Library section. It adds no new module, import, or runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_snake_case` and before `greeting_word_count`, with the same two-blank-line spacing as the helpers around it:

```python
def greeting_camel_case(name: str) -> str:
    first, *rest = greeting_snake_case(name).split("_")
    return first + "".join(part[0].upper() + part[1:] for part in rest)
```

- **Validation.** `greeting_snake_case` calls `greet(name)` first (through `greeting_slug`), so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Normalization.** NFKD decomposition, combining-mark removal, lowercasing, `[^a-z0-9]+` collapsing, and edge trimming all come from `greeting_snake_case`. Its parts are never empty, so `part[0]` is safe.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_camel_case as greeting_camel_case` immediately after the `greeting_snake_case` import line;
- add `"greeting_camel_case"` to `__all__` immediately after `"greeting_snake_case"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_camel_case,` to the import list immediately after `greeting_snake_case,`;
- add the example `greeting_camel_case("Ada Lovelace")  # "helloAdaLovelace"` immediately after the `greeting_snake_case("Ada Lovelace")  # "hello_ada_lovelace"` example line;
- add this exact prose line on the line immediately after the `greeting_snake_case` prose line:

```markdown
`greeting_camel_case` returns the complete greeting (not the name alone) as a lowerCamelCase ASCII `str`: it splits the `greeting_snake_case` result on `_`, keeps the first part, uppercases the first character of each later part, and joins the parts with no separator, so it inherits the same normalization (for example `Ada Lovelace` gives `helloAdaLovelace`, `Zoë` gives `helloZoe`, and `R2-D2` gives `helloR2D2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_camel_case_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_camel_case_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_camel_case(name: str) -> str` | Valid nonblank string name | Lowercase-first ASCII camelCase `str`. Invalid input raises `ValueError("name must not be blank")` | Parts of `greeting_snake_case(name)` joined, with every part after the first starting with its uppercased first character |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Build from `greeting_snake_case` parts | Selected | One source for the normalization; parts are never empty |
| Use `str.capitalize()` / `str.title()` on parts | Rejected | `"2pac".title()` gives `2Pac`, which breaks the required `hello2pac`; uppercasing only the first character is explicit and exact |
| Duplicate the NFKD/regex pipeline | Rejected | Two copies of the same rules could drift apart |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #438 | 2026-12-03 | Initial feature design |
