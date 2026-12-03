# Requirements: Add greeting_without_vowels library helper

**Issue**: #425
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_without_vowels(name)` helper that returns the greeting with its vowels removed
**So that** I can get a vowel-free form of each greeting

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_without_vowels` removes every occurrence of the ten ASCII vowels `a e i o u A E I O U` from the complete greeting (not the name alone), including the `Hello, ` prefix. Every other character keeps its original order, including consonants, `y` and `Y`, digits, punctuation, whitespace, and accented or other non-ASCII letters. This is the same vowel set that `greeting_vowel_count` counts.

Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper removes characters from the greeting.

## Acceptance Criteria

### AC1: Remove vowels from an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_without_vowels` with `Ada`, `Mary Ann`, and `R2-D2`
**Then** `greeting_without_vowels("Ada")` is the `str` `Hll, d`
**And** `greeting_without_vowels("Mary Ann")` is `Hll, Mry nn`
**And** `greeting_without_vowels("R2-D2")` is `Hll, R2-D2`

### AC2: Keep y and non-ASCII letters, and allow an empty name part

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_without_vowels` with `Zoë`, `Yuri`, and `Aeiou`
**Then** `greeting_without_vowels("Zoë")` is `Hll, Zë`
**And** `greeting_without_vowels("Yuri")` is `Hll, Yr`
**And** `greeting_without_vowels("Aeiou")` is `Hll, ` (with a trailing space)
**And** for each of these names the result equals `greet(name)` with every character in `aeiouAEIOU` removed

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_without_vowels` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_without_vowels` and follows the README example
**Then** the import succeeds and the README example `greeting_without_vowels("Ada")` gives `Hll, d`
**And** `"greeting_without_vowels"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says the helper removes the ten ASCII vowels `a e i o u A E I O U` from the complete greeting, keeps `y` and accented letters, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_without_vowels(name: str) -> str` returning `greet(name)` with every character in `aeiouAEIOU` removed and all other characters kept in their original order | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_without_vowels` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_without_vowels` in the README Library section (import list, usage example, behavior sentence) | Must |

## Out of Scope

- Removing `y`, accented, or other non-ASCII vowels
- A caller-selectable set of characters to remove
- A `nmg-smoke` CLI flag for the vowel-free form
- Changes to `greet`, `greet_many`, `greeting_vowel_count`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #425 | 2026-12-03 | Initial feature spec |
