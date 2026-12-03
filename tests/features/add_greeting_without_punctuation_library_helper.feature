Feature: Return the completed greeting with ASCII punctuation removed

  @SCN001
  Scenario: Remove punctuation from an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_without_punctuation is called with Ada, Mary Ann, R2-D2, and O'Brien
    Then Ada gives "Hello Ada", Mary Ann gives "Hello Mary Ann", R2-D2 gives "Hello R2D2", and O'Brien gives "Hello OBrien"

  @SCN002
  Scenario: Keep whitespace and non-ASCII characters, and allow an empty name part
    Given the names Zo e-diaeresis, inverted-exclamation Ana exclamation, and exclamation-question-period
    When greeting_without_punctuation is called with each name
    Then Zo e-diaeresis gives "Hello Zo" followed by e-diaeresis, the inverted-exclamation name gives "Hello " followed by inverted-exclamation and "Ana", and exclamation-question-period gives "Hello " with a trailing space
    And each result equals greet of the name with every ASCII punctuation character removed

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_without_punctuation is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_without_punctuation of Ada
    Then it prints "Hello Ada" and greeting_without_punctuation is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents removal of ASCII punctuation from the complete greeting and the inherited invalid-name error
