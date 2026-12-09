# Requirements: Add greeting_alternating_case library helper

**Issue**: #468
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_alternating_case(name)` helper that returns the completed greeting with its letters in alternating upper and lower case
**So that** I can get a stylized form of `greet(name)` without writing my own case-alternation loop

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

The alternation runs over the complete greeting, including the `Hello, ` prefix. Only letters (characters for which `str.isalpha()` is true) take part. The first letter is uppercased, the second lowercased, and so on. Non-letter characters (spaces, punctuation, digits, combining marks) stay unchanged and do not advance the alternation. The input case of the name is ignored. No Unicode normalization is applied.

## Acceptance Criteria

### AC1: Alternating case of an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** `greeting_alternating_case("Ada")` is called
**Then** it returns the `str` `"HeLlO, aDa"`

### AC2: Input case ignored, non-letters skipped

**Given** the valid names `"ADA"`, `"Ada Lovelace"`, and `"x2y"`
**When** `greeting_alternating_case` is called with each name
**Then** the results are `"HeLlO, aDa"`, `"HeLlO, aDa LoVeLaCe"`, and `"HeLlO, x2Y"` respectively

### AC3: Non-ASCII letters and combining marks, no normalization

**Given** the valid names `"Zoë"` (precomposed `ë`, U+00EB) and `"Zoë"` (`e` followed by combining diaeresis U+0308)
**When** `greeting_alternating_case` is called with each name
**Then** the results are `"HeLlO, zOë"` and `"HeLlO, zOë"` respectively
**And** the combining mark is unchanged and does not advance the alternation

### AC4: Invalid names keep the existing error

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** `greeting_alternating_case` is called with each
**Then** each call raises `ValueError` with the exact message `name must not be blank`

### AC5: Public export and documentation

**Given** the `nmg_sdlc_smoke` package and the README `## Library` section
**When** a caller imports `greeting_alternating_case` from `nmg_sdlc_smoke`
**And** the README Library example runs with `print(greeting_alternating_case("Ada"))` appended
**Then** the import succeeds
**And** the run prints `HeLlO, aDa`
**And** `greeting_alternating_case` is in `nmg_sdlc_smoke.__all__`, and every existing export remains
**And** the README documents the letters-only alternation rule, the lack of normalization, and the inherited invalid-name error

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | `greeting_alternating_case(name: str) -> str` returns `greet(name)` with each letter (`str.isalpha()`) uppercased at even letter positions and lowercased at odd letter positions, counting letters from 0 | Must |
| FR2 | Non-letter characters are returned unchanged and do not advance the letter position; no Unicode normalization is applied | Must |
| FR3 | Invalid names raise the same `ValueError("name must not be blank")` that `greet` raises | Must |
| FR4 | `greeting_alternating_case` is re-exported from `nmg_sdlc_smoke` and listed in `__all__`, and no existing export is removed | Must |
| FR5 | The README `## Library` section imports `greeting_alternating_case`, shows an example, and documents its rule and error | Must |

## Out of Scope

- An option to start the alternation lowercase or to count all characters instead of letters only
- A `nmg-smoke` CLI flag for alternating case
- Changes to `greet` or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #468 | 2026-12-09 | Initial feature spec |
