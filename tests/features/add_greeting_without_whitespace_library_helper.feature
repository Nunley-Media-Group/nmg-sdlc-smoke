Feature: Return the completed greeting with all whitespace removed

  @SCN001
  Scenario: Remove spaces from an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_without_whitespace is called with Ada, Mary Ann, and space-padded Ada
    Then Ada gives "Hello,Ada", Mary Ann gives "Hello,MaryAnn", and space-padded Ada gives "Hello,Ada"

  @SCN002
  Scenario: Remove all Unicode whitespace and keep other characters
    Given the names a-tab-b-newline-c, Ana no-break-space Lu, Zo e-diaeresis, and O'Brien
    When greeting_without_whitespace is called with each name
    Then a-tab-b-newline-c gives "Hello,abc", Ana no-break-space Lu gives "Hello,AnaLu", Zo e-diaeresis gives "Hello,Zo" followed by e-diaeresis, and O'Brien gives "Hello,O'Brien"
    And each result equals greet of the name with every whitespace character removed

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_without_whitespace is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_without_whitespace of Ada
    Then it prints "Hello,Ada" and greeting_without_whitespace is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents removal of all whitespace from the complete greeting and the inherited invalid-name error
