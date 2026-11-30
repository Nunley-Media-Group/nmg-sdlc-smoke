Feature: Return the UTF-8 byte length of the completed greeting

  @SCN001
  Scenario: Return the UTF-8 byte length of the greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_utf8_length is called with Ada, Zo U+00EB, U+674E U+96F7, Ada space U+1F600, and U+1F600
    Then the results are 10, then 11, then 13, then 15, then 11
    And each result is an int equal to the length of the UTF-8 encoded greeting

  @SCN002
  Scenario: Apply no Unicode normalization
    Given the installed nmg_sdlc_smoke package
    When greeting_utf8_length is called with Zoe U+0308
    Then the result is 12, which differs from the precomposed result 11

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_utf8_length is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_utf8_length of Ada
    Then it prints 10 and greeting_utf8_length is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the UTF-8 byte count of the complete greeting, no normalization, and the inherited invalid-name error
