Feature: Return the completed greeting with its words reversed

  @SCN001
  Scenario: Reverse the word order of a greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_reversed_words is called with Ada and Mary Ann
    Then Ada gives Ada Hello, and Mary Ann gives Ann Mary Hello,

  @SCN002
  Scenario: Collapse whitespace runs and preserve characters within words
    Given the installed nmg_sdlc_smoke package
    When greeting_reversed_words is called with Ada space space tab space Lovelace, U+674E space U+5C0F U+9F99, Ada, Mary Ann, and O apostrophe Brien
    Then the whitespace-run name gives Lovelace Ada Hello, and the CJK name gives its words reversed with characters kept in order
    And every result is the reversed greeting_words of the same name joined by single spaces

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_reversed_words is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_reversed_words of Mary Ann
    Then it prints Ann Mary Hello, and greeting_reversed_words is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the reversed words of the complete greeting and the inherited invalid-name error
