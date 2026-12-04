# Design: Add greeting_constant_case library helper

**Issue**: #444
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## Overview

The new helper sits next to `greeting_pascal_case` and, like the other case helpers, builds on `greeting_snake_case`. That output contains only `a`–`z`, `0`–`9` and single interior `_` characters. Uppercasing it gives exactly the CONSTANT_CASE contract: digits and `_` are unchanged by `str.upper()`, so `2pac` becomes `2PAC`. Validation comes from `greet(name)` through `greeting_snake_case`. The helper is exported from the package root and documented in the README Library section. It adds no new module, import, or runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the following immediately after `greeting_pascal_case` and before `greeting_word_count`, with the same two-blank-line spacing as the helpers around it:

```python
def greeting_constant_case(name: str) -> str:
    return greeting_snake_case(name).upper()
```

- **Validation.** `greeting_snake_case` calls `greet(name)` first (through `greeting_slug`), so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Normalization.** NFKD decomposition, combining-mark removal, lowercasing, `[^a-z0-9]+` collapsing, and edge trimming all come from `greeting_snake_case`. Its output is pure ASCII, so `str.upper()` touches only `a`–`z`.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_constant_case as greeting_constant_case` in alphabetical position between the `greeting_consonant_count` and `greeting_crc32` imports;
- add `"greeting_constant_case"` to `__all__` between `"greeting_consonant_count"` and `"greeting_crc32"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_constant_case,` to the import list immediately after `greeting_pascal_case,`;
- add the example `greeting_constant_case("Ada Lovelace")  # "HELLO_ADA_LOVELACE"` immediately after the `greeting_pascal_case("Ada Lovelace")  # "HelloAdaLovelace"` example line;
- add this exact prose line on the line immediately after the `greeting_pascal_case` prose line:

```markdown
`greeting_constant_case` returns the complete greeting (not the name alone) as a CONSTANT_CASE (SCREAMING_SNAKE_CASE) ASCII `str`: it uppercases the `greeting_snake_case` result, so it inherits the same normalization (for example `Ada Lovelace` gives `HELLO_ADA_LOVELACE`, `Zoë` gives `HELLO_ZOE`, and `R2-D2` gives `HELLO_R2_D2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_constant_case_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_constant_case_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_constant_case(name: str) -> str` | Valid nonblank string name | Uppercase ASCII CONSTANT_CASE `str`. Invalid input raises `ValueError("name must not be blank")` | `greeting_snake_case(name).upper()` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Uppercase `greeting_snake_case(name)` | Selected | One source for the normalization; ASCII-only input makes `upper()` exact |
| Re-derive from `greeting_slug(name)` with `-`→`_` and upper | Rejected | Duplicates `greeting_snake_case` |
| Split `greeting_pascal_case` on capitals | Rejected | Loses digit boundaries such as `R2_D2` |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #444 | 2026-12-03 | Initial feature design |
