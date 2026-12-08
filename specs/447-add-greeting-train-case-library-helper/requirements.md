# Requirements: Add greeting_train_case library helper

**Issue**: #447
**Date**: 2026-12-07
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_train_case(name)` helper that returns the greeting as one Train-Case ASCII identifier
**So that** I can use each greeting as a hyphenated, capitalized name such as an HTTP-header-style key

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_train_case` starts from the existing `greeting_snake_case` result for the complete greeting (not the name alone). That result comes from NFKD decomposition, combining-mark removal and lowercasing. Every run of characters outside `a`–`z` and `0`–`9` becomes one `_`, and edge `_` are trimmed. The helper splits that result on `_`, uppercases the first character of each part and keeps the rest unchanged, then joins the parts with `-`. Characters with no ASCII base, such as `李`, act as separators.

Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. `greeting_slug`, `greeting_snake_case`, `greeting_camel_case`, `greeting_pascal_case`, and `greeting_constant_case` exist; no helper returns a Train-Case form of the greeting.

## Acceptance Criteria

### AC1: Train-Case an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_train_case` with `Ada`, `Ada Lovelace`, and ` Ada `
**Then** `greeting_train_case("Ada")` is the `str` `Hello-Ada`
**And** `greeting_train_case("Ada Lovelace")` is `Hello-Ada-Lovelace`
**And** `greeting_train_case(" Ada ")` is `Hello-Ada`

### AC2: Normalize accents, punctuation, digits, whitespace, and non-Latin characters

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_train_case` with `Zoë`, `O'Brien`, `R2-D2`, `2pac`, `"a\tb"`, and `李`
**Then** `greeting_train_case("Zoë")` is `Hello-Zoe`
**And** `greeting_train_case("O'Brien")` is `Hello-O-Brien`
**And** `greeting_train_case("R2-D2")` is `Hello-R2-D2`
**And** `greeting_train_case("2pac")` is `Hello-2pac`
**And** `greeting_train_case("a\tb")` is `Hello-A-B`
**And** `greeting_train_case("李")` is `Hello`
**And** for each of these names, `greeting_train_case(name).replace("-", "")` equals `greeting_pascal_case(name)` and `greeting_train_case(name).lower()` equals `greeting_slug(name)`

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_train_case` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_train_case` and follows the README example
**Then** the import succeeds and the README example `greeting_train_case("Ada Lovelace")` gives `Hello-Ada-Lovelace`
**And** `"greeting_train_case"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says the helper capitalizes each word of the `greeting_snake_case` normalization, joins the words with hyphens, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_train_case(name: str) -> str` that splits `greeting_snake_case(name)` on `_`, uppercases the first character of each part, keeps the rest of each part unchanged, and joins the parts with `-` | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_train_case` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_train_case` in the README Library section (import list, usage example, behavior sentence) | Must |

## Out of Scope

- An `nmg-smoke` CLI flag for the Train-Case form
- Other case variants such as dot.case
- Keeping non-ASCII letters instead of stripping or dropping them
- Changes to `greet`, `greet_many`, `greeting_slug`, `greeting_snake_case`, `greeting_camel_case`, `greeting_pascal_case`, `greeting_constant_case`, or any other existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #447 | 2026-12-07 | Initial feature spec |
