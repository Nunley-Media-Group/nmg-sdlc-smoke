Feature: Encode the completed greeting as Morse code

  @SCN001
  Scenario: Morse encoding of an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_morse is called with Ada
    Then it returns the str ".... . .-.. .-.. --- --..-- / .- -.. .-"

  @SCN002
  Scenario: Multiple words, digits, punctuation, and whitespace runs
    Given the names Ada Lovelace, x2y, O'Neil, and Ada space-tab-space Lovelace
    When greeting_morse is called with each name
    Then each result is the exact Morse string listed for it in AC2
    And the whitespace-run name gives the same result as Ada Lovelace

  @SCN003
  Scenario: Reject characters without a Morse code
    Given the names Zo precomposed-e-diaeresis, Ada smiling-face, dotless-i, and long-s
    When greeting_morse is called with each name
    Then each call raises ValueError with message greeting contains characters without Morse code

  @SCN004
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_morse is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN005
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_morse of Ada
    Then it prints ".... . .-.. .-.. --- --..-- / .- -.. .-" and greeting_morse is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the character set, the letter and word separators, and both ValueError messages
