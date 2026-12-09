Feature: Return the overlapping two-character bigrams of the completed greeting

  @SCN001
  Scenario: Bigrams of an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_bigrams is called with Ada
    Then it returns the list "He", "el", "ll", "lo", "o,", ", ", " A", "Ad", "da"

  @SCN002
  Scenario: Length and slice equivalence for multi-word, accented, and padded names
    Given the names Ada Lovelace, Zo e-diaeresis, and two-space-padded Ada
    When greeting_bigrams is called with each name
    Then each result is a list of two-character strings one shorter than the greeting
    And each element equals the greeting slice of two characters at its index
    And the Zo e-diaeresis result ends with "o" e-diaeresis

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_bigrams is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_bigrams of Ada
    Then it prints the bigram list of "Hello, Ada" and greeting_bigrams is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the overlapping two-character rule and the inherited invalid-name error
