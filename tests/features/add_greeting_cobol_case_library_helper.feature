Feature: Return the completed greeting as a COBOL-CASE ASCII string

  @SCN001
  Scenario: COBOL-case an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_cobol_case is called with Ada, Ada Lovelace, and space-padded Ada
    Then Ada gives "HELLO-ADA", Ada Lovelace gives "HELLO-ADA-LOVELACE", and space-padded Ada gives "HELLO-ADA"

  @SCN002
  Scenario: Normalize accents, punctuation, digits, whitespace, slashes, and non-Latin characters
    Given the names Zo e-diaeresis, O'Brien, R2-D2, 2pac, a-tab-b, a-slash-b, and the CJK ideograph li
    When greeting_cobol_case is called with each name
    Then Zo e-diaeresis gives "HELLO-ZOE", O'Brien gives "HELLO-O-BRIEN", R2-D2 gives "HELLO-R2-D2", 2pac gives "HELLO-2PAC", a-tab-b gives "HELLO-A-B", a-slash-b gives "HELLO-A-B", and the CJK ideograph li gives "HELLO"
    And no result starts or ends with a hyphen or contains a double hyphen
    And each result lowercased equals the greeting_slug result and with hyphens replaced by underscores equals the greeting_constant_case result

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_cobol_case is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_cobol_case of Ada Lovelace
    Then it prints "HELLO-ADA-LOVELACE" and greeting_cobol_case is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the uppercase hyphen-joined greeting_snake_case rule and the inherited invalid-name error
