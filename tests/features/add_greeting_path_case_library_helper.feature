Feature: Return the completed greeting as a path/case ASCII string

  @SCN001
  Scenario: Path-case an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_path_case is called with Ada, Ada Lovelace, and space-padded Ada
    Then Ada gives "hello/ada", Ada Lovelace gives "hello/ada/lovelace", and space-padded Ada gives "hello/ada"

  @SCN002
  Scenario: Normalize accents, punctuation, digits, whitespace, slashes, and non-Latin characters
    Given the names Zo e-diaeresis, O'Brien, R2-D2, 2pac, a-tab-b, a-slash-b, and the CJK ideograph li
    When greeting_path_case is called with each name
    Then Zo e-diaeresis gives "hello/zoe", O'Brien gives "hello/o/brien", R2-D2 gives "hello/r2/d2", 2pac gives "hello/2pac", a-tab-b gives "hello/a/b", a-slash-b gives "hello/a/b", and the CJK ideograph li gives "hello"
    And no result starts or ends with a slash or contains a double slash
    And each result with slashes replaced by underscores equals the greeting_snake_case result and with slashes replaced by dots equals the greeting_dot_case result

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_path_case is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_path_case of Ada Lovelace
    Then it prints "hello/ada/lovelace" and greeting_path_case is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the slash-joined greeting_snake_case rule and the inherited invalid-name error
