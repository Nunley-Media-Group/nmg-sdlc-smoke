# Requirements: Add greeting_crc_hqx library helper

**Issue**: #390
**Date**: 2026-11-28
**Status**: Approved
**Author**: NMG

## User Story

**As a** caller of the Python greeting library
**I want** a public `greeting_crc_hqx(name)` helper that returns the 16-bit CRC-CCITT checksum of the completed greeting
**So that** I can get a compact checksum of the greeting without re-implementing the greeting or the checksum

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_crc_hqx` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns `binascii.crc_hqx(data, 0)`, the CRC-CCITT (XMODEM) checksum with initial value `0`, as an `int` between `0` and `65535`. No Unicode normalization is applied.

`greeting_crc32` (`zlib.crc32`) and `greeting_adler32` (`zlib.adler32`) are the existing checksum helpers. Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper returns a 16-bit CRC.

## Acceptance Criteria

### AC1: Return the CRC-CCITT checksum of the greeting

**Given** the valid names `Ada`, `Zoë` (precomposed U+00EB), `李雷` (U+674E U+96F7), and `"Ada \U0001F600"` (U+1F600 GRINNING FACE)
**When** a caller invokes `greeting_crc_hqx` with each name
**Then** they return `30200`, `23782`, `27226`, and `59236` respectively
**And** `type(result) is int` and `0 <= result <= 65535` for each result
**And** each result equals `binascii.crc_hqx(greet(name).encode("utf-8"), 0)`

### AC2: Apply no Unicode normalization

**Given** the valid name `"Zoë"` spelled decomposed (`e` + U+0308 COMBINING DIAERESIS)
**When** a caller invokes `greeting_crc_hqx` with it
**Then** it returns `61560`, which differs from the precomposed result `23782`

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_crc_hqx` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_crc_hqx` and follows the README example
**Then** the import succeeds and the README example `greeting_crc_hqx("Ada")` gives `30200`
**And** `"greeting_crc_hqx"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says that it returns the CRC-CCITT (XMODEM, initial value 0) checksum of the UTF-8 complete greeting as an `int` from `0` to `65535`, without normalization, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_crc_hqx(name: str) -> int`, returning `binascii.crc_hqx(greet(name).encode("utf-8"), 0)` | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_crc_hqx` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_crc_hqx` in the README Library section (import list, usage example, behavior sentence), following `greeting_crc32` and `greeting_adler32` | Should |

## Out of Scope

- A `nmg-smoke` CLI flag or option that exposes the checksum
- Other CRC-16 variants or a configurable initial value
- Hex or byte-string formatting of the checksum
- Unicode normalization before checksumming
- Changes to `greet`, `greeting_crc32`, `greeting_adler32`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #390 | 2026-11-28 | Initial feature spec |
