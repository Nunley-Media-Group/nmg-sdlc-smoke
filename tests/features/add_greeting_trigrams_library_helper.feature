Feature: Return the overlapping three-character trigrams of the completed greeting

  @SCN001
  Scenario: Trigrams of an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_trigrams is called with Ada
    Then it returns the list "Hel", "ell", "llo", "lo,", "o, ", ", A", " Ad", "Ada"

  @SCN002
  Scenario: Length and slice equivalence for multi-word, accented, and padded names
    Given the names Ada Lovelace, Zo e-diaeresis, and two-space-padded Ada
    When greeting_trigrams is called with each name
    Then each result is a list of three-character strings two shorter than the greeting
    And each element equals the greeting slice of three characters at its index
    And the Zo e-diaeresis result ends with "Zo" e-diaeresis

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_trigrams is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_trigrams of Ada
    Then it prints the trigram list of "Hello, Ada" and greeting_trigrams is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the overlapping three-character rule and the inherited invalid-name error
