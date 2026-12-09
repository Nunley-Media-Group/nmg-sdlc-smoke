# File: tests/features/add_the_smoke_mxglcl4a_greeting_helper.feature
# Generated from: specs/484-add-smoke-mxglcl4a-greeting-helper/spec.md
Feature: Add the smoke_mxglcl4a greeting helper
  As a maintainer exercising nmg-sdlc against this disposable Python host
  I want a greeting_smoke_mxglcl4a(name) library function
  So that callers get the greeting followed by the mxglcl4a marker

  @SCN001
  Scenario: Suffixed greeting
    Given the name "Ada"
    When greeting_smoke_mxglcl4a is called with that name
    Then it returns the same text as greet for that name followed by " [mxglcl4a]"
