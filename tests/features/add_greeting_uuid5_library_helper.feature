Feature: Return the version-5 UUID of the completed greeting

  @SCN001
  Scenario: Return the UUID5 of an ASCII greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_uuid5 is called with Ada and R2-D2
    Then Ada gives 088ae7fb-68a3-5967-9be2-ac26c7c30231 and R2-D2 gives b7c2ecf6-7a8f-5295-b181-765fc378f457

  @SCN002
  Scenario: Handle non-ASCII names and return a canonical version-5 UUID
    Given the names Ada, R2-D2, Zo e-diaeresis, and Mary Ann
    When greeting_uuid5 is called with each name
    Then Zo e-diaeresis gives b51e61ea-a172-5ac8-8146-327774e2705d
    And each result is a 36-character lowercase version-5 UUID equal to uuid5 of the URL namespace and greet of the name

  @SCN003
  Scenario: Results are deterministic and distinct per name
    Given the names Ada and Ada with a trailing space
    When greeting_uuid5 is called twice with Ada and once with Ada with a trailing space
    Then both Ada results are equal and the trailing-space result differs

  @SCN004
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_uuid5 is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN005
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_uuid5 of Ada
    Then it prints 088ae7fb-68a3-5967-9be2-ac26c7c30231 and greeting_uuid5 is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents the URL-namespace UUID5 of the complete greeting and the inherited invalid-name error
