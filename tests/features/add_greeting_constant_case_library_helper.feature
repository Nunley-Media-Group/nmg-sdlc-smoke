Feature: Return the completed greeting as a CONSTANT_CASE ASCII string

  @SCN001
  Scenario: CONSTANT_CASE an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_constant_case is called with Ada, Ada Lovelace, and space-padded Ada
    Then Ada gives "HELLO_ADA", Ada Lovelace gives "HELLO_ADA_LOVELACE", and space-padded Ada gives "HELLO_ADA"

  @SCN002
  Scenario: Normalize accents, punctuation, digits, whitespace, and non-Latin characters
    Given the names Zo e-diaeresis, O'Brien, R2-D2, 2pac, a-tab-b, and the CJK ideograph li
    When greeting_constant_case is called with each name
    Then Zo e-diaeresis gives "HELLO_ZOE", O'Brien gives "HELLO_O_BRIEN", R2-D2 gives "HELLO_R2_D2", 2pac gives "HELLO_2PAC", a-tab-b gives "HELLO_A_B", and the CJK ideograph li gives "HELLO"
    And each result equals the uppercased greeting_snake_case result

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_constant_case is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_constant_case of Ada Lovelace
    Then it prints "HELLO_ADA_LOVELACE" and greeting_constant_case is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the uppercased greeting_snake_case rule and the inherited invalid-name error
