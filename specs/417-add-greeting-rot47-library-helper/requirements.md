# Requirements: Add greeting_rot47 library helper

**Issue**: #417
**Date**: 2026-12-02
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_rot47(name)` helper that returns the ROT47 encoding of the greeting
**So that** I can obtain an obfuscated form of the greeting that also rotates punctuation and digits, not only letters

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_rot13(name)` rotates only ASCII letters. ROT47 rotates every character from `!` (U+0021, code point 33) through `~` (U+007E, code point 126) by 47 positions within that 94-character range, so letters, digits, and punctuation all change. Every other character, including the space and all non-ASCII characters, is unchanged. Applying ROT47 twice returns the original text.

`greeting_rot47` works on the complete greeting (not the name alone), including the `Hello, ` prefix. Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No ROT47 helper exists.

## Acceptance Criteria

### AC1: ROT47-encode an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_rot47` with `Ada` and with `R2-D2`
**Then** `greeting_rot47("Ada")` is the `str` `w6==@[ p52`
**And** `greeting_rot47("R2-D2")` is the `str` `w6==@[ #a\sa`

### AC2: Leave spaces and non-ASCII characters unchanged

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_rot47("Zoë")`
**Then** it returns exactly `w6==@[ +@ë`, with the space and `ë` unchanged

### AC3: Applying ROT47 again restores the greeting

**Given** the names `Ada`, `R2-D2`, `Zoë`, and `Mary Ann`
**When** the ROT47 transform is applied to `greeting_rot47(name)`
**Then** the result equals `greet(name)` for each name

### AC4: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_rot47` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC5: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_rot47` and follows the README example
**Then** the import succeeds and the README example `greeting_rot47("Ada")` gives `w6==@[ p52`
**And** `"greeting_rot47"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says it applies ROT47 to the complete greeting, rotating characters `!` through `~` by 47 places, leaving every other character unchanged, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_rot47(name: str) -> str` returning `greet(name)` with each character of code point 33–126 replaced by `chr(33 + (ord(c) - 33 + 47) % 94)` and every other character unchanged | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_rot47` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_rot47` in the README Library section (import list, usage example, behavior sentence) | Should |

## Out of Scope

- A ROT47 decoding helper or arbitrary rotation amounts
- A `nmg-smoke` CLI flag or option for ROT47 output
- Changes to `greet`, `greeting_rot13`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #417 | 2026-12-02 | Initial feature spec |
