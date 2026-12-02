Feature: Return the completed greeting as binary octets

  @SCN001
  Scenario: Render greetings as space-separated binary octets
    Given the installed nmg_sdlc_smoke package
    When greeting_binary is called with Ada
    Then the result is the ten space-separated binary octets of Hello, Ada

  @SCN002
  Scenario: Render multi-byte UTF-8 characters as one octet per byte
    Given the installed nmg_sdlc_smoke package
    When greeting_binary is called with Ada, Zo U+00EB, U+674E, and O apostrophe Brien
    Then Zo U+00EB gives 11 octets ending in its two UTF-8 bytes and U+674E gives 10 octets ending in its three UTF-8 bytes
    And every token is eight binary digits and the octets decode as UTF-8 to greet of the same name

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_binary is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_binary of Hi
    Then it prints the nine binary octets of Hello, Hi and greeting_binary is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the binary octets of the complete greeting and the inherited invalid-name error
