import os
import shlex
import subprocess
import sys
from pathlib import Path

import pytest
from pytest_bdd import given, scenarios, then, when

import nmg_sdlc_smoke as library
from nmg_sdlc_smoke import greet, greeting_shell_quoted

scenarios("../add_greeting_shell_quoted_library_helper.feature")

README = Path(__file__).resolve().parents[3] / "README.md"
PRIOR_EXPORTS = (
    "greet",
    "greet_many",
    "greeting_adler32",
    "greeting_alnum_count",
    "greeting_ascii85",
    "greeting_ascii_count",
    "greeting_average_word_length",
    "greeting_base32",
    "greeting_base64",
    "greeting_base85",
    "greeting_blake2b",
    "greeting_blake2s",
    "greeting_bytes",
    "greeting_capitalize",
    "greeting_casefold",
    "greeting_char_frequency",
    "greeting_codepoints",
    "greeting_consonant_count",
    "greeting_crc32",
    "greeting_crc_hqx",
    "greeting_digit_count",
    "greeting_ends_with_exclamation",
    "greeting_ends_with_name",
    "greeting_first_word",
    "greeting_has_apostrophe",
    "greeting_has_ascii_asterisk",
    "greeting_has_asterisk",
    "greeting_has_at_sign",
    "greeting_has_backslash",
    "greeting_has_backtick",
    "greeting_has_colon",
    "greeting_has_dollar",
    "greeting_has_double_quote",
    "greeting_has_equal",
    "greeting_has_exclamation",
    "greeting_has_exclamation_or_question",
    "greeting_has_hash",
    "greeting_has_percent",
    "greeting_has_plus",
    "greeting_has_question_mark",
    "greeting_has_semicolon",
    "greeting_has_slash",
    "greeting_has_underscore",
    "greeting_html_escaped",
    "greeting_initials",
    "greeting_is_ascii",
    "greeting_is_printable",
    "greeting_is_title",
    "greeting_json",
    "greeting_last_word",
    "greeting_length",
    "greeting_letter_count",
    "greeting_longest_word",
    "greeting_lowercase",
    "greeting_lowercase_count",
    "greeting_md5",
    "greeting_nfc",
    "greeting_nfd",
    "greeting_nfkc",
    "greeting_nfkd",
    "greeting_non_ascii_count",
    "greeting_punctuation_count",
    "greeting_quoted_printable",
    "greeting_reversed",
    "greeting_rot13",
    "greeting_sha1",
    "greeting_sha3_224",
    "greeting_sha3_256",
    "greeting_sha3_384",
    "greeting_sha3_512",
    "greeting_sha224",
    "greeting_sha256",
    "greeting_sha384",
    "greeting_sha512",
    "greeting_shake_128",
    "greeting_shake_256",
    "greeting_shortest_word",
    "greeting_slug",
    "greeting_space_count",
    "greeting_starts_with_hello",
    "greeting_swapcase",
    "greeting_titlecase",
    "greeting_unique_char_count",
    "greeting_uppercase",
    "greeting_uppercase_count",
    "greeting_url_encoded",
    "greeting_utf8_length",
    "greeting_utf16_length",
    "greeting_utf32_length",
    "greeting_vowel_count",
    "greeting_word_count",
    "greeting_word_frequency",
    "greeting_word_lengths",
    "greeting_words",
)
PROSE = (
    "`greeting_shell_quoted` returns `shlex.quote` of the complete greeting (not "
    "the name alone), including the `Hello, ` prefix, so the result is always "
    "wrapped in single quotes, each embedded `'` becomes `'\"'\"'`, and shell "
    "metacharacters such as `$`, `;`, and backticks stay literal (for example "
    "`Ada` gives `'Hello, Ada'`); splitting it with `shlex.split` returns the "
    "greeting as one argument, and it inherits `greet`'s "
    "`ValueError(\"name must not be blank\")` for empty, whitespace-only, and "
    "non-string names."
)


@pytest.fixture
def context() -> dict[str, object]:
    return {}


@given("the installed nmg_sdlc_smoke package")
def installed_package() -> None:
    assert callable(greeting_shell_quoted)


@when("greeting_shell_quoted is called with Ada and with Zo U+00EB")
def call_shell_quoted_for_valid_names(context: dict[str, object]) -> None:
    context["names"] = ("Ada", "Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")
    context["results"] = [greeting_shell_quoted(name) for name in context["names"]]


@then("each result is the greeting wrapped in single quotes")
def results_are_single_quoted_greetings(context: dict[str, object]) -> None:
    assert context["results"] == [
        "'Hello, Ada'",
        "'Hello, Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}'",
    ]
    assert all(type(result) is str for result in context["results"])


@when(
    "greeting_shell_quoted is called with O apostrophe Brien, dollar HOME, "
    "and a semicolon b"
)
def call_shell_quoted_for_metacharacters(context: dict[str, object]) -> None:
    context["names"] = ("O'Brien", "$HOME", "a;b")
    context["results"] = [greeting_shell_quoted(name) for name in context["names"]]


@then(
    "the embedded apostrophe is escaped and the dollar and semicolon stay literal "
    "inside single quotes"
)
def metacharacters_stay_literal(context: dict[str, object]) -> None:
    assert context["results"] == [
        "'Hello, O'\"'\"'Brien'",
        "'Hello, $HOME'",
        "'Hello, a;b'",
    ]


@then("shlex split of each result gives exactly the greeting as one argument")
def shlex_split_round_trips(context: dict[str, object]) -> None:
    for name, result in zip(context["names"], context["results"], strict=True):
        assert shlex.split(result) == [greet(name)]


@given("the invalid names empty, space-tab, None, and 42")
def invalid_names(context: dict[str, object]) -> None:
    context["names"] = ("", " \t", None, 42)


@when("greeting_shell_quoted is called with each invalid name")
def reject_invalid_names(context: dict[str, object]) -> None:
    errors = []
    for name in context["names"]:
        with pytest.raises(ValueError) as error:
            greeting_shell_quoted(name)
        errors.append(str(error.value))
    context["errors"] = errors


@then("each call raises ValueError with message name must not be blank")
def invalid_name_errors(context: dict[str, object]) -> None:
    assert context["errors"] == ["name must not be blank"] * 4


@given("the README Library section")
def readme_library(context: dict[str, object]) -> None:
    context["readme"] = README.read_text(encoding="utf-8")


@when("the README Library example runs and prints greeting_shell_quoted of Ada")
def run_readme_example(context: dict[str, object]) -> None:
    readme = context["readme"]
    start = readme.index("```python\n") + len("```python\n")
    example = readme[start : readme.index("```", start)]
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    context["run"] = subprocess.run(
        [
            sys.executable,
            "-c",
            example + 'print(greeting_shell_quoted("Ada"))\n',
        ],
        capture_output=True,
        encoding="utf-8",
        env=env,
        check=False,
    )


@then(
    "it prints the single-quoted Ada greeting and greeting_shell_quoted is listed "
    "in nmg_sdlc_smoke.__all__ with every prior export"
)
def example_output_and_export(context: dict[str, object]) -> None:
    result = context["run"]
    assert (result.returncode, result.stdout, result.stderr) == (
        0,
        "'Hello, Ada'\n",
        "",
    )
    assert "greeting_shell_quoted" in library.__all__
    assert set(PRIOR_EXPORTS) | {"greeting_unicode_names"} <= set(library.__all__)


@then(
    "the README documents shlex quote of the complete greeting and the inherited "
    "invalid-name error"
)
def readme_prose(context: dict[str, object]) -> None:
    assert PROSE in context["readme"].splitlines()
