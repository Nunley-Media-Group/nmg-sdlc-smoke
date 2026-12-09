# Requirements: Add greeting_sorted_chars library helper

**Issue**: #473
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_sorted_chars(name)` helper that returns the completed greeting's characters sorted by Unicode code point
**So that** I can get a canonical, order-independent form of `greet(name)` without sorting it myself

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

The sort runs over the complete greeting, including the `Hello, ` prefix. Every character is kept, duplicates included, and characters are ordered by ascending code point (so spaces and punctuation come before uppercase letters, which come before lowercase letters). No case folding and no Unicode normalization is applied; a combining mark is sorted as its own code point.

## Acceptance Criteria

### AC1: Sorted characters of an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** `greeting_sorted_chars("Ada")` is called
**Then** it returns the `str` `" ,AHadello"`

### AC2: Duplicates kept, digits and spaces ordered by code point

**Given** the valid names `"Ada Lovelace"` and `"x2y"`
**When** `greeting_sorted_chars` is called with each name
**Then** the results are `"  ,AHLaacdeeellloov"` and `" ,2Helloxy"` respectively

### AC3: Non-ASCII characters and combining marks, no normalization

**Given** the valid names `"Zoë"` (precomposed `ë`, U+00EB) and `"Zoë"` (`e` followed by combining diaeresis U+0308)
**When** `greeting_sorted_chars` is called with each name
**Then** the results are `" ,HZelloo"` followed by U+00EB, and `" ,HZeello"` followed by U+0308, respectively
**And** the two results are not equal

### AC4: Invalid names keep the existing error

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** `greeting_sorted_chars` is called with each
**Then** each call raises `ValueError` with the exact message `name must not be blank`

### AC5: Public export and documentation

**Given** the `nmg_sdlc_smoke` package and the README `## Library` section
**When** a caller imports `greeting_sorted_chars` from `nmg_sdlc_smoke`
**And** the README Library example runs with `print(greeting_sorted_chars("Ada"))` appended
**Then** the import succeeds
**And** the run prints ` ,AHadello`
**And** `greeting_sorted_chars` is in `nmg_sdlc_smoke.__all__`, and every existing export remains
**And** the README documents the code-point sort rule, that duplicates are kept, the lack of normalization, and the inherited invalid-name error

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | `greeting_sorted_chars(name: str) -> str` returns the characters of `greet(name)` joined in ascending code-point order, keeping duplicates | Must |
| FR2 | No case folding and no Unicode normalization is applied; combining marks sort as their own code points | Must |
| FR3 | Invalid names raise the same `ValueError("name must not be blank")` that `greet` raises | Must |
| FR4 | `greeting_sorted_chars` is re-exported from `nmg_sdlc_smoke` and listed in `__all__`, and no existing export is removed | Must |
| FR5 | The README `## Library` section imports `greeting_sorted_chars`, shows an example, and documents its rule and error | Must |

## Out of Scope

- Descending, case-insensitive, or locale-aware sort options
- A unique-characters (deduplicated) variant
- A `nmg-smoke` CLI flag for sorted output
- Changes to `greet` or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #473 | 2026-12-09 | Initial feature spec |
