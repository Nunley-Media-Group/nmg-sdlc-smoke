Feature: Return the sum of the Unicode code points of the completed greeting

  @SCN001
  Scenario: Sum of an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_codepoint_sum is called with Ada
    Then it returns the int 838

  @SCN002
  Scenario: Multi-word and non-ASCII names without normalization
    Given the names Ada Lovelace, Zo precomposed-e-diaeresis, and Zoe combining-diaeresis
    When greeting_codepoint_sum is called with each name
    Then each result is an int equal to the sum of greeting_codepoints for that name
    And the results are 1681, 1012, and 1654 respectively

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_codepoint_sum is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_codepoint_sum of Ada
    Then it prints 838 and greeting_codepoint_sum is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the sum rule, the lack of normalization, and the inherited invalid-name error
