# Requirements: Add greeting_binary library helper

**Issue**: #408
**Date**: 2026-12-01
**Status**: Approved
**Author**: NMG

## User Story

**As a** caller of the Python greeting library
**I want** a public `greeting_binary(name)` helper that returns the completed greeting's UTF-8 bytes as binary digits
**So that** I can inspect the exact byte-level bits of any greeting without re-implementing the greeting or the formatting

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_binary` works on the complete greeting (not the name alone), including the `Hello, ` prefix. It encodes the greeting as UTF-8 and renders each byte as an 8-character, zero-padded binary octet, joined by a single space: `" ".join(f"{b:08b}" for b in greet(name).encode("utf-8"))`. Non-ASCII characters therefore produce one octet per UTF-8 byte. No Unicode normalization is applied.

The closest existing helpers are `greeting_hex`, `greeting_bytes`, and `greeting_punycode`. Each public helper has three parts: a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper renders the greeting as binary digits.

## Acceptance Criteria

### AC1: Render greetings as space-separated binary octets

**Given** the valid name `Ada`
**When** a caller invokes `greeting_binary("Ada")`
**Then** the result is the `str` `01001000 01100101 01101100 01101100 01101111 00101100 00100000 01000001 01100100 01100001`

### AC2: Render multi-byte UTF-8 characters as one octet per byte

**Given** the valid names `Zoë` (precomposed U+00EB) and `李` (U+674E)
**When** a caller invokes `greeting_binary` with each name
**Then** `greeting_binary("Zoë")` ends with `01011010 01101111 11000011 10101011` and has 11 octets
**And** `greeting_binary("李")` ends with `11100110 10011101 10001110` and has 10 octets
**And** for each of `Ada`, `Zoë`, `李`, and `O'Brien`, every space-separated token is exactly 8 characters drawn from `0` and `1`, and `bytes(int(t, 2) for t in result.split(" ")).decode("utf-8")` equals `greet(name)`

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_binary` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_binary` and follows the README example
**Then** the import succeeds and the README example `greeting_binary("Hi")` gives `01001000 01100101 01101100 01101100 01101111 00101100 00100000 01001000 01101001`
**And** `"greeting_binary"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says that it returns the UTF-8 bytes of the complete greeting, including the `Hello, ` prefix, as space-separated, zero-padded 8-bit binary octets in a `str`, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_binary(name: str) -> str` returning `" ".join(f"{b:08b}" for b in greet(name).encode("utf-8"))` | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_binary` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_binary` in the README Library section (import list, usage example, behavior sentence) | Should |

## Out of Scope

- A `nmg-smoke` CLI flag or option that prints the binary greeting
- Octal, contiguous (unseparated) bit-string, or configurable-separator variants
- A decoding helper, or encoding the name alone
- Changes to `greet` or any existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #408 | 2026-12-01 | Initial feature spec |
