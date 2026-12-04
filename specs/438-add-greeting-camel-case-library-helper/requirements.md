# Requirements: Add greeting_camel_case library helper

**Issue**: #438
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_camel_case(name)` helper that returns the greeting as one lowerCamelCase ASCII identifier
**So that** I can use each greeting as a camelCase identifier

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_camel_case` starts from the existing `greeting_snake_case` result for the complete greeting (not the name alone). That result comes from NFKD decomposition, combining-mark removal and lowercasing. Every run of characters outside `a`–`z` and `0`–`9` becomes one `_`, and edge `_` are trimmed. The helper splits that result on `_`, keeps the first part unchanged, uppercases the first character of each later part, and joins the parts with no separator. Characters with no ASCII base, such as `李`, act as separators.

Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper returns a camelCase form of the greeting.

## Acceptance Criteria

### AC1: camelCase an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_camel_case` with `Ada`, `Ada Lovelace`, and ` Ada `
**Then** `greeting_camel_case("Ada")` is the `str` `helloAda`
**And** `greeting_camel_case("Ada Lovelace")` is `helloAdaLovelace`
**And** `greeting_camel_case(" Ada ")` is `helloAda`

### AC2: Normalize accents, punctuation, digits, whitespace, and non-Latin characters

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_camel_case` with `Zoë`, `O'Brien`, `R2-D2`, `2pac`, `"a\tb"`, and `李`
**Then** `greeting_camel_case("Zoë")` is `helloZoe`
**And** `greeting_camel_case("O'Brien")` is `helloOBrien`
**And** `greeting_camel_case("R2-D2")` is `helloR2D2`
**And** `greeting_camel_case("2pac")` is `hello2pac`
**And** `greeting_camel_case("a\tb")` is `helloAB`
**And** `greeting_camel_case("李")` is `hello`
**And** for each of these names, the result equals the `_`-separated parts of `greeting_snake_case(name)`: the first part unchanged, each later part with its first character uppercased, joined with no separator

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_camel_case` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_camel_case` and follows the README example
**Then** the import succeeds and the README example `greeting_camel_case("Ada Lovelace")` gives `helloAdaLovelace`
**And** `"greeting_camel_case"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says the helper derives lowerCamelCase from the `greeting_snake_case` normalization and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_camel_case(name: str) -> str`. It splits `greeting_snake_case(name)` on `_`, keeps the first part unchanged, uppercases the first character of each later part, and joins the parts with no separator | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_camel_case` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_camel_case` in the README Library section (import list, usage example, behavior sentence) | Must |

## Out of Scope

- An `nmg-smoke` CLI flag for the camelCase form
- PascalCase, SCREAMING_SNAKE_CASE, or kebab-case variants
- Keeping non-ASCII letters instead of stripping or dropping them
- Changes to `greet`, `greet_many`, `greeting_slug`, `greeting_snake_case`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #438 | 2026-12-03 | Initial feature spec |
