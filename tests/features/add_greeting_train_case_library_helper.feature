Feature: Return the completed greeting as a Train-Case ASCII string

  @SCN001
  Scenario: Train-Case an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_train_case is called with Ada, Ada Lovelace, and space-padded Ada
    Then Ada gives "Hello-Ada", Ada Lovelace gives "Hello-Ada-Lovelace", and space-padded Ada gives "Hello-Ada"

  @SCN002
  Scenario: Normalize accents, punctuation, digits, whitespace, and non-Latin characters
    Given the names Zo e-diaeresis, O'Brien, R2-D2, 2pac, a-tab-b, and the CJK ideograph li
    When greeting_train_case is called with each name
    Then Zo e-diaeresis gives "Hello-Zoe", O'Brien gives "Hello-O-Brien", R2-D2 gives "Hello-R2-D2", 2pac gives "Hello-2pac", a-tab-b gives "Hello-A-B", and the CJK ideograph li gives "Hello"
    And each result without hyphens equals the greeting_pascal_case result and each lowercased result equals the greeting_slug result

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_train_case is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_train_case of Ada Lovelace
    Then it prints "Hello-Ada-Lovelace" and greeting_train_case is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the hyphen-joined capitalized greeting_snake_case rule and the inherited invalid-name error
