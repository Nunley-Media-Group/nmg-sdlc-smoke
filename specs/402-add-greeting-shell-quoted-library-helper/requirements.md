# Requirements: Add greeting_shell_quoted library helper

**Issue**: #402
**Date**: 2026-11-30
**Status**: Approved
**Author**: NMG

## User Story

**As a** caller of the Python greeting library
**I want** a public `greeting_shell_quoted(name)` helper that returns the completed greeting quoted for a POSIX shell
**So that** I can embed a greeting in a shell command line as a single safe argument without re-implementing the greeting or the quoting

## Background

For valid names, `greet(name)` returns `Hello, {name}`. For empty, whitespace-only, and non-string names, it raises `ValueError("name must not be blank")`.

`greeting_shell_quoted` works on the complete greeting (not the name alone), including the `Hello, ` prefix, and returns `shlex.quote(greet(name))`. Every greeting contains a comma and a space, so the result is always wrapped in single quotes. An embedded single quote is written as `'"'"'`. Shell metacharacters such as `$`, `;`, and backticks are left as they are inside the quotes. Splitting the result with `shlex.split` returns exactly the greeting as one argument.

`greeting_html_escaped` and `greeting_json` are the closest existing helpers. Each public helper has a definition in `src/nmg_sdlc_smoke/greet.py`, a self-aliased re-export and `__all__` entry in `nmg_sdlc_smoke`, and a README Library entry with an import, an example, and a prose contract line. No helper quotes the greeting for a shell.

## Acceptance Criteria

### AC1: Quote a plain greeting

**Given** the valid names `Ada` and `Zoë` (precomposed U+00EB)
**When** a caller invokes `greeting_shell_quoted` with each name
**Then** the results are the `str` values `'Hello, Ada'` and `'Hello, Zoë'`, single quotes included

### AC2: Escape embedded single quotes and keep metacharacters literal

**Given** the valid names `O'Brien`, `$HOME`, and `a;b`
**When** a caller invokes `greeting_shell_quoted` with each name
**Then** the results are `'Hello, O'"'"'Brien'`, `'Hello, $HOME'`, and `'Hello, a;b'`
**And** for each result, `shlex.split(result) == [greet(name)]`

### AC3: Preserve invalid-name behavior

**Given** the invalid names `""`, `" \t"`, `None`, and `42`
**When** a caller invokes `greeting_shell_quoted` with each one
**Then** each call raises `ValueError` with the message `name must not be blank`

### AC4: Expose and document the helper

**Given** the installed `nmg_sdlc_smoke` package and the README Library section
**When** a caller runs `from nmg_sdlc_smoke import greeting_shell_quoted` and follows the README example
**Then** the import succeeds and the README example `greeting_shell_quoted("Ada")` gives `'Hello, Ada'`
**And** `"greeting_shell_quoted"` is listed in `nmg_sdlc_smoke.__all__` alongside every previously listed name
**And** the README says that it returns `shlex.quote` of the complete greeting, including the `Hello, ` prefix, and inherits `ValueError("name must not be blank")`

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Add `greeting_shell_quoted(name: str) -> str` returning `shlex.quote(greet(name))` | Must |
| FR2 | Raise `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names | Must |
| FR3 | Re-export `greeting_shell_quoted` from the `nmg_sdlc_smoke` package with a self-alias and list it in `__all__` without removing existing exports | Must |
| FR4 | Document `greeting_shell_quoted` in the README Library section (import list, usage example, behavior sentence) | Should |

## Out of Scope

- A `nmg-smoke` CLI flag or option that prints the quoted greeting
- Windows `cmd.exe` or PowerShell quoting
- Quoting the name alone, or unquoting or splitting helpers
- Changes to `greet` or any existing helper

## Change History

| Issue | Date | Summary |
|-------|------|---------|
| #402 | 2026-11-30 | Initial feature spec |
