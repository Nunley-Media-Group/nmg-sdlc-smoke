# Design: Add greeting_cobol_case library helper

**Issue**: #456
**Date**: 2026-12-08
**Status**: Approved
**Author**: NMG

## Overview

The new helper goes right after `greeting_path_case` and builds on `greeting_snake_case`, like the other case helpers. For a valid name, that output is never empty, because it always starts with `hello`. It holds only `a`–`z`, `0`–`9`, and single interior `_` characters. Uppercasing it and replacing each `_` with `-` therefore gives the COBOL-CASE contract, with no leading, trailing, or repeated hyphens.

Validation comes from `greet(name)` through `greeting_snake_case`. The helper is exported from the package root and documented in the README Library section. It adds no new module, import, or runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add this function immediately after `greeting_path_case` and before `greeting_word_count`. Use the same two-blank-line spacing as the helpers around it:

```python
def greeting_cobol_case(name: str) -> str:
    return greeting_snake_case(name).upper().replace("_", "-")
```

- **Validation.** `greeting_snake_case` calls `greet(name)` first, through `greeting_slug`. Invalid names therefore raise its `ValueError("name must not be blank")` unchanged.
- **Normalization.** NFKD decomposition, combining-mark removal, lowercasing, `[^a-z0-9]+` collapsing, and edge trimming all come from `greeting_snake_case`. The output never contains `_`. Lowercasing it gives the `greeting_slug` result, and swapping `-` for `_` gives the `greeting_constant_case` result.

In `src/nmg_sdlc_smoke/__init__.py`:

- add `from .greet import greeting_cobol_case as greeting_cobol_case` in alphabetical position, between the `greeting_char_frequency` and `greeting_codepoints` imports;
- add `"greeting_cobol_case"` to `__all__` between `"greeting_char_frequency"` and `"greeting_codepoints"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:

- add `greeting_cobol_case,` to the import list immediately after `greeting_path_case,`;
- add the example `greeting_cobol_case("Ada Lovelace")  # "HELLO-ADA-LOVELACE"` immediately after the `greeting_path_case("Ada Lovelace")  # "hello/ada/lovelace"` example line;
- add this exact prose line on the line immediately after the `greeting_path_case` prose line:

```markdown
`greeting_cobol_case` returns the complete greeting (not the name alone) as a COBOL-CASE ASCII `str`: it joins the uppercased words of the `greeting_snake_case` result with `-`, so it inherits the same normalization (for example `Ada Lovelace` gives `HELLO-ADA-LOVELACE`, `Zoë` gives `HELLO-ZOE`, and `R2-D2` gives `HELLO-R2-D2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the four acceptance scenarios go in `tests/features/add_greeting_cobol_case_library_helper.feature`. Their steps go in `tests/features/steps/test_greeting_cobol_case_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_cobol_case(name: str) -> str` | Valid nonblank string name | ASCII COBOL-CASE `str`. Invalid input raises `ValueError("name must not be blank")` | `greeting_snake_case(name).upper().replace("_", "-")` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Uppercase `greeting_snake_case(name)` and replace `_` with `-` | Selected | One source for the normalization, and the same derivation style as `greeting_constant_case` and `greeting_path_case` |
| `greeting_slug(name).upper()` or `"-".join(...)` over `greeting_words` | Rejected | The first is equivalent but breaks the established snake_case derivation; the second skips the shared normalization |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #456 | 2026-12-08 | Initial feature design |
