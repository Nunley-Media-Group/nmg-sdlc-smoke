# Requirements: Add greeting_punycode library helper

**Issue**: #405
**Date**: 2026-12-01
**Status**: Approved
**Author**: NMG

## User Story

**As a** caller of the Python greeting library
**I want** a public `greeting_punycode(name)` helper that returns the completed greeting encoded with Punycode
**So that** I can get an ASCII-only, reversible rendering of any greeting without re-implementing the greeting or the encoding

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_punycode` works on the complete greeting (not the name alone), including the `Hello, ` prefix, and returns `greet(name).encode("punycode").decode("ascii")`. Punycode copies the basic (ASCII) code points first, then writes a `-` delimiter followed by the encoded non-ASCII insertions, so an all-ASCII greeting ends with a trailing `-`. The result is always an ASCII `str`, and decoding it with the `punycode` codec returns the original greeting.

`greeting_base64`, `greeting_quoted_printable`, and `greeting_shell_quoted` are the closest existing helpers. Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper encodes the greeting with Punycode.

## Acceptance Criteria

### AC1: Encode greetings with Punycode

**Given** the valid names `Ada`, `Zoë` (precomposed U+00EB), and `李` (U+674E)
**When** a caller invokes `greeting_punycode` with each name
**Then** the results are the `str` values `Hello, Ada-`, `Hello, Zo-34a`, and `Hello, -045o`
**And** each result satisfies `result.isascii()`

### AC2: Round-trip to the original greeting

**Given** the valid names `Ada`, `Zoë`, `李`, and `O'Brien`
**When** a caller decodes `greeting_punycode(name).encode("ascii")` with the `punycode` codec
**Then** the decoded text equals `greet(name)` for every name

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_punycode` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_punycode` and follows the README example
**Then** the import succeeds and the README example `greeting_punycode("Zoë")` gives `Hello, Zo-34a`
**And** `"greeting_punycode"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says that it returns the Punycode encoding of the complete greeting, including the `Hello, ` prefix, as an ASCII `str`, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_punycode(name: str) -> str` returning `greet(name).encode("punycode").decode("ascii")` | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_punycode` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_punycode` in the README Library section (import list, usage example, behavior sentence) | Should |

## Out of Scope

- A `nmg-smoke` CLI flag or option that prints the Punycode greeting
- IDNA / `xn--` domain-label encoding or per-label processing
- A decoding helper, or encoding the name alone
- Changes to `greet` or any existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #405 | 2026-12-01 | Initial feature spec |
