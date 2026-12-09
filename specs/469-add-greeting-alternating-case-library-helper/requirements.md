# Requirements: Add greeting_alternating_case library helper

**Issue**: #469
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_alternating_case(name)` helper that returns the completed greeting with its letters in alternating lower/upper case
**So that** I can get a deterministic "alternating caps" rendering of `greet(name)` without writing my own letter loop

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`. The library already has whole-string case helpers such as `greeting_uppercase`, `greeting_lowercase`, and `greeting_swapcase`. No helper alternates case letter by letter.

The alternating-case rendering applies to the complete greeting, including the `Hello, ` prefix. Only characters for which `str.isalpha()` is true take part in the alternation. The first such letter is lowercased, the second uppercased, and so on. Every other character is copied unchanged and does not advance the alternation, including spaces, punctuation, digits, and combining marks. Letters with no case, such as `李`, still advance the alternation but are left unchanged by `lower()` and `upper()`. No Unicode normalization is applied.

## Acceptance Criteria

### AC1: Alternating case of an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** `greeting_alternating_case("Ada")` is called
**Then** it returns the `str` `"hElLo, AdA"`

### AC2: Non-letters keep their place and do not advance the alternation

**Given** the valid names `"Ada Lovelace"`, `"R2-D2"`, `"Zoë"` with precomposed `ë` (U+00EB), `"Zoë"` (`e` followed by combining diaeresis U+0308), and `"李 Ada"`
**When** `greeting_alternating_case` is called with each name
**Then** the results are `"hElLo, AdA lOvElAcE"`, `"hElLo, R2-d2"`, `"hElLo, ZoË"` (precomposed U+00CB), `"hElLo, ZoË"` (the combining U+0308 kept unchanged after `E`), and `"hElLo, 李 aDa"` respectively
**And** for each result, `result.lower() == greet(name).lower()`

### AC3: Invalid names keep the existing error

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** `greeting_alternating_case` is called with each
**Then** each call raises `ValueError` with the exact message `name must not be blank`

### AC4: Public export and documentation

**Given** the `nmg_sdlc_smoke` package and the README `## Library` section
**When** a caller imports `greeting_alternating_case` from `nmg_sdlc_smoke`
**And** the README Library example runs with `print(greeting_alternating_case("Ada"))` appended
**Then** the import succeeds
**And** the run prints `hElLo, AdA`
**And** `greeting_alternating_case` is in `nmg_sdlc_smoke.__all__`, and every existing export remains
**And** the README documents the alternation rule, the non-letter rule, the lack of normalization, and the inherited invalid-name error

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | `greeting_alternating_case(name: str) -> str` walks `greet(name)` and, for the k-th character (0-based) for which `str.isalpha()` is true, emits `ch.lower()` when k is even and `ch.upper()` when k is odd | Must |
| FR2 | Characters that are not alphabetic are emitted unchanged and do not advance k | Must |
| FR3 | No Unicode normalization is applied before or after the transformation | Must |
| FR4 | Invalid names raise the same `ValueError("name must not be blank")` that `greet` raises | Must |
| FR5 | `greeting_alternating_case` is re-exported from `nmg_sdlc_smoke` and listed in `__all__`, and no existing export is removed | Must |
| FR6 | The README `## Library` section imports `greeting_alternating_case`, shows an example, and documents its rules and error | Must |

## Out of Scope

- An alternation that starts uppercase, or one that counts every character position
- A `nmg-smoke` CLI flag for alternating case
- Changes to `greet`, CLI output, or any existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #469 | 2026-12-09 | Initial feature spec |
