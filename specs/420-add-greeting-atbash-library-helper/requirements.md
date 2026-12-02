# Requirements: Add greeting_atbash library helper

**Issue**: #420
**Date**: 2026-12-02
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_atbash(name)` helper that returns the Atbash-cipher form of the greeting
**So that** I can get a reversible, letter-mirrored form of the greeting alongside the existing ROT13 and ROT47 helpers

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

The Atbash cipher mirrors the ASCII alphabet: `A`↔`Z`, `B`↔`Y`, … and `a`↔`z`, `b`↔`y`, …, and keeps each letter's case. Every other character is unchanged, including digits, punctuation, the space, and non-ASCII characters such as `ë`. Applying Atbash twice returns the original text.

`greeting_atbash` works on the complete greeting (not the name alone), including the `Hello, ` prefix. Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No Atbash helper exists.

## Acceptance Criteria

### AC1: Atbash-encode an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_atbash` with `Ada` and with `R2-D2`
**Then** `greeting_atbash("Ada")` is the `str` `Svool, Zwz`
**And** `greeting_atbash("R2-D2")` is the `str` `Svool, I2-W2`

### AC2: Leave non-letters and non-ASCII characters unchanged

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_atbash("Zoë")`
**Then** it returns exactly `Svool, Alë`, with the comma, space, and `ë` unchanged

### AC3: Applying Atbash again restores the greeting

**Given** the names `Ada`, `R2-D2`, `Zoë`, and `Mary Ann`
**When** the Atbash transform is applied to `greeting_atbash(name)`
**Then** the result equals `greet(name)` for each name

### AC4: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_atbash` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC5: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_atbash` and follows the README example
**Then** the import succeeds and the README example `greeting_atbash("Ada")` gives `Svool, Zwz`
**And** `"greeting_atbash"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says it applies the Atbash cipher to the complete greeting, mirroring ASCII letters within their case, leaving every other character unchanged, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_atbash(name: str) -> str` returning `greet(name)` with each ASCII letter replaced by its Atbash mirror within its case (`A`↔`Z`, `a`↔`z`) and every other character unchanged | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_atbash` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_atbash` in the README Library section (import list, usage example, behavior sentence) | Must |

## Out of Scope

- A `nmg-smoke` CLI flag or option for Atbash output
- Atbash mirroring of non-ASCII alphabets
- Changes to `greet` or any existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #420 | 2026-12-02 | Initial feature spec |
