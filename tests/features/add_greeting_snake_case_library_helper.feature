Feature: Return the completed greeting as a lowercase ASCII snake_case string

  @SCN001
  Scenario: Snake-case an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_snake_case is called with Ada, Ada Lovelace, and space-padded Ada
    Then Ada gives "hello_ada", Ada Lovelace gives "hello_ada_lovelace", and space-padded Ada gives "hello_ada"

  @SCN002
  Scenario: Normalize accents, punctuation, whitespace, and non-Latin characters
    Given the names Zo e-diaeresis, O'Brien, R2-D2, a-tab-b, and the CJK ideograph li
    When greeting_snake_case is called with each name
    Then Zo e-diaeresis gives "hello_zoe", O'Brien gives "hello_o_brien", R2-D2 gives "hello_r2_d2", a-tab-b gives "hello_a_b", and the CJK ideograph li gives "hello"
    And each result equals greeting_slug of the name with every hyphen replaced by an underscore

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_snake_case is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_snake_case of Ada Lovelace
    Then it prints "hello_ada_lovelace" and greeting_snake_case is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the greeting_slug normalization with an underscore separator and the inherited invalid-name error
