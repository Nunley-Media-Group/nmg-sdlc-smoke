# Requirements: Add greeting_without_punctuation library helper

**Issue**: #428
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_without_punctuation(name)` helper that returns the greeting with its ASCII punctuation removed
**So that** I can get a punctuation-free form of each greeting

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_without_punctuation` removes every occurrence of the 32 ASCII punctuation characters in Python's `string.punctuation` from the complete greeting (not the name alone), including the comma after `Hello`. Every other character keeps its original order, including letters, digits, whitespace, and non-ASCII characters such as accented letters and non-ASCII punctuation like `¡` and `—`. This is the same punctuation set that `greeting_punctuation_count` counts.

Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper removes punctuation from the greeting.

## Acceptance Criteria

### AC1: Remove punctuation from an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_without_punctuation` with `Ada`, `Mary Ann`, `R2-D2`, and `O'Brien`
**Then** `greeting_without_punctuation("Ada")` is the `str` `Hello Ada`
**And** `greeting_without_punctuation("Mary Ann")` is `Hello Mary Ann`
**And** `greeting_without_punctuation("R2-D2")` is `Hello R2D2`
**And** `greeting_without_punctuation("O'Brien")` is `Hello OBrien`

### AC2: Keep whitespace and non-ASCII characters, and allow an empty name part

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_without_punctuation` with `Zoë`, `¡Ana!`, and `!?.`
**Then** `greeting_without_punctuation("Zoë")` is `Hello Zoë`
**And** `greeting_without_punctuation("¡Ana!")` is `Hello ¡Ana`
**And** `greeting_without_punctuation("!?.")` is `Hello ` (with a trailing space)
**And** for each of these names the result equals `greet(name)` with every character in `string.punctuation` removed

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_without_punctuation` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_without_punctuation` and follows the README example
**Then** the import succeeds and the README example `greeting_without_punctuation("Ada")` gives `Hello Ada`
**And** `"greeting_without_punctuation"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says the helper removes the ASCII punctuation in `string.punctuation` from the complete greeting, keeps whitespace and non-ASCII characters, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_without_punctuation(name: str) -> str` returning `greet(name)` with every character in `string.punctuation` removed and all other characters kept in their original order | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_without_punctuation` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_without_punctuation` in the README Library section (import list, usage example, behavior sentence) | Must |

## Out of Scope

- Removing non-ASCII (Unicode) punctuation or symbols
- Collapsing or trimming whitespace left after removal
- A caller-selectable set of characters to remove
- A `nmg-smoke` CLI flag for the punctuation-free form
- Changes to `greet`, `greet_many`, `greeting_punctuation_count`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #428 | 2026-12-03 | Initial feature spec |
