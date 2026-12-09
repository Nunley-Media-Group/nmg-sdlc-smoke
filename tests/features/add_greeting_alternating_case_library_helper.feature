Feature: Return the completed greeting with alternating letter case

  @SCN001
  Scenario: Alternating case of an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_alternating_case is called with Ada
    Then it returns the str hElLo, AdA

  @SCN002
  Scenario: Non-letters keep their place and do not advance the alternation
    Given the names Ada Lovelace, R2-D2, Zo precomposed-e-diaeresis, Zoe combining-diaeresis, and CJK-ideograph Ada
    When greeting_alternating_case is called with each name
    Then the results are hElLo, AdA lOvElAcE; hElLo, R2-d2; hElLo, Zo capital-E-diaeresis; hElLo, ZoE combining-diaeresis; and hElLo, CJK-ideograph aDa respectively
    And each result lowercased equals the lowercased greeting

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_alternating_case is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_alternating_case of Ada
    Then it prints hElLo, AdA and greeting_alternating_case is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the alternation rule, the non-letter rule, the lack of normalization, and the inherited invalid-name error
