# Design: Add greeting_shell_quoted library helper

**Issue**: #402
**Date**: 2026-11-30
**Status**: Approved
**Author**: NMG

## Overview

The new helper follows `greeting_json`. It calls `greet(name)`, which validates the name, then quotes the completed greeting with the standard-library `shlex.quote`. It is exported from the package root and documented in the README Library section. It needs one new standard-library import, no new module, and no runtime dependency.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`:

- add `import shlex` to the import block, between `import re` and `import string`, to keep the alphabetical order;
- add the following immediately after `greeting_json` and before the next helper, matching the two-blank-line spacing of the neighbouring helpers:

```python
def greeting_shell_quoted(name: str) -> str:
    return shlex.quote(greet(name))
```

- **Validation.** `greet(name)` runs first, so invalid names propagate its `ValueError("name must not be blank")` unchanged.
- **Quoting.** `shlex.quote` leaves a string unquoted only when it contains nothing but safe characters. Every greeting contains `,` and a space, so the result is always `'…'`. Each embedded `'` becomes `'"'"'`, and every other character, including `$`, `;`, backticks, and non-ASCII, is unchanged.
- **Round trip.** `shlex.split(greeting_shell_quoted(name)) == [greet(name)]` for every valid name.

In `src/nmg_sdlc_smoke/__init__.py`:
- add `from .greet import greeting_shell_quoted as greeting_shell_quoted` immediately after the `greeting_shake_256` import line and before the `greeting_shortest_word` import line;
- add `"greeting_shell_quoted"` to `__all__` immediately after `"greeting_shake_256"`;
- keep every existing import and `__all__` entry.

In the `README.md` `## Library` section:
- add `greeting_shell_quoted,` to the import list immediately after `greeting_shake_256,`;
- add the example `greeting_shell_quoted("Ada")  # "'Hello, Ada'"` immediately after the `greeting_json("Ada")` example line;
- add this exact prose line on the line immediately after the `greeting_json` prose line:

```markdown
`greeting_shell_quoted` returns `shlex.quote` of the complete greeting (not the name alone), including the `Hello, ` prefix, so the result is always wrapped in single quotes, each embedded `'` becomes `'"'"'`, and shell metacharacters such as `$`, `;`, and backticks stay literal (for example `Ada` gives `'Hello, Ada'`); splitting it with `shlex.split` returns the greeting as one argument, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: four acceptance scenarios go in `tests/features/add_greeting_shell_quoted_library_helper.feature`, with their steps in `tests/features/steps/test_greeting_shell_quoted_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_shell_quoted(name: str) -> str` | Valid nonblank string name | `str`. Invalid input raises `ValueError("name must not be blank")` | `shlex.quote(greet(name))`; `"Ada"` gives `'Hello, Ada'` |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `shlex.quote(greet(name))` | Selected | Standard library, one line, POSIX-correct |
| Hand-written single-quote wrapping | Rejected | Duplicates `shlex.quote` and risks escaping mistakes |
| Double-quote wrapping with backslash escapes | Rejected | `$` and backticks would still expand inside double quotes |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #402 | 2026-11-30 | Initial feature design |
