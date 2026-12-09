# Requirements: Add greeting_nato library helper

**Issue**: #479
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_nato(name)` helper that spells the completed greeting using NATO phonetic alphabet code words
**So that** I can get a phonetic spelling of `greet(name)` without maintaining my own code-word table

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

The spelling runs over the complete greeting, including the `Hello, ` prefix. Each ASCII letter is mapped case-insensitively to its NATO code word, using the ICAO spellings `Alfa`, `Juliett`, and `X-ray`. Code words are joined with a single space. Characters that are not letters (whitespace, punctuation, digits, symbols, emoji) are skipped. A greeting containing any non-ASCII letter is rejected rather than spelled lossily.

## Acceptance Criteria

### AC1: NATO spelling of an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** `greeting_nato("Ada")` is called
**Then** it returns the `str` `"Hotel Echo Lima Lima Oscar Alfa Delta Alfa"`

### AC2: Non-letters are skipped and letters are case-insensitive

**Given** the valid names `"x2y"`, `"O'Neil"`, `"ada LOVELACE"`, and `"Ada🙂"`
**When** `greeting_nato` is called with each name
**Then** the results are, respectively:
- `"Hotel Echo Lima Lima Oscar X-ray Yankee"`
- `"Hotel Echo Lima Lima Oscar Oscar November Echo India Lima"`
- `"Hotel Echo Lima Lima Oscar Alfa Delta Alfa Lima Oscar Victor Echo Lima Alfa Charlie Echo"`
- `"Hotel Echo Lima Lima Oscar Alfa Delta Alfa"`

### AC3: Non-ASCII letters are rejected

**Given** the valid names `"Zoë"`, `"ı"` (dotless i, U+0131), and `"ſ"` (long s, U+017F)
**When** `greeting_nato` is called with each name
**Then** each call raises `ValueError` with the exact message `greeting contains letters without NATO code words`

### AC4: Invalid names keep the existing error

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** `greeting_nato` is called with each
**Then** each call raises `ValueError` with the exact message `name must not be blank`

### AC5: Public export and documentation

**Given** the `nmg_sdlc_smoke` package and the README `## Library` section
**When** a caller imports `greeting_nato` from `nmg_sdlc_smoke`
**Then** the import succeeds
**And** `greeting_nato` is in `nmg_sdlc_smoke.__all__`, and every existing export remains
**And** the README documents the code-word spellings `Alfa`, `Juliett`, and `X-ray`, the single-space separator, that non-letters are skipped, and both `ValueError` messages

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | `greeting_nato(name: str) -> str` returns the NATO code words (table in design.md) for the ASCII letters of `greet(name)`, matched case-insensitively and joined by single spaces | Must |
| FR2 | Characters of the greeting for which `str.isalpha()` is false are skipped | Must |
| FR3 | A greeting containing any non-ASCII letter raises `ValueError("greeting contains letters without NATO code words")`; non-ASCII letters never map through Unicode case mapping (e.g. `ı`, `ſ`) | Must |
| FR4 | Invalid names raise the same `ValueError("name must not be blank")` that `greet` raises, before any spelling | Must |
| FR5 | `greeting_nato` is re-exported from `nmg_sdlc_smoke` and listed in `__all__`, and no existing export is removed | Must |
| FR6 | The README `## Library` section imports `greeting_nato`, shows an example, and documents its spellings, separator, skipped characters, and errors | Must |

## Out of Scope

- A `nmg-smoke` CLI flag for NATO output
- Spelling digits or punctuation as code words
- Transliterating non-ASCII letters
- Decoding NATO code words back to text
- Changes to `greet` or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #479 | 2026-12-09 | Initial feature spec |
