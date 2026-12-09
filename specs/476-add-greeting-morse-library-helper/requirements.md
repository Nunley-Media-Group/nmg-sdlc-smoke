# Requirements: Add greeting_morse library helper

**Issue**: #476
**Date**: 2026-12-09
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_morse(name)` helper that returns the completed greeting encoded as Morse code
**So that** I can get a Morse rendering of `greet(name)` without maintaining my own code table

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

The encoding runs over the complete greeting, including the `Hello, ` prefix. ASCII letters are encoded case-insensitively, together with digits and a fixed punctuation set. Within a word, letter codes are separated by one space; words (runs of whitespace in the greeting) are separated by ` / `. A greeting containing any character without a code in the table is rejected rather than encoded lossily.

## Acceptance Criteria

### AC1: Morse encoding of an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** `greeting_morse("Ada")` is called
**Then** it returns the `str` `".... . .-.. .-.. --- --..-- / .- -.. .-"`

### AC2: Multiple words, digits, punctuation, and whitespace runs

**Given** the valid names `"Ada Lovelace"`, `"x2y"`, `"O'Neil"`, and `"Ada \t Lovelace"`
**When** `greeting_morse` is called with each name
**Then** the results are, respectively:
- `".... . .-.. .-.. --- --..-- / .- -.. .- / .-.. --- ...- . .-.. .- -.-. ."`
- `".... . .-.. .-.. --- --..-- / -..- ..--- -.--"`
- `".... . .-.. .-.. --- --..-- / --- .----. -. . .. .-.."`
- `".... . .-.. .-.. --- --..-- / .- -.. .- / .-.. --- ...- . .-.. .- -.-. ."` (whitespace runs collapse to one ` / `)

### AC3: Characters without a Morse code are rejected

**Given** the valid names `"Zoë"`, `"Ada🙂"`, `"ı"` (dotless i, U+0131), and `"ſ"` (long s, U+017F)
**When** `greeting_morse` is called with each name
**Then** each call raises `ValueError` with the exact message `greeting contains characters without Morse code`

### AC4: Invalid names keep the existing error

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** `greeting_morse` is called with each
**Then** each call raises `ValueError` with the exact message `name must not be blank`

### AC5: Public export and documentation

**Given** the `nmg_sdlc_smoke` package and the README `## Library` section
**When** a caller imports `greeting_morse` from `nmg_sdlc_smoke`
**And** the README Library example runs with `print(greeting_morse("Ada"))` appended
**Then** the import succeeds
**And** the run prints `.... . .-.. .-.. --- --..-- / .- -.. .-`
**And** `greeting_morse` is in `nmg_sdlc_smoke.__all__`, and every existing export remains
**And** the README documents the supported character set, the letter and word separators, and both `ValueError` messages

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | `greeting_morse(name: str) -> str` encodes each character of `greet(name)` using the code table in design.md, joining codes within a word with one space and words with ` / ` | Must |
| FR2 | ASCII letters are matched case-insensitively; non-ASCII characters never map to an ASCII code through Unicode case mapping (e.g. `ı`, `ſ`) | Must |
| FR3 | Words are the greeting split on runs of whitespace; whitespace itself produces no code | Must |
| FR4 | A greeting containing any character without a table entry raises `ValueError("greeting contains characters without Morse code")` | Must |
| FR5 | Invalid names raise the same `ValueError("name must not be blank")` that `greet` raises, before any encoding | Must |
| FR6 | `greeting_morse` is re-exported from `nmg_sdlc_smoke` and listed in `__all__`, and no existing export is removed | Must |
| FR7 | The README `## Library` section imports `greeting_morse`, shows an example, and documents its character set, separators, and errors | Must |

## Out of Scope

- Decoding Morse back to text
- Prosigns, non-Latin Morse alphabets, or transliteration of accented letters
- Configurable separators or dot/dash symbols
- A `nmg-smoke` CLI flag for Morse output
- Changes to `greet` or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #476 | 2026-12-09 | Initial feature spec |
