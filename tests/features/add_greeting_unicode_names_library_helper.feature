Feature: Return the Unicode character names of the completed greeting

  @SCN001
  Scenario: Return the Unicode name of every code point in the greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_unicode_names is called with Ada, Zo U+00EB, U+674E U+96F7, and U+1F600
    Then each result is a list of str starting with the names of H, e, l, l, o, comma, and space
    And the remaining names match each name's characters, ending with GRINNING FACE for U+1F600
    And each result has one entry per character of the greeting

  @SCN002
  Scenario: Apply no normalization
    Given the installed nmg_sdlc_smoke package
    When greeting_unicode_names is called with Zoe U+0308
    Then the last two entries are LATIN SMALL LETTER E and COMBINING DIAERESIS
    And the result has 11 entries while the precomposed spelling has 10

  @SCN003
  Scenario: Use a placeholder for code points without a name
    Given the installed nmg_sdlc_smoke package
    When greeting_unicode_names is called with A U+0001 B and with A U+0378
    Then neither call raises
    And A U+0001 B gives U+0001 between LATIN CAPITAL LETTER A and LATIN CAPITAL LETTER B
    And A U+0378 ends with U+0378

  @SCN004
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_unicode_names is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN005
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints the last entry of greeting_unicode_names of Ada
    Then it prints LATIN SMALL LETTER A and greeting_unicode_names is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents one name per code point of the complete greeting, the U+XXXX placeholder, no normalization, and the inherited invalid-name error
