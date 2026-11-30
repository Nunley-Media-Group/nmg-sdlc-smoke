# Requirements: Add greeting_utf8_length library helper

**Issue**: #393
**Date**: 2026-11-29
**Status**: Approved
**Author**: NMG

## User Story

**As a** caller of the Python greeting library
**I want** a public `greeting_utf8_length(name)` helper that returns the number of UTF-8 bytes in the completed greeting
**So that** I can get the encoded byte size of the greeting without re-implementing the greeting or the encoding

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_utf8_length` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns the byte count as an `int`. Characters outside ASCII count as their multi-byte UTF-8 width. No Unicode normalization is applied.

`greeting_length` (character count) and `greeting_utf16_length` (UTF-16 code units) are the existing length helpers. Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper returns the UTF-8 byte length.

## Acceptance Criteria

### AC1: Return the UTF-8 byte length of the greeting

**Given** the valid names `Ada`, `Zoë` (precomposed U+00EB), `李雷` (U+674E U+96F7), `"Ada \U0001F600"`, and `"\U0001F600"` (U+1F600 GRINNING FACE)
**When** a caller invokes `greeting_utf8_length` with each name
**Then** they return `10`, `11`, `13`, `15`, and `11` respectively
**And** `type(result) is int` for each result
**And** each result equals `len(greet(name).encode("utf-8"))`

### AC2: Apply no Unicode normalization

**Given** the valid name `"Zoë"` spelled decomposed (`e` + U+0308 COMBINING DIAERESIS)
**When** a caller invokes `greeting_utf8_length` with it
**Then** it returns `12`, which differs from the precomposed result `11`

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_utf8_length` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_utf8_length` and follows the README example
**Then** the import succeeds and the README example `greeting_utf8_length("Ada")` gives `10`
**And** `"greeting_utf8_length"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says that it returns the UTF-8 byte count of the complete greeting, including the `Hello, ` prefix, without normalization, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_utf8_length(name: str) -> int`, returning `len(greet(name).encode("utf-8"))` | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_utf8_length` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_utf8_length` in the README Library section (import list, usage example, behavior sentence), following `greeting_utf16_length` | Should |

## Out of Scope

- A `nmg-smoke` CLI flag or option that exposes the byte length
- Byte lengths in other encodings (UTF-32, Latin-1) or a configurable encoding
- Unicode normalization before encoding
- Changes to `greet`, `greeting_length`, `greeting_bytes`, `greeting_utf16_length`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #393 | 2026-11-29 | Initial feature spec |
