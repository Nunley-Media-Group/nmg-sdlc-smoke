Feature: Return the completed greeting as a lowerCamelCase ASCII string

  @SCN001
  Scenario: camelCase an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_camel_case is called with Ada, Ada Lovelace, and space-padded Ada
    Then Ada gives "helloAda", Ada Lovelace gives "helloAdaLovelace", and space-padded Ada gives "helloAda"

  @SCN002
  Scenario: Normalize accents, punctuation, digits, whitespace, and non-Latin characters
    Given the names Zo e-diaeresis, O'Brien, R2-D2, 2pac, a-tab-b, and the CJK ideograph li
    When greeting_camel_case is called with each name
    Then Zo e-diaeresis gives "helloZoe", O'Brien gives "helloOBrien", R2-D2 gives "helloR2D2", 2pac gives "hello2pac", a-tab-b gives "helloAB", and the CJK ideograph li gives "hello"
    And each result equals the greeting_snake_case parts joined with every part after the first starting with its uppercased first character

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_camel_case is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_camel_case of Ada Lovelace
    Then it prints "helloAdaLovelace" and greeting_camel_case is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the greeting_snake_case-derived camelCase rule and the inherited invalid-name error
