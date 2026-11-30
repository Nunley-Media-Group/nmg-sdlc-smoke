import os
import subprocess
import sys
from pathlib import Path

import pytest
from pytest_bdd import given, scenarios, then, when

import nmg_sdlc_smoke as library
from nmg_sdlc_smoke import greet, greeting_unicode_names

scenarios("../add_greeting_unicode_names_library_helper.feature")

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
    "`greeting_unicode_names` returns a new `list[str]` with the Unicode char"
    "acter name of each code point of the complete greeting (not the name alo"
    "ne), including the `Hello, ` prefix, so a character outside the Basic Mu"
    "ltilingual Plane contributes exactly one name (for example the last entr"
    "y for `Ada` is `LATIN SMALL LETTER A`); a code point with no Unicode nam"
    "e, such as a control character or an unassigned code point, is given as "
    "a `U+XXXX` placeholder in uppercase hexadecimal with at least four digit"
    "s (for example `U+0001`); no Unicode normalization is applied, and it in"
    "herits `greet`'s `ValueError(\"name must not be blank\")` for empty, white"
    "space-only, and non-string names."
)
HELLO_PREFIX_NAMES = (
    "LATIN CAPITAL LETTER H",
    "LATIN SMALL LETTER E",
    "LATIN SMALL LETTER L",
    "LATIN SMALL LETTER L",
    "LATIN SMALL LETTER O",
    "COMMA",
    "SPACE",
)
EXPECTED_NAME_TAILS = (
    ("LATIN CAPITAL LETTER A", "LATIN SMALL LETTER D", "LATIN SMALL LETTER A"),
    (
        "LATIN CAPITAL LETTER Z",
        "LATIN SMALL LETTER O",
        "LATIN SMALL LETTER E WITH DIAERESIS",
    ),
    ("CJK UNIFIED IDEOGRAPH-674E", "CJK UNIFIED IDEOGRAPH-96F7"),
    ("GRINNING FACE",),
)


@pytest.fixture
def context() -> dict[str, object]:
    return {}


@given("the installed nmg_sdlc_smoke package")
def installed_package() -> None:
    assert callable(greeting_unicode_names)


@when(
    "greeting_unicode_names is called with Ada, Zo U+00EB, U+674E U+96F7, "
    "and U+1F600"
)
def call_unicode_names_for_valid_names(context: dict[str, object]) -> None:
    context["names"] = (
        "Ada",
        "Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}",
        "\N{CJK UNIFIED IDEOGRAPH-674E}\N{CJK UNIFIED IDEOGRAPH-96F7}",
        "\N{GRINNING FACE}",
    )
    context["results"] = [greeting_unicode_names(name) for name in context["names"]]


@then(
    "each result is a list of str starting with the names of H, e, l, l, o, "
    "comma, and space"
)
def results_are_lists_with_hello_prefix(context: dict[str, object]) -> None:
    for result in context["results"]:
        assert type(result) is list
        assert all(type(entry) is str for entry in result)
        assert result[:7] == list(HELLO_PREFIX_NAMES)


@then(
    "the remaining names match each name's characters, ending with GRINNING FACE "
    "for U+1F600"
)
def remaining_names_match_characters(context: dict[str, object]) -> None:
    assert [result[7:] for result in context["results"]] == [
        list(tail) for tail in EXPECTED_NAME_TAILS
    ]


@then("each result has one entry per character of the greeting")
def one_entry_per_character(context: dict[str, object]) -> None:
    for name, result in zip(context["names"], context["results"], strict=True):
        assert len(result) == len(greet(name))


@when("greeting_unicode_names is called with Zoe U+0308")
def call_unicode_names_for_decomposed_name(context: dict[str, object]) -> None:
    context["decomposed"] = greeting_unicode_names("Zoe\N{COMBINING DIAERESIS}")


@then("the last two entries are LATIN SMALL LETTER E and COMBINING DIAERESIS")
def last_two_entries_are_decomposed(context: dict[str, object]) -> None:
    assert context["decomposed"][-2:] == [
        "LATIN SMALL LETTER E",
        "COMBINING DIAERESIS",
    ]


@then("the result has 11 entries while the precomposed spelling has 10")
def decomposed_and_precomposed_lengths(context: dict[str, object]) -> None:
    precomposed = greeting_unicode_names("Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}")
    assert len(context["decomposed"]) == 11
    assert len(precomposed) == 10


@when("greeting_unicode_names is called with A U+0001 B and with A U+0378")
def call_unicode_names_for_unnamed_code_points(context: dict[str, object]) -> None:
    context["control"] = greeting_unicode_names("A\x01B")
    context["unassigned"] = greeting_unicode_names("A\u0378")


@then("neither call raises")
def neither_call_raises(context: dict[str, object]) -> None:
    assert type(context["control"]) is list
    assert type(context["unassigned"]) is list


@then(
    "A U+0001 B gives U+0001 between LATIN CAPITAL LETTER A and "
    "LATIN CAPITAL LETTER B"
)
def control_code_point_gets_placeholder(context: dict[str, object]) -> None:
    assert context["control"][7:] == [
        "LATIN CAPITAL LETTER A",
        "U+0001",
        "LATIN CAPITAL LETTER B",
    ]


@then("A U+0378 ends with U+0378")
def unassigned_code_point_gets_placeholder(context: dict[str, object]) -> None:
    assert context["unassigned"][-1] == "U+0378"


@given("the invalid names empty, space-tab, None, and 42")
def invalid_names(context: dict[str, object]) -> None:
    context["names"] = ("", " \t", None, 42)


@when("greeting_unicode_names is called with each invalid name")
def reject_invalid_names(context: dict[str, object]) -> None:
    errors = []
    for name in context["names"]:
        with pytest.raises(ValueError) as error:
            greeting_unicode_names(name)
        errors.append(str(error.value))
    context["errors"] = errors


@then("each call raises ValueError with message name must not be blank")
def invalid_name_errors(context: dict[str, object]) -> None:
    assert context["errors"] == ["name must not be blank"] * 4


@given("the README Library section")
def readme_library(context: dict[str, object]) -> None:
    context["readme"] = README.read_text(encoding="utf-8")


@when(
    "the README Library example runs and prints the last entry of "
    "greeting_unicode_names of Ada"
)
def run_readme_example(context: dict[str, object]) -> None:
    readme = context["readme"]
    start = readme.index("```python\n") + len("```python\n")
    example = readme[start : readme.index("```", start)]
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    context["run"] = subprocess.run(
        [
            sys.executable,
            "-c",
            example + 'print(greeting_unicode_names("Ada")[-1])\n',
        ],
        capture_output=True,
        encoding="utf-8",
        env=env,
        check=False,
    )


@then(
    "it prints LATIN SMALL LETTER A and greeting_unicode_names is listed in "
    "nmg_sdlc_smoke.__all__ with every prior export"
)
def example_output_and_export(context: dict[str, object]) -> None:
    result = context["run"]
    assert (result.returncode, result.stdout, result.stderr) == (
        0,
        "LATIN SMALL LETTER A\n",
        "",
    )
    assert "greeting_unicode_names" in library.__all__
    assert set(PRIOR_EXPORTS) <= set(library.__all__)


@then(
    "the README documents one name per code point of the complete greeting, "
    "the U+XXXX placeholder, no normalization, and the inherited invalid-name error"
)
def readme_prose(context: dict[str, object]) -> None:
    assert PROSE in context["readme"].splitlines()
