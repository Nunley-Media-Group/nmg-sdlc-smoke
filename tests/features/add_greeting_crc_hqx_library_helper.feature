Feature: Return the CRC-CCITT checksum of the completed greeting

  @SCN001
  Scenario: Return the CRC-CCITT checksum of the greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_crc_hqx is called with Ada, Zo U+00EB, U+674E U+96F7, and Ada space U+1F600
    Then the results are 30200, then 23782, then 27226, then 59236
    And each result is an int between 0 and 65535 equal to binascii crc_hqx of the UTF-8 greeting with initial value 0

  @SCN002
  Scenario: Apply no Unicode normalization
    Given the installed nmg_sdlc_smoke package
    When greeting_crc_hqx is called with Zoe U+0308
    Then the result is 61560, which differs from the precomposed result 23782

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_crc_hqx is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_crc_hqx of Ada
    Then it prints 30200 and greeting_crc_hqx is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the CRC-CCITT XMODEM 0 to 65535 result, no normalization, and the inherited invalid-name error
