Feature: Return the completed greeting as an UpperCamelCase ASCII string

  @SCN001
  Scenario: PascalCase an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_pascal_case is called with Ada, Ada Lovelace, and space-padded Ada
    Then Ada gives "HelloAda", Ada Lovelace gives "HelloAdaLovelace", and space-padded Ada gives "HelloAda"

  @SCN002
  Scenario: Normalize accents, punctuation, digits, whitespace, and non-Latin characters
    Given the names Zo e-diaeresis, O'Brien, R2-D2, 2pac, a-tab-b, and the CJK ideograph li
    When greeting_pascal_case is called with each name
    Then Zo e-diaeresis gives "HelloZoe", O'Brien gives "HelloOBrien", R2-D2 gives "HelloR2D2", 2pac gives "Hello2pac", a-tab-b gives "HelloAB", and the CJK ideograph li gives "Hello"
    And each result equals the greeting_snake_case parts joined with every part starting with its uppercased first character

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_pascal_case is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_pascal_case of Ada Lovelace
    Then it prints "HelloAdaLovelace" and greeting_pascal_case is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the greeting_snake_case-derived PascalCase rule and the inherited invalid-name error
