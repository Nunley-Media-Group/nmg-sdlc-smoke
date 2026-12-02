# Requirements: Add greeting_reversed_words library helper

**Issue**: #414
**Date**: 2026-12-02
**Status**: Approved
**Author**: NMG

## User Story

**As a** caller of the Python greeting library
**I want** a public `greeting_reversed_words(name)` helper that returns the completed greeting's words in reverse order
**So that** I can get a word-reversed greeting without re-implementing the greeting or the word splitting

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_reversed_words` works on the complete greeting (not the name alone), including the `Hello,` word. It splits the greeting on runs of whitespace with `str.split()` (the same split as `greeting_words`), reverses the word order, and joins the words with a single ASCII space: `" ".join(reversed(greet(name).split()))`. Characters inside each word keep their original order, and the result has no leading or trailing whitespace.

The closest existing helpers are `greeting_words`, `greeting_last_word`, and `greeting_reversed` (which reverses characters, not words). Each public helper has three parts: a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper returns the greeting's words in reverse order.

## Acceptance Criteria

### AC1: Reverse the word order of a greeting

**Given** the valid names `Ada` and `Mary Ann`
**When** a caller invokes `greeting_reversed_words` with each name
**Then** `greeting_reversed_words("Ada")` is the `str` `Ada Hello,`
**And** `greeting_reversed_words("Mary Ann")` is the `str` `Ann Mary Hello,`

### AC2: Collapse whitespace runs and preserve characters within words

**Given** the valid names `"Ada  \t Lovelace"` and `"李 小龙"` (U+674E, space, U+5C0F U+9F99)
**When** a caller invokes `greeting_reversed_words` with each name
**Then** `greeting_reversed_words("Ada  \t Lovelace")` is `Lovelace Ada Hello,`
**And** `greeting_reversed_words("李 小龙")` is `小龙 李 Hello,`
**And** for each of `Ada`, `Mary Ann`, `O'Brien`, and `李 小龙`, `greeting_reversed_words(name).split()` equals `list(reversed(greeting_words(name)))` and the result equals `" ".join(greeting_reversed_words(name).split())`

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_reversed_words` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_reversed_words` and follows the README example
**Then** the import succeeds and the README example `greeting_reversed_words("Mary Ann")` gives `Ann Mary Hello,`
**And** `"greeting_reversed_words"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says that it returns the whitespace-separated words of the complete greeting, including `Hello,`, in reverse order joined by single spaces as a `str`, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_reversed_words(name: str) -> str` returning `" ".join(reversed(greet(name).split()))` | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_reversed_words` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_reversed_words` in the README Library section (import list, usage example, behavior sentence) | Should |

## Out of Scope

- A `nmg-smoke` CLI flag or option that prints the word-reversed greeting
- Returning a list, preserving original whitespace, or a configurable separator
- Reversing characters within words
- Changes to `greet`, `greeting_words`, or any existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #414 | 2026-12-02 | Initial feature spec |
