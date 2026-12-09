# Requirements: Add greeting_trigrams library helper

**Issue**: #462
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_trigrams(name)` helper that returns the overlapping three-character pieces of the completed greeting
**So that** I can inspect three-character windows of `greet(name)` without writing my own slicing code

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`. `greeting_bigrams` already returns the overlapping two-character substrings of the complete greeting. No helper returns three-character windows.

A trigram here is a substring of three consecutive Unicode code points of the complete greeting, including the `Hello, ` prefix. Trigrams overlap: one starts at every index except the last two. The result keeps greeting order and keeps duplicates. No Unicode normalization or case change is applied.

## Acceptance Criteria

### AC1: Trigrams of an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** `greeting_trigrams("Ada")` is called
**Then** it returns the `list` `["Hel", "ell", "llo", "lo,", "o, ", ", A", " Ad", "Ada"]`

### AC2: Length and slice equivalence for multi-word, accented, and padded names

**Given** the valid names `"Ada Lovelace"`, `"Zoë"` (precomposed `ë`), and `"  Ada"`
**When** `greeting_trigrams` is called with each name
**Then** each result is a `list` of `str` values, each three code points long
**And** its length equals `len(greet(name)) - 2`
**And** the element at each index `i` equals `greet(name)[i:i+3]`
**And** the `"Zoë"` result ends with `"Zoë"`

### AC3: Invalid names keep the existing error

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** `greeting_trigrams` is called with each
**Then** each call raises `ValueError` with the exact message `name must not be blank`

### AC4: Public export and documentation

**Given** the `nmg_sdlc_smoke` package and the README `## Library` section
**When** a caller imports `greeting_trigrams` from `nmg_sdlc_smoke`
**And** the README Library example runs with `print(greeting_trigrams("Ada"))` appended
**Then** the import succeeds
**And** the run prints `['Hel', 'ell', 'llo', 'lo,', 'o, ', ', A', ' Ad', 'Ada']`
**And** `greeting_trigrams` is in `nmg_sdlc_smoke.__all__`, and every existing export remains
**And** the README documents the overlapping three-character rule and the inherited invalid-name error

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | `greeting_trigrams(name: str) -> list[str]` returns `[g[i:i + 3] for i in range(len(g) - 2)]` where `g = greet(name)`: a new list in greeting order with duplicates kept | Must |
| FR2 | The result length equals `len(greet(name)) - 2`, and no Unicode normalization or case change is applied | Must |
| FR3 | Invalid names raise the same `ValueError("name must not be blank")` that `greet` raises | Must |
| FR4 | `greeting_trigrams` is re-exported from `nmg_sdlc_smoke` and listed in `__all__`, and no existing export is removed | Must |
| FR5 | The README `## Library` section imports `greeting_trigrams`, shows an example, and documents its rule and error | Must |

## Out of Scope

- A general n-gram helper with a size parameter
- Trigram frequency counts
- A `nmg-smoke` CLI flag for trigrams
- Changes to `greeting_bigrams` or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #462 | 2026-12-09 | Initial feature spec |
