# Requirements: Add greeting_without_whitespace library helper

**Issue**: #431
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_without_whitespace(name)` helper that returns the greeting with all whitespace removed
**So that** I can get a compact, whitespace-free form of each greeting

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_without_whitespace` removes every character of the complete greeting (not the name alone) for which `str.isspace()` is `True`, including the space after `Hello,`, ASCII whitespace (space, tab, newline, carriage return, vertical tab, form feed), and Unicode whitespace such as the non-breaking space U+00A0. Every other character keeps its original order, including letters, digits, punctuation, and non-ASCII letters.

Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper removes whitespace from the greeting.

## Acceptance Criteria

### AC1: Remove spaces from an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_without_whitespace` with `Ada`, `Mary Ann`, and ` Ada `
**Then** `greeting_without_whitespace("Ada")` is the `str` `Hello,Ada`
**And** `greeting_without_whitespace("Mary Ann")` is `Hello,MaryAnn`
**And** `greeting_without_whitespace(" Ada ")` is `Hello,Ada`

### AC2: Remove all Unicode whitespace and keep other characters

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_without_whitespace` with `"a\tb\nc"`, `"Ana\N{NO-BREAK SPACE}Lu"`, `Zoë`, and `O'Brien`
**Then** `greeting_without_whitespace("a\tb\nc")` is `Hello,abc`
**And** `greeting_without_whitespace("Ana\N{NO-BREAK SPACE}Lu")` is `Hello,AnaLu`
**And** `greeting_without_whitespace("Zoë")` is `Hello,Zoë`
**And** `greeting_without_whitespace("O'Brien")` is `Hello,O'Brien`
**And** for each of these names the result equals `greet(name)` with every character for which `str.isspace()` is `True` removed

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_without_whitespace` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_without_whitespace` and follows the README example
**Then** the import succeeds and the README example `greeting_without_whitespace("Ada")` gives `Hello,Ada`
**And** `"greeting_without_whitespace"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says the helper removes every `str.isspace()` character from the complete greeting, keeps all other characters in order, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_without_whitespace(name: str) -> str` returning `greet(name)` with every character for which `str.isspace()` is `True` removed and all other characters kept in their original order | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_without_whitespace` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_without_whitespace` in the README Library section (import list, usage example, behavior sentence) | Must |

## Out of Scope

- Collapsing whitespace runs to a single space or trimming only the ends
- Removing zero-width characters that are not `str.isspace()` whitespace (for example U+200B)
- A caller-selectable set of characters to remove
- A `nmg-smoke` CLI flag for the whitespace-free form
- Changes to `greet`, `greet_many`, `greeting_space_count`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #431 | 2026-12-03 | Initial feature spec |
