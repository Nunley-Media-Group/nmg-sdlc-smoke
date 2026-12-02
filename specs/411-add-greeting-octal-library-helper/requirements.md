# Requirements: Add greeting_octal library helper

**Issue**: #411
**Date**: 2026-12-02
**Status**: Approved
**Author**: NMG

## User Story

**As a** caller of the Python greeting library
**I want** a public `greeting_octal(name)` helper that returns the completed greeting's UTF-8 bytes as octal digits
**So that** I can inspect the exact byte values of any greeting in octal without re-implementing the greeting or the formatting

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_octal` works on the complete greeting (not the name alone), including the `Hello, ` prefix. It encodes the greeting as UTF-8 and renders each byte as a 3-character, zero-padded octal value, joined by a single space: `" ".join(f"{b:03o}" for b in greet(name).encode("utf-8"))`. Non-ASCII characters therefore produce one octal value per UTF-8 byte. No Unicode normalization is applied.

The closest existing helpers are `greeting_binary`, `greeting_bytes`, and `greeting_punycode`. Each public helper has three parts: a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper renders the greeting as octal digits.

## Acceptance Criteria

### AC1: Render greetings as space-separated octal octets

**Given** the valid name `Ada`
**When** a caller invokes `greeting_octal("Ada")`
**Then** the result is the `str` `110 145 154 154 157 054 040 101 144 141`

### AC2: Render multi-byte UTF-8 characters as one octal value per byte

**Given** the valid names `Zoë` (precomposed U+00EB) and `李` (U+674E)
**When** a caller invokes `greeting_octal` with each name
**Then** `greeting_octal("Zoë")` ends with `132 157 303 253` and has 11 space-separated values
**And** `greeting_octal("李")` ends with `346 235 216` and has 10 space-separated values
**And** for each of `Ada`, `Zoë`, `李`, and `O'Brien`, every space-separated token is exactly 3 characters drawn from `0`–`7`, and `bytes(int(t, 8) for t in result.split(" ")).decode("utf-8")` equals `greet(name)`

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_octal` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_octal` and follows the README example
**Then** the import succeeds and the README example `greeting_octal("Hi")` gives `110 145 154 154 157 054 040 110 151`
**And** `"greeting_octal"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says that it returns the UTF-8 bytes of the complete greeting, including the `Hello, ` prefix, as space-separated, zero-padded 3-digit octal values in a `str`, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_octal(name: str) -> str` returning `" ".join(f"{b:03o}" for b in greet(name).encode("utf-8"))` | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_octal` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_octal` in the README Library section (import list, usage example, behavior sentence) | Should |

## Out of Scope

- A `nmg-smoke` CLI flag or option that prints the octal greeting
- Backslash-escape, `0o`-prefixed, contiguous, or configurable-separator variants
- A decoding helper, or encoding the name alone
- Changes to `greet` or any existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #411 | 2026-12-02 | Initial feature spec |
