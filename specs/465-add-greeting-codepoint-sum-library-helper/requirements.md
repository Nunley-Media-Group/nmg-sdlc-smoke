# Requirements: Add greeting_codepoint_sum library helper

**Issue**: #465
**Date**: 2026-12-08
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_codepoint_sum(name)` helper that returns the sum of the Unicode code points of the completed greeting
**So that** I can get a simple integer fingerprint of `greet(name)` without writing my own `ord` loop

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`. `greeting_codepoints` already returns the list of code points of the complete greeting. No helper returns their sum.

The code-point sum is `sum(ord(ch) for ch in greet(name))` over the complete greeting, including the `Hello, ` prefix. No Unicode normalization or case change is applied, so precomposed and decomposed forms of the same visible name give different sums.

## Acceptance Criteria

### AC1: Sum of an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** `greeting_codepoint_sum("Ada")` is called
**Then** it returns the `int` `838`

### AC2: Multi-word and non-ASCII names, no normalization

**Given** the valid names `"Ada Lovelace"`, `"Zoë"` with precomposed `ë` (U+00EB), and `"Zoe\u0308"` (`e` followed by combining diaeresis U+0308)
**When** `greeting_codepoint_sum` is called with each name
**Then** each result is an `int` equal to `sum(greeting_codepoints(name))`
**And** the results are `1681`, `1012`, and `1654` respectively

### AC3: Invalid names keep the existing error

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** `greeting_codepoint_sum` is called with each
**Then** each call raises `ValueError` with the exact message `name must not be blank`

### AC4: Public export and documentation

**Given** the `nmg_sdlc_smoke` package and the README `## Library` section
**When** a caller imports `greeting_codepoint_sum` from `nmg_sdlc_smoke`
**And** the README Library example runs with `print(greeting_codepoint_sum("Ada"))` appended
**Then** the import succeeds
**And** the run prints `838`
**And** `greeting_codepoint_sum` is in `nmg_sdlc_smoke.__all__`, and every existing export remains
**And** the README documents the sum rule, the lack of normalization, and the inherited invalid-name error

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | `greeting_codepoint_sum(name: str) -> int` returns `sum(ord(ch) for ch in greet(name))` as a plain `int` | Must |
| FR2 | No Unicode normalization or case change is applied before summing; the result equals `sum(greeting_codepoints(name))` | Must |
| FR3 | Invalid names raise the same `ValueError("name must not be blank")` that `greet` raises | Must |
| FR4 | `greeting_codepoint_sum` is re-exported from `nmg_sdlc_smoke` and listed in `__all__`, and no existing export is removed | Must |
| FR5 | The README `## Library` section imports `greeting_codepoint_sum`, shows an example, and documents its rule and error | Must |

## Out of Scope

- A sum over encoded bytes (UTF-8/UTF-16) instead of code points
- Modular or truncated checksums
- A `nmg-smoke` CLI flag for the sum
- Changes to `greeting_codepoints` or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #465 | 2026-12-08 | Initial feature spec |
