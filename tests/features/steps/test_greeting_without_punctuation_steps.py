import os
import string
import subprocess
import sys
from pathlib import Path

import pytest
from pytest_bdd import given, scenarios, then, when

import nmg_sdlc_smoke as library
from nmg_sdlc_smoke import greet, greeting_without_punctuation

scenarios("../add_greeting_without_punctuation_library_helper.feature")

README = Path(__file__).resolve().parents[3] / "README.md"
ZOE = "Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"
INVERTED_ANA = "\N{INVERTED EXCLAMATION MARK}Ana!"
PUNCTUATION_ONLY = "!?."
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

NEW_EXPORTS = (
    "greeting_unicode_names",
    "greeting_shell_quoted",
    "greeting_punycode",
    "greeting_binary",
    "greeting_octal",
    "greeting_reversed_words",
)

PROSE = (
    "`greeting_without_punctuation` returns the complete greeting (not the name alone), "
    "including the `Hello, ` prefix, as a `str` with every one of the 32 ASCII punctuation "
    "characters in Python's `string.punctuation` removed and all other characters kept in "
    "order (for example `Ada` gives `Hello Ada`); whitespace is kept without collapsing, "
    "non-ASCII characters such as `\N{INVERTED EXCLAMATION MARK}`, `\N{EM DASH}`, and "
    "accented letters are kept, and it inherits `greet`'s "
    '`ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.'
)


@pytest.fixture
def context() -> dict[str, object]:
    return {}


@given("the installed nmg_sdlc_smoke package")
def installed_package_for_punctuation_removal() -> None:
    assert callable(greeting_without_punctuation)


@when("greeting_without_punctuation is called with Ada, Mary Ann, R2-D2, and O'Brien")
def call_for_ascii_names(context: dict[str, object]) -> None:
    context["ada"] = greeting_without_punctuation("Ada")
    context["mary_ann"] = greeting_without_punctuation("Mary Ann")
    context["r2d2"] = greeting_without_punctuation("R2-D2")
    context["obrien"] = greeting_without_punctuation("O'Brien")


@then(
    'Ada gives "Hello Ada", Mary Ann gives "Hello Mary Ann", R2-D2 gives "Hello R2D2", '
    "and O'Brien gives \"Hello OBrien\""
)
def ascii_results(context: dict[str, object]) -> None:
    assert type(context["ada"]) is str
    assert type(context["mary_ann"]) is str
    assert type(context["r2d2"]) is str
    assert type(context["obrien"]) is str
    assert context["ada"] == "Hello Ada"
    assert context["mary_ann"] == "Hello Mary Ann"
    assert context["r2d2"] == "Hello R2D2"
    assert context["obrien"] == "Hello OBrien"


@given(
    "the names Zo e-diaeresis, inverted-exclamation Ana exclamation, "
    "and exclamation-question-period"
)
def names_for_punctuation_removal(context: dict[str, object]) -> None:
    context["names"] = (ZOE, INVERTED_ANA, PUNCTUATION_ONLY)


@when("greeting_without_punctuation is called with each name")
def call_for_each_name(context: dict[str, object]) -> None:
    context["results"] = {
        name: greeting_without_punctuation(name) for name in context["names"]
    }


@then(
    'Zo e-diaeresis gives "Hello Zo" followed by e-diaeresis, the inverted-exclamation '
    'name gives "Hello " followed by inverted-exclamation and "Ana", and '
    'exclamation-question-period gives "Hello " with a trailing space'
)
def kept_characters_and_empty_name_part(context: dict[str, object]) -> None:
    results = context["results"]
    assert type(results[ZOE]) is str
    assert results[ZOE] == "Hello Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"
    assert results[INVERTED_ANA] == "Hello \N{INVERTED EXCLAMATION MARK}Ana"
    assert results[PUNCTUATION_ONLY] == "Hello "


@then("each result equals greet of the name with every ASCII punctuation character removed")
def each_result_matches_greet(context: dict[str, object]) -> None:
    for name, result in context["results"].items():
        assert result == "".join(
            character for character in greet(name) if character not in string.punctuation
        )


@given("the invalid names empty, space-tab, None, and 42")
def invalid_names_for_punctuation_removal(context: dict[str, object]) -> None:
    context["names"] = ("", " \t", None, 42)


@when("greeting_without_punctuation is called with each invalid name")
def reject_invalid_names(context: dict[str, object]) -> None:
    errors = []
    for name in context["names"]:
        with pytest.raises(ValueError) as error:
            greeting_without_punctuation(name)
        errors.append(str(error.value))
    context["errors"] = errors


@then("each call raises ValueError with message name must not be blank")
def invalid_name_errors(context: dict[str, object]) -> None:
    assert context["errors"] == ["name must not be blank"] * 4


@given("the README Library section")
def readme_library(context: dict[str, object]) -> None:
    context["readme"] = README.read_text(encoding="utf-8")


@when("the README Library example runs and prints greeting_without_punctuation of Ada")
def run_readme_example(context: dict[str, object]) -> None:
    readme = context["readme"]
    start = readme.index("```python\n") + len("```python\n")
    example = readme[start : readme.index("```", start)]
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    context["run"] = subprocess.run(
        [sys.executable, "-c", example + 'print(greeting_without_punctuation("Ada"))\n'],
        capture_output=True,
        encoding="utf-8",
        env=env,
        check=False,
    )


@then(
    'it prints "Hello Ada" and greeting_without_punctuation is listed in '
    "nmg_sdlc_smoke.__all__ with every prior export"
)
def example_output_and_export(context: dict[str, object]) -> None:
    result = context["run"]
    assert (result.returncode, result.stdout, result.stderr) == (
        0,
        "Hello Ada\n",
        "",
    )
    assert "greeting_without_punctuation" in library.__all__
    expected = (
        set(PRIOR_EXPORTS)
        | set(NEW_EXPORTS)
        | {"greeting_rot47", "greeting_uuid5", "greeting_without_vowels"}
    )
    assert expected <= set(library.__all__)


@then(
    "the README documents removal of ASCII punctuation from the complete greeting "
    "and the inherited invalid-name error"
)
def readme_prose(context: dict[str, object]) -> None:
    assert PROSE in context["readme"].splitlines()
