Feature: Spell the completed greeting with NATO code words

  @SCN001
  Scenario: NATO spelling of an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_nato is called with Ada
    Then it returns the str "Hotel Echo Lima Lima Oscar Alfa Delta Alfa"

  @SCN002
  Scenario: Skip non-letters and match letters case-insensitively
    Given the names x2y, O'Neil, ada LOVELACE, and Ada smiling-face
    When greeting_nato is called with each name
    Then each result is the exact NATO string listed for it in AC2

  @SCN003
  Scenario: Reject non-ASCII letters
    Given the names Zo precomposed-e-diaeresis, dotless-i, and long-s
    When greeting_nato is called with each name
    Then each call raises ValueError with message greeting contains letters without NATO code words

  @SCN004
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_nato is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN005
  Scenario: Expose and document the helper
    Given the nmg_sdlc_smoke package and the README Library section
    When greeting_nato is imported from nmg_sdlc_smoke
    Then greeting_nato is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the spellings, separator, skipped characters, and both ValueError messages
