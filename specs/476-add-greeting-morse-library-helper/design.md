# Design: Add greeting_morse library helper

**Issue**: #476
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## Overview

`greeting_morse` is a pure encoding helper. It sits next to `greeting_rot47` in `src/nmg_sdlc_smoke/greet.py`. It builds the greeting once with `greet(name)`, splits it into words on whitespace runs, maps each character through a module-level code table, and joins codes with one space within a word and ` / ` between words. A character missing from the table raises `ValueError`. The helper adds no new module, import, or runtime dependency. It is exported from the package root and documented in the README Library section.

## Architecture

In `src/nmg_sdlc_smoke/greet.py`, add the table and function immediately after `greeting_rot47`, using the same two-blank-line spacing as its neighbours:

```python
_MORSE_CODES = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
    ".": ".-.-.-", ",": "--..--", "?": "..--..", "'": ".----.", "!": "-.-.--",
    "/": "-..-.", "(": "-.--.", ")": "-.--.-", "&": ".-...", ":": "---...",
    ";": "-.-.-.", "=": "-...-", "+": ".-.-.", "-": "-....-", "_": "..--.-",
    '"': ".-..-.", "$": "...-..-", "@": ".--.-.",
}


def greeting_morse(name: str) -> str:
    greeting = greet(name)
    try:
        return " / ".join(
            " ".join(
                _MORSE_CODES[char.upper() if char.isascii() else char]
                for char in word
            )
            for word in greeting.split()
        )
    except KeyError:
        raise ValueError(
            "greeting contains characters without Morse code"
        ) from None
```

- **Validation.** `greet(name)` runs first, so invalid names raise `ValueError("name must not be blank")` unchanged, before any encoding.
- **Case.** Only ASCII characters are upper-cased. Non-ASCII characters are looked up as-is, so `ı` and `ſ` (whose `.upper()` is ASCII `I` and `S`) never match and are rejected.
- **Words.** `str.split()` with no argument splits on whitespace runs and drops empty words, so `"Ada \t Lovelace"` yields the same words as `"Ada Lovelace"`.
- **Errors.** A `KeyError` from the table becomes `ValueError("greeting contains characters without Morse code")`, with the `KeyError` suppressed (`from None`).
- **Type.** The joins return a plain `str`.

In `src/nmg_sdlc_smoke/__init__.py`:

- add `from .greet import greeting_morse as greeting_morse` between the `greeting_md5` and `greeting_nfc` imports;
- add `"greeting_morse"` to `__all__` between `"greeting_md5"` and `"greeting_nfc"`;
- keep every existing import and `__all__` entry. `_MORSE_CODES` is not exported.

In the `README.md` `## Library` section:

- add `greeting_morse,` to the import list immediately after `greeting_md5,`;
- add the example line `greeting_morse("Ada")  # ".... . .-.. .-.. --- --..-- / .- -.. .-"` right after the `greeting_rot47("Ada")  # "w6==@[ p52"` example line;
- add this exact prose line immediately after the `greeting_rot47` prose line:

```markdown
`greeting_morse` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as International Morse code (for example `Ada` gives `.... . .-.. .-.. --- --..-- / .- -.. .-`): ASCII letters are matched case-insensitively, together with the digits `0`–`9` and the punctuation `. , ? ' ! / ( ) & : ; = + - _ " $ @`; codes within a word are separated by one space and words (runs of whitespace) by ` / `; any other character, including non-ASCII letters, raises `ValueError("greeting contains characters without Morse code")`, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
```

Tests: the five acceptance scenarios go in `tests/features/add_greeting_morse_library_helper.feature`. Their steps go in `tests/features/steps/test_greeting_morse_steps.py`.

## API / Interface Changes

| Interface | Input | Output / Error | Behavior |
|-----------|-------|----------------|----------|
| `nmg_sdlc_smoke.greeting_morse(name: str) -> str` | Valid non-blank string name | `str` of Morse codes. Unsupported characters raise `ValueError("greeting contains characters without Morse code")`. Invalid input raises `ValueError("name must not be blank")` | Table lookup over the full greeting; ASCII case-insensitive; one space between codes, ` / ` between words |

## Alternatives Considered

| Option | Decision | Reason |
|--------|----------|--------|
| Table lookup with ASCII-only upper-casing, `KeyError` → `ValueError` | Selected | Meets FR1–FR4 and rejects `ı`/`ſ` case-mapping leaks |
| `char.upper()` for every character | Rejected | `"ı".upper() == "I"` and `"ſ".upper() == "S"` would encode non-ASCII letters, contradicting FR2 |
| Skip or replace unsupported characters | Rejected | The issue requires rejection (FR4) |

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #476 | 2026-12-09 | Initial feature design |
