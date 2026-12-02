Feature: Return the completed greeting as octal values

  @SCN001
  Scenario: Render greetings as space-separated octal octets
    Given the installed nmg_sdlc_smoke package
    When greeting_octal is called with Ada
    Then the result is the ten space-separated octal values of Hello, Ada

  @SCN002
  Scenario: Render multi-byte UTF-8 characters as one octal value per byte
    Given the installed nmg_sdlc_smoke package
    When greeting_octal is called with Ada, Zo U+00EB, U+674E, and O apostrophe Brien
    Then Zo U+00EB gives 11 values ending in its two UTF-8 bytes and U+674E gives 10 values ending in its three UTF-8 bytes
    And every token is three octal digits and the values decode as UTF-8 to greet of the same name

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_octal is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_octal of Hi
    Then it prints the nine octal values of Hello, Hi and greeting_octal is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the octal values of the complete greeting and the inherited invalid-name error
