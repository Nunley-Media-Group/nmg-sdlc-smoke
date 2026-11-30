# Requirements: Add greeting_unicode_names library helper

**Issue**: #399
**Date**: 2026-11-30
**Status**: Approved
**Author**: NMG

## User Story

**As a** caller of the Python greeting library
**I want** a public `greeting_unicode_names(name)` helper that returns the Unicode character name of each code point in the completed greeting
**So that** I can inspect exactly which characters a greeting contains without re-implementing the greeting or the name lookup

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_unicode_names` works on the complete greeting (not the name alone), including the `Hello, ` prefix. It returns a `list[str]` with one entry per code point, in order. Each entry is that code point's Unicode name from `unicodedata.name`. A code point with no Unicode name, such as a control character or an unassigned code point, becomes the placeholder `U+XXXX`: uppercase hexadecimal, zero-padded to at least four digits. The helper never raises for a valid name. No Unicode normalization is applied.

`greeting_codepoints` (one `ord` per character of the greeting) is the closest existing helper. Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper returns Unicode character names.

## Acceptance Criteria

### AC1: Return the Unicode name of every code point in the greeting

**Given** the valid names `Ada`, `Zoë` (precomposed U+00EB), `李雷` (U+674E U+96F7), and `"\U0001F600"` (U+1F600 GRINNING FACE)
**When** a caller invokes `greeting_unicode_names` with each name
**Then** each result is a `list` of `str` whose first seven entries are `LATIN CAPITAL LETTER H`, `LATIN SMALL LETTER E`, `LATIN SMALL LETTER L`, `LATIN SMALL LETTER L`, `LATIN SMALL LETTER O`, `COMMA`, and `SPACE`
**And** the remaining entries are `LATIN CAPITAL LETTER A`, `LATIN SMALL LETTER D`, `LATIN SMALL LETTER A` for `Ada`; `LATIN CAPITAL LETTER Z`, `LATIN SMALL LETTER O`, `LATIN SMALL LETTER E WITH DIAERESIS` for `Zoë`; `CJK UNIFIED IDEOGRAPH-674E`, `CJK UNIFIED IDEOGRAPH-96F7` for `李雷`; and `GRINNING FACE` for `"\U0001F600"`
**And** `len(result) == len(greet(name))` for each name

### AC2: Apply no normalization

**Given** `"Zoë"` spelled decomposed (`e` + U+0308 COMBINING DIAERESIS)
**When** a caller invokes `greeting_unicode_names` with it
**Then** the last two entries are `LATIN SMALL LETTER E` and `COMBINING DIAERESIS`, and the result has 11 entries, while the precomposed spelling has 10

### AC3: Use a placeholder for code points without a name

**Given** the valid names `"A\x01B"` and `"A\u0378"` (U+0378 is unassigned)
**When** a caller invokes `greeting_unicode_names` with each one
**Then** neither call raises
**And** for `"A\x01B"` the entry at zero-based index 8 is `U+0001`, with `LATIN CAPITAL LETTER A` at index 7 and `LATIN CAPITAL LETTER B` at index 9
**And** for `"A\u0378"` the last entry is `U+0378`

### AC4: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_unicode_names` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC5: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_unicode_names` and follows the README example
**Then** the import succeeds and the README example `greeting_unicode_names("Ada")[-1]` gives `'LATIN SMALL LETTER A'`
**And** `"greeting_unicode_names"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says that it returns one Unicode character name per code point of the complete greeting, including the `Hello, ` prefix, uses a `U+XXXX` placeholder for unnamed code points, applies no normalization, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_unicode_names(name: str) -> list[str]`, returning `unicodedata.name(ch)` for each code point of `greet(name)`, in order | Must |
| FR2 | Return `f"U+{ord(ch):04X}"` for any code point without a Unicode name instead of raising | Must |
| FR3 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR4 | Re-export `greeting_unicode_names` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR5 | Document `greeting_unicode_names` in the README Library section (import list, usage example, behavior sentence), following `greeting_codepoints` | Should |

## Out of Scope

- A `nmg-smoke` CLI flag or option that prints character names
- Lookup from names back to characters, or name aliases and abbreviations
- Unicode normalization before the lookup
- Changes to `greet`, `greeting_codepoints`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #399 | 2026-11-30 | Initial feature spec |
