Feature: Return the completed greeting with ASCII vowels removed

  @SCN001
  Scenario: Remove vowels from an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_without_vowels is called with Ada, Mary Ann, and R2-D2
    Then Ada gives "Hll, d", Mary Ann gives "Hll, Mry nn", and R2-D2 gives "Hll, R2-D2"

  @SCN002
  Scenario: Keep y and non-ASCII letters, and allow an empty name part
    Given the names Zo e-diaeresis, Yuri, and Aeiou
    When greeting_without_vowels is called with each name
    Then Zo e-diaeresis gives "Hll, Z" followed by e-diaeresis, Yuri gives "Hll, Yr", and Aeiou gives "Hll, " with a trailing space
    And each result equals greet of the name with every ASCII vowel removed

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_without_vowels is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_without_vowels of Ada
    Then it prints "Hll, d" and greeting_without_vowels is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents removal of the ten ASCII vowels from the complete greeting and the inherited invalid-name error
