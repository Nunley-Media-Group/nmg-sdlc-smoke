# Requirements: Add greeting_snake_case library helper

**Issue**: #435
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_snake_case(name)` helper that returns the greeting as lowercase ASCII words joined by underscores
**So that** I can use each greeting as a snake_case identifier

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_snake_case` applies the same normalization as the existing `greeting_slug` to the complete greeting (not the name alone), but joins with `_` instead of `-`. It NFKD-decomposes the greeting, drops combining marks, lowercases it, replaces every run of characters outside `a`–`z` and `0`–`9` with a single `_`, and strips leading and trailing `_`. Characters with no ASCII base, such as `李`, act as separators.

Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper returns an underscore-joined form of the greeting.

## Acceptance Criteria

### AC1: Snake-case an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_snake_case` with `Ada`, `Ada Lovelace`, and ` Ada `
**Then** `greeting_snake_case("Ada")` is the `str` `hello_ada`
**And** `greeting_snake_case("Ada Lovelace")` is `hello_ada_lovelace`
**And** `greeting_snake_case(" Ada ")` is `hello_ada`

### AC2: Normalize accents, punctuation, whitespace, and non-Latin characters

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_snake_case` with `Zoë`, `O'Brien`, `R2-D2`, `"a\tb"`, and `李`
**Then** `greeting_snake_case("Zoë")` is `hello_zoe`
**And** `greeting_snake_case("O'Brien")` is `hello_o_brien`
**And** `greeting_snake_case("R2-D2")` is `hello_r2_d2`
**And** `greeting_snake_case("a\tb")` is `hello_a_b`
**And** `greeting_snake_case("李")` is `hello`
**And** for each of these names the result equals `greeting_slug(name)` with every `-` replaced by `_`

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_snake_case` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_snake_case` and follows the README example
**Then** the import succeeds and the README example `greeting_snake_case("Ada Lovelace")` gives `hello_ada_lovelace`
**And** `"greeting_snake_case"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says the helper applies the `greeting_slug` normalization with `_` as the separator and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_snake_case(name: str) -> str` returning the complete greeting NFKD-decomposed, with combining marks removed, lowercased, each run of characters outside `[a-z0-9]` replaced by one `_`, and leading/trailing `_` stripped | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_snake_case` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_snake_case` in the README Library section (import list, usage example, behavior sentence) | Must |

## Out of Scope

- An `nmg-smoke` CLI flag for the snake_case form
- Keeping non-ASCII letters (for example `hello_zoë`) instead of stripping or dropping them
- Other case styles such as camelCase, PascalCase, or SCREAMING_SNAKE_CASE
- A caller-selectable separator
- Changes to `greet`, `greet_many`, `greeting_slug`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #435 | 2026-12-03 | Initial feature spec |
