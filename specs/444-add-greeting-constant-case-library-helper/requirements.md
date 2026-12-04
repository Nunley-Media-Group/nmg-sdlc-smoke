# Requirements: Add greeting_constant_case library helper

**Issue**: #444
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_constant_case(name)` helper that returns the greeting as one CONSTANT_CASE (SCREAMING_SNAKE_CASE) ASCII identifier
**So that** I can use each greeting as an uppercase constant name

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_constant_case` starts from the existing `greeting_snake_case` result for the complete greeting (not the name alone). That result comes from NFKD decomposition, combining-mark removal and lowercasing. Every run of characters outside `a`–`z` and `0`–`9` becomes one `_`, and edge `_` are trimmed. The helper uppercases that result. Characters with no ASCII base, such as `李`, act as separators.

Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. `greeting_snake_case`, `greeting_camel_case`, and `greeting_pascal_case` exist; no helper returns a CONSTANT_CASE form of the greeting.

## Acceptance Criteria

### AC1: CONSTANT_CASE an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_constant_case` with `Ada`, `Ada Lovelace`, and ` Ada `
**Then** `greeting_constant_case("Ada")` is the `str` `HELLO_ADA`
**And** `greeting_constant_case("Ada Lovelace")` is `HELLO_ADA_LOVELACE`
**And** `greeting_constant_case(" Ada ")` is `HELLO_ADA`

### AC2: Normalize accents, punctuation, digits, whitespace, and non-Latin characters

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_constant_case` with `Zoë`, `O'Brien`, `R2-D2`, `2pac`, `"a\tb"`, and `李`
**Then** `greeting_constant_case("Zoë")` is `HELLO_ZOE`
**And** `greeting_constant_case("O'Brien")` is `HELLO_O_BRIEN`
**And** `greeting_constant_case("R2-D2")` is `HELLO_R2_D2`
**And** `greeting_constant_case("2pac")` is `HELLO_2PAC`
**And** `greeting_constant_case("a\tb")` is `HELLO_A_B`
**And** `greeting_constant_case("李")` is `HELLO`
**And** for each of these names, the result equals `greeting_snake_case(name).upper()`

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_constant_case` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_constant_case` and follows the README example
**Then** the import succeeds and the README example `greeting_constant_case("Ada Lovelace")` gives `HELLO_ADA_LOVELACE`
**And** `"greeting_constant_case"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says the helper uppercases the `greeting_snake_case` normalization and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_constant_case(name: str) -> str` returning `greeting_snake_case(name).upper()` | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_constant_case` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_constant_case` in the README Library section (import list, usage example, behavior sentence) | Must |

## Out of Scope

- An `nmg-smoke` CLI flag for the CONSTANT_CASE form
- Other case variants such as dot.case or Train-Case
- Keeping non-ASCII letters instead of stripping or dropping them
- Changes to `greet`, `greet_many`, `greeting_slug`, `greeting_snake_case`, `greeting_camel_case`, `greeting_pascal_case`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #444 | 2026-12-03 | Initial feature spec |
