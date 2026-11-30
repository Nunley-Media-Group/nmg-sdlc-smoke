# Requirements: Add greeting_utf32_length library helper

**Issue**: #396
**Date**: 2026-11-30
**Status**: Approved
**Author**: NMG

## User Story

**As a** caller of the Python greeting library
**I want** a public `greeting_utf32_length(name)` helper that returns the number of UTF-32 code units in the completed greeting
**So that** I can get the greeting's fixed-width code-unit size without re-implementing the greeting or the encoding

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_utf32_length` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-32 without a byte-order mark and returns the number of 4-byte code units as an `int`. Every code point, including characters outside the Basic Multilingual Plane, counts as exactly one unit. No Unicode normalization is applied.

`greeting_utf16_length` (UTF-16 code units) and `greeting_utf8_length` (UTF-8 bytes) are the existing encoded-length helpers. Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper returns the UTF-32 code-unit length.

## Acceptance Criteria

### AC1: Return the UTF-32 code-unit length of the greeting

**Given** the valid names `Ada`, `Zoë` (precomposed U+00EB), `李雷` (U+674E U+96F7), `"Ada \U0001F600"`, and `"\U0001F600"` (U+1F600 GRINNING FACE)
**When** a caller invokes `greeting_utf32_length` with each name
**Then** they return `10`, `10`, `9`, `12`, and `8` respectively
**And** `type(result) is int` for each result
**And** each result equals `len(greet(name).encode("utf-32-le")) // 4`

### AC2: Count supplementary characters as one unit and apply no normalization

**Given** the valid names `"\U0001F600"` and `"Zoë"` spelled decomposed (`e` + U+0308 COMBINING DIAERESIS)
**When** a caller invokes `greeting_utf32_length` with each one
**Then** `"\U0001F600"` returns `8`, which differs from `greeting_utf16_length("\U0001F600")` (`9`)
**And** decomposed `"Zoë"` returns `11`, which differs from the precomposed result `10`

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_utf32_length` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_utf32_length` and follows the README example
**Then** the import succeeds and the README example `greeting_utf32_length("Ada")` gives `10`
**And** `"greeting_utf32_length"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says that it returns the UTF-32 code-unit count of the complete greeting, including the `Hello, ` prefix, with no byte-order mark and without normalization, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_utf32_length(name: str) -> int`, returning `len(greet(name).encode("utf-32-le")) // 4` | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_utf32_length` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_utf32_length` in the README Library section (import list, usage example, behavior sentence), following `greeting_utf8_length` | Should |

## Out of Scope

- A `nmg-smoke` CLI flag or option that exposes the code-unit length
- Byte counts (rather than code units) for UTF-32, a byte-order mark, or a configurable encoding
- Unicode normalization before encoding
- Changes to `greet`, `greeting_length`, `greeting_utf8_length`, `greeting_utf16_length`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #396 | 2026-11-30 | Initial feature spec |
