Feature: Return the UTF-32 code-unit length of the completed greeting

  @SCN001
  Scenario: Return the UTF-32 code-unit length of the greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_utf32_length is called with Ada, Zo U+00EB, U+674E U+96F7, Ada space U+1F600, and U+1F600
    Then the results are 10, then 10, then 9, then 12, then 8
    And each result is an int equal to the UTF-32-LE encoded greeting length divided by 4

  @SCN002
  Scenario: Count supplementary characters as one unit and apply no normalization
    Given the installed nmg_sdlc_smoke package
    When greeting_utf32_length is called with U+1F600 and with Zoe U+0308
    Then U+1F600 gives 8, which differs from the UTF-16 length 9
    And Zoe U+0308 gives 11, which differs from the precomposed result 10

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_utf32_length is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_utf32_length of Ada
    Then it prints 10 and greeting_utf32_length is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the UTF-32 code-unit count of the complete greeting, no byte-order mark, no normalization, and the inherited invalid-name error
