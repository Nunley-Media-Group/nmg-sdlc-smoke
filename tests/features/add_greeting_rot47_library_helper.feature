Feature: Return the completed greeting encoded with ROT47

  @SCN001
  Scenario: ROT47-encode an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_rot47 is called with Ada and R2-D2
    Then Ada gives w6==@[ p52 and R2-D2 gives w6==@[ #a backslash sa

  @SCN002
  Scenario: Leave spaces and non-ASCII characters unchanged
    Given the installed nmg_sdlc_smoke package
    When greeting_rot47 is called with Zo e-diaeresis
    Then it returns w6==@[ +@ followed by the unchanged e-diaeresis

  @SCN003
  Scenario: Applying ROT47 again restores the greeting
    Given the names Ada, R2-D2, Zo e-diaeresis, and Mary Ann
    When the ROT47 transform is applied to greeting_rot47 of each name
    Then each result equals greet of the same name

  @SCN004
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_rot47 is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN005
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_rot47 of Ada
    Then it prints w6==@[ p52 and greeting_rot47 is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents ROT47 of the complete greeting and the inherited invalid-name error
