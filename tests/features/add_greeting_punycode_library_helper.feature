Feature: Return the completed greeting encoded with Punycode

  @SCN001
  Scenario: Encode greetings with Punycode
    Given the installed nmg_sdlc_smoke package
    When greeting_punycode is called with Ada, with Zo U+00EB, and with U+674E
    Then the results are Hello, Ada-, Hello, Zo-34a, and Hello, -045o as ASCII strings

  @SCN002
  Scenario: Round-trip to the original greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_punycode results for Ada, Zo U+00EB, U+674E, and O apostrophe Brien are decoded with the punycode codec
    Then each decoded text equals greet of the same name

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_punycode is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_punycode of Zo U+00EB
    Then it prints Hello, Zo-34a and greeting_punycode is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the Punycode encoding of the complete greeting and the inherited invalid-name error
