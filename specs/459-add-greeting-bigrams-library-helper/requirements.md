# Requirements: Add greeting_bigrams library helper

**Issue**: #459
**Date**: 2026-12-08
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_bigrams(name)` helper that returns the overlapping two-character pieces of the completed greeting
**So that** I can inspect adjacent character pairs of `greet(name)` without writing my own slicing code

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`. Many `greeting_*` helpers derive a value from the complete greeting, such as `greeting_codepoints` and `greeting_words`. None of them returns character bigrams.

A bigram here is a substring of two consecutive Unicode code points of the complete greeting, including the `Hello, ` prefix. Bigrams overlap: one starts at every index except the last. The result keeps greeting order and keeps duplicates. No Unicode normalization or case change is applied.

## Acceptance Criteria

### AC1: Bigrams of an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** `greeting_bigrams("Ada")` is called
**Then** it returns the `list` `["He", "el", "ll", "lo", "o,", ", ", " A", "Ad", "da"]`

### AC2: Length and slice equivalence for multi-word, accented, and padded names

**Given** the valid names `"Ada Lovelace"`, `"Zoë"` (precomposed `ë`), and `"  Ada  "`
**When** `greeting_bigrams` is called with each name
**Then** each result is a `list` of `str` values, each two code points long
**And** its length equals `len(greet(name)) - 1`
**And** the element at each index `i` equals `greet(name)[i:i+2]`
**And** the `"Zoë"` result ends with `"oë"`

### AC3: Invalid names keep the existing error

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** `greeting_bigrams` is called with each
**Then** each call raises `ValueError` with the exact message `name must not be blank`

### AC4: Public export and documentation

**Given** the `nmg_sdlc_smoke` package and the README `## Library` section
**When** a caller imports `greeting_bigrams` from `nmg_sdlc_smoke`
**And** the README Library example runs with `print(greeting_bigrams("Ada"))` appended
**Then** the import succeeds
**And** the run prints `['He', 'el', 'll', 'lo', 'o,', ', ', ' A', 'Ad', 'da']`
**And** `greeting_bigrams` is in `nmg_sdlc_smoke.__all__`, and every existing export remains
**And** the README documents the overlapping two-character rule and the inherited invalid-name error

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | `greeting_bigrams(name: str) -> list[str]` returns `[g[i:i + 2] for i in range(len(g) - 1)]` where `g = greet(name)` | Must |
| FR2 | Invalid names raise the same `ValueError("name must not be blank")` that `greet` raises | Must |
| FR3 | `greeting_bigrams` is re-exported from `nmg_sdlc_smoke` and listed in `__all__`, and no existing export is removed | Must |
| FR4 | The README `## Library` section imports `greeting_bigrams`, shows an example, and documents its rule and error | Must |

## Out of Scope

- Trigrams or a general n-gram size parameter
- Bigram frequency counts
- A `nmg-smoke` CLI flag for bigrams

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #459 | 2026-12-08 | Initial feature spec |
