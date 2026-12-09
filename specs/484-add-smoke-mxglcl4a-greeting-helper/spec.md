# Add the smoke_mxglcl4a greeting helper

**Issue**: #484
**Status**: Approved

## Goal

Add a public library function `greeting_smoke_mxglcl4a(name: str) -> str` to `nmg_sdlc_smoke` that returns the greeting for `name` (the text `greet(name)` returns) followed by ` [mxglcl4a]`.

## Non-goals

- No CLI flag or change to `nmg-smoke` output.
- No change to `greet` or to any other greeting helper.
- No new validation: invalid names raise whatever `greet` raises.

## Acceptance Criteria

### AC1: Suffixed greeting

```gherkin
@SCN001
Scenario: Suffixed greeting
  Given the name "Ada"
  When greeting_smoke_mxglcl4a is called with that name
  Then it returns the same text as greet for that name followed by " [mxglcl4a]"
```

## Tests

- AC1: `tests/features/add_the_smoke_mxglcl4a_greeting_helper.feature`, implemented by `tests/features/steps/test_greeting_smoke_mxglcl4a_steps.py`.
