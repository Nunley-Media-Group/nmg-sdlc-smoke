# Design: Add greeting_nato library helper

**Issue**: #479
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## Overview

`greeting_nato` is a pure spelling helper. It sits next to `greeting_morse` in `src/nmg_sdlc_smoke/greet.py`. It builds the greeting once with `greet(name)`, walks its characters, skips non-letters, rejects non-ASCII letters, and maps each ASCII letter (upper-cased) through a module-level code-word table, joining the words with one space. The helper adds no new module, import, or runtime dependency. It is exported from the package root and documented in the README Library section.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the table and function immediately after `greeting_morse` (before `greeting_url_encoded`), using the same two-blank-line spacing as its neighbours:

```python
_NATO_CODE_WORDS = {
    "A": "Alfa", "B": "Bravo", "C": "Charlie", "D": "Delta", "E": "Echo",
    "F": "Foxtrot", "G": "Golf", "H": "Hotel", "I": "India", "J": "Juliett",
    "K": "Kilo", "L": "Lima", "M": "Mike", "N": "November", "O": "Oscar",
    "P": "Papa", "Q": "Quebec", "R": "Romeo", "S": "Sierra", "T": "Tango",
    "U": "Uniform", "V": "Victor", "W": "Whiskey", "X": "X-ray",
    "Y": "Yankee", "Z": "Zulu",
}


def greeting_nato(name: str) -> str:
    words = []
    for char in greet(name):
        if not char.isalpha():
            continue
        if not char.isascii():
            raise ValueError("greeting contains letters without NATO code words")
        words.append(_NATO_CODE_WORDS[char.upper()])
    return " ".join(words)
```

- **Validation.** `greet(name)` runs first, so invalid names raise `ValueError("name must not be blank")` unchanged, before any spelling.
- **Skipping.** Characters where `isalpha()` is false (whitespace, `,`, `'`, digits, emoji) are dropped.
- **Rejection.** Letters are checked with `isascii()` before upper-casing, so `ë`, `ı`, and `ſ` (whose `.upper()` would be ASCII `I`/`S` for the latter two) raise rather than map.
- **Type.** `" ".join` returns a plain `str`.

In `src/nmg_sdlc_smoke/__init__.py`:

- add `from .greet import greeting_nato as greeting_nato` between the `greeting_morse` and `greeting_nfc` imports;
- add `"greeting_nato"` to `__all__` between `"greeting_morse"` and `"greeting_nfc"`;
- keep every existing import and `__all__` entry. `_NATO_CODE_WORDS` is not exported.

In the `README.md` `## Library` section:

- add `greeting_nato,` to the import list immediately after `greeting_morse,`;
- add the example line `greeting_nato("Ada")  # "Hotel Echo Lima Lima Oscar Alfa Delta Alfa"` right after the `greeting_morse("Ada")` example line;
- add this exact prose line immediately after the `greeting_morse` prose line:

```markdown
`greeting_nato` spells the complete greeting (not the name alone), including the `Hello, ` prefix, with NATO phonetic alphabet code words (for example `Ada` gives `Hotel Echo Lima Lima Oscar Alfa Delta Alfa`): ASCII letters are matched case-insensitively using the ICAO spellings, including `Alfa`, `Juliett`, and `X-ray`; code words are separated by one space; characters that are not letters, such as whitespace, punctuation, digits, and emoji, are skipped; any non-ASCII letter raises `ValueError("greeting contains letters without NATO code words")`, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the five acceptance scenarios go in `tests/features/add_greeting_nato_library_helper.feature`. Their steps go in `tests/features/steps/test_greeting_nato_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_nato(name: str) -> str` | Valid non-blank string name | `str` of space-separated NATO code words. Non-ASCII letters raise `ValueError("greeting contains letters without NATO code words")`. Invalid input raises `ValueError("name must not be blank")` | Table lookup over the letters of the full greeting; ASCII case-insensitive; non-letters skipped |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| `isalpha` skip, `isascii` reject, upper-case table lookup | Selected | Meets FR1–FR4 and blocks `ı`/`ſ` case-mapping leaks |
| `char.upper()` lookup with `KeyError` skip | Rejected | Would spell `ı` as `India` and `ſ` as `Sierra`, contradicting FR3 |
| Spell digits as `Zero`–`Nine` | Rejected | Out of scope; the issue skips non-letters |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #479 | 2026-12-09 | Initial feature design |
