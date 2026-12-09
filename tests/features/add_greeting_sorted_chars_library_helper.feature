Feature: Return the completed greeting's characters sorted by code point

  @SCN001
  Scenario: Sorted characters of an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_sorted_chars is called with Ada
    Then it returns the str " ,AHadello"

  @SCN002
  Scenario: Duplicates kept and digits and spaces ordered by code point
    Given the names Ada Lovelace and x2y
    When greeting_sorted_chars is called with each name
    Then the results are "  ,AHLaacdeeellloov" and " ,2Helloxy" respectively

  @SCN003
  Scenario: Non-ASCII characters and combining marks without normalization
    Given the names Zo precomposed-e-diaeresis and Zoe combining-diaeresis
    When greeting_sorted_chars is called with each name
    Then the precomposed letter and the combining mark each sort last as their own code points
    And the two results are not equal

  @SCN004
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_sorted_chars is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN005
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_sorted_chars of Ada
    Then it prints " ,AHadello" and greeting_sorted_chars is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the code-point sort rule, kept duplicates, the lack of normalization, and the inherited invalid-name error
