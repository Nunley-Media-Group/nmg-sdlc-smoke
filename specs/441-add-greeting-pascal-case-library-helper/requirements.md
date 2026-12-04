# Requirements: Add greeting_pascal_case library helper

**Issue**: #441
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_pascal_case(name)` helper that returns the greeting as one UpperCamelCase (PascalCase) ASCII identifier
**So that** I can use each greeting as a PascalCase identifier

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_pascal_case` starts from the existing `greeting_snake_case` result for the complete greeting (not the name alone). That result comes from NFKD decomposition, combining-mark removal and lowercasing. Every run of characters outside `a`–`z` and `0`–`9` becomes one `_`, and edge `_` are trimmed. The helper splits that result on `_`, uppercases the first character of every part, including the first, and joins the parts with no separator. Characters with no ASCII base, such as `李`, act as separators.

Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. `greeting_camel_case` returns lowerCamelCase; no helper returns a PascalCase form of the greeting.

## Acceptance Criteria

### AC1: PascalCase an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_pascal_case` with `Ada`, `Ada Lovelace`, and ` Ada `
**Then** `greeting_pascal_case("Ada")` is the `str` `HelloAda`
**And** `greeting_pascal_case("Ada Lovelace")` is `HelloAdaLovelace`
**And** `greeting_pascal_case(" Ada ")` is `HelloAda`

### AC2: Normalize accents, punctuation, digits, whitespace, and non-Latin characters

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_pascal_case` with `Zoë`, `O'Brien`, `R2-D2`, `2pac`, `"a\tb"`, and `李`
**Then** `greeting_pascal_case("Zoë")` is `HelloZoe`
**And** `greeting_pascal_case("O'Brien")` is `HelloOBrien`
**And** `greeting_pascal_case("R2-D2")` is `HelloR2D2`
**And** `greeting_pascal_case("2pac")` is `Hello2pac`
**And** `greeting_pascal_case("a\tb")` is `HelloAB`
**And** `greeting_pascal_case("李")` is `Hello`
**And** for each of these names, the result equals the `_`-separated parts of `greeting_snake_case(name)`, each with its first character uppercased, joined with no separator

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_pascal_case` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_pascal_case` and follows the README example
**Then** the import succeeds and the README example `greeting_pascal_case("Ada Lovelace")` gives `HelloAdaLovelace`
**And** `"greeting_pascal_case"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says the helper derives UpperCamelCase from the `greeting_snake_case` normalization and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_pascal_case(name: str) -> str`. It splits `greeting_snake_case(name)` on `_`, uppercases the first character of every part, and joins the parts with no separator | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_pascal_case` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_pascal_case` in the README Library section (import list, usage example, behavior sentence) | Must |

## Out of Scope

- An `nmg-smoke` CLI flag for the PascalCase form
- SCREAMING_SNAKE_CASE or other case variants
- Keeping non-ASCII letters instead of stripping or dropping them
- Changes to `greet`, `greet_many`, `greeting_slug`, `greeting_snake_case`, `greeting_camel_case`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #441 | 2026-12-03 | Initial feature spec |
