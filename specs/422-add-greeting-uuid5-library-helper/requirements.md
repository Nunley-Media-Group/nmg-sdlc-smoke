# Requirements: Add greeting_uuid5 library helper

**Issue**: #422
**Date**: 2026-12-03
**Status**: Approved
**Author**: NMG

## User Story

**As a** Python caller of the `nmg_sdlc_smoke` library
**I want** a public `greeting_uuid5(name)` helper that returns a name-based UUID for the greeting
**So that** I can get a stable, deterministic identifier for each greeting

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

A version-5 UUID is derived by SHA-1 hashing a namespace UUID together with a name, so the same input always gives the same UUID. `greeting_uuid5` uses the standard URL namespace (`uuid.NAMESPACE_URL`) and the complete greeting (not the name alone), including the `Hello, ` prefix, as the name, and returns the canonical lowercase, hyphenated 36-character string form.

Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No UUID helper exists.

## Acceptance Criteria

### AC1: Return the UUID5 of an ASCII greeting

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_uuid5` with `Ada` and with `R2-D2`
**Then** `greeting_uuid5("Ada")` is the `str` `088ae7fb-68a3-5967-9be2-ac26c7c30231`
**And** `greeting_uuid5("R2-D2")` is the `str` `b7c2ecf6-7a8f-5295-b181-765fc378f457`

### AC2: Handle non-ASCII names and return a canonical version-5 UUID

**Given** the installed `nmg_sdlc_smoke` package
**When** a caller invokes `greeting_uuid5("Zoë")`
**Then** it returns exactly `b51e61ea-a172-5ac8-8146-327774e2705d`
**And** for each of `Ada`, `R2-D2`, `Zoë`, and `Mary Ann` the result is 36 characters long, lowercase, and `uuid.UUID(result).version == 5`
**And** the result equals `str(uuid.uuid5(uuid.NAMESPACE_URL, greet(name)))`

### AC3: Results are deterministic and distinct per name

**Given** the names `Ada` and `Ada ` (trailing space)
**When** a caller invokes `greeting_uuid5` twice with `Ada` and once with `Ada `
**Then** both `Ada` calls return the same string
**And** the `Ada ` result differs from the `Ada` result

### AC4: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_uuid5` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC5: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_uuid5` and follows the README example
**Then** the import succeeds and the README example `greeting_uuid5("Ada")` gives `088ae7fb-68a3-5967-9be2-ac26c7c30231`
**And** `"greeting_uuid5"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says the helper returns the version-5 UUID of the complete greeting in the URL namespace as a lowercase hyphenated string, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_uuid5(name: str) -> str` returning `str(uuid.uuid5(uuid.NAMESPACE_URL, greet(name)))` | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_uuid5` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_uuid5` in the README Library section (import list, usage example, behavior sentence) | Must |

## Out of Scope

- Other UUID versions (UUID1, UUID3, UUID4) or a caller-selectable namespace
- Returning a `uuid.UUID` object instead of a string
- A `nmg-smoke` CLI flag for the UUID form
- Changes to `greet`, `greet_many`, or any existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #422 | 2026-12-03 | Initial feature spec |
