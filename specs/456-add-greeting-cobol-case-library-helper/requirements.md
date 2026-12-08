# Requirements: Add greeting_cobol_case library helper

**Issue**: #456
**Date**: 2026-12-08
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_cobol_case(name)` helper that returns the greeting as one COBOL-CASE ASCII string
**So that** I can use each greeting as an uppercase, hyphen-separated key

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_cobol_case` starts from the existing `greeting_snake_case` result for the complete greeting, not the name alone. That result is built in these steps:

- NFKD decomposition;
- removal of combining marks;
- lowercasing;
- every run of characters outside `a`–`z` and `0`–`9` becomes one `_`;
- `_` at either end is trimmed.

The helper uppercases that result and replaces every `_` with `-`. Characters that have no ASCII base, such as `李`, act as separators.

Each public helper has three parts:

- a definition in `src/nmg_sdlc_smoke/greet.py`;
- a self-aliased re-export and an `__all__` entry in `nmg_sdlc_smoke`;
- a README Library entry with an import, an example, and a prose contract line.

`greeting_slug`, `greeting_snake_case`, `greeting_camel_case`, `greeting_pascal_case`, `greeting_constant_case`, `greeting_train_case`, `greeting_dot_case`, and `greeting_path_case` already exist. No helper returns an uppercase, hyphen-separated form of the greeting.

## Acceptance Criteria

### AC1: COBOL-case an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_cobol_case` with `Ada`, `Ada Lovelace`, and ` Ada `
**Then** `greeting_cobol_case("Ada")` is the `str` `HELLO-ADA`
**And** `greeting_cobol_case("Ada Lovelace")` is `HELLO-ADA-LOVELACE`
**And** `greeting_cobol_case(" Ada ")` is `HELLO-ADA`

### AC2: Normalize accents, punctuation, digits, whitespace, slashes, and non-Latin characters

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_cobol_case` with `Zoë`, `O'Brien`, `R2-D2`, `2pac`, `"a\tb"`, `a/b`, and `李`
**Then** `greeting_cobol_case("Zoë")` is `HELLO-ZOE`
**And** `greeting_cobol_case("O'Brien")` is `HELLO-O-BRIEN`
**And** `greeting_cobol_case("R2-D2")` is `HELLO-R2-D2`
**And** `greeting_cobol_case("2pac")` is `HELLO-2PAC`
**And** `greeting_cobol_case("a\tb")` is `HELLO-A-B`
**And** `greeting_cobol_case("a/b")` is `HELLO-A-B`
**And** `greeting_cobol_case("李")` is `HELLO`
**And** for each of these names, the result neither starts nor ends with `-`, does not contain `--`, `greeting_cobol_case(name).lower()` equals `greeting_slug(name)`, and `greeting_cobol_case(name).replace("-", "_")` equals `greeting_constant_case(name)`

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_cobol_case` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_cobol_case` and follows the README example
**Then** the import succeeds and the README example `greeting_cobol_case("Ada Lovelace")` gives `HELLO-ADA-LOVELACE`
**And** `"greeting_cobol_case"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says the helper joins the uppercased words of the `greeting_snake_case` normalization with `-` and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_cobol_case(name: str) -> str` that returns `greeting_snake_case(name)` uppercased with every `_` replaced by `-` | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_cobol_case` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_cobol_case` in the README Library section (import list, usage example, behavior sentence) | Must |

## Out of Scope

- An `nmg-smoke` CLI flag for COBOL-case output
- Other case variants such as sentence or space case
- Changes to `greet`, `greet_many`, `greeting_slug`, `greeting_snake_case`, `greeting_constant_case`, `greeting_train_case`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #456 | 2026-12-08 | Initial feature spec |
