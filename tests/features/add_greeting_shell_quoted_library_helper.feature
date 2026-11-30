Feature: Return the completed greeting quoted for a POSIX shell

  @SCN001
  Scenario: Quote a plain greeting
    Given the installed nmg_sdlc_smoke package
    When greeting_shell_quoted is called with Ada and with Zo U+00EB
    Then each result is the greeting wrapped in single quotes

  @SCN002
  Scenario: Escape embedded single quotes and keep metacharacters literal
    Given the installed nmg_sdlc_smoke package
    When greeting_shell_quoted is called with O apostrophe Brien, dollar HOME, and a semicolon b
    Then the embedded apostrophe is escaped and the dollar and semicolon stay literal inside single quotes
    And shlex split of each result gives exactly the greeting as one argument

  @SCN003
  Scenario: Preserve invalid-name behavior
    Given the invalid names empty, space-tab, None, and 42
    When greeting_shell_quoted is called with each invalid name
    Then each call raises ValueError with message name must not be blank

  @SCN004
  Scenario: Expose and document the helper
    Given the README Library section
    When the README Library example runs and prints greeting_shell_quoted of Ada
    Then it prints the single-quoted Ada greeting and greeting_shell_quoted is listed in nmg_sdlc_smoke.__all__ with every prior export
    And the README documents shlex quote of the complete greeting and the inherited invalid-name error
