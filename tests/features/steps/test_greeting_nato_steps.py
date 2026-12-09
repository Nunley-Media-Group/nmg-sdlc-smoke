from pathlib import Path

import pytest
from pytest_bdd import given, scenarios, then, when

import nmg_sdlc_smoke as library
from nmg_sdlc_smoke import greeting_nato

scenarios("../add_greeting_nato_library_helper.feature")

README = Path(__file__).resolve().parents[3] / "README.md"
ADA_NATO = "Hotel Echo Lima Lima Oscar Alfa Delta Alfa"
AC2_NAMES = ("x2y", "O'Neil", "ada LOVELACE", "Ada\N{SLIGHTLY SMILING FACE}")
AC2_RESULTS = (
    "Hotel Echo Lima Lima Oscar X-ray Yankee",
    "Hotel Echo Lima Lima Oscar Oscar November Echo India Lima",
    (
        "Hotel Echo Lima Lima Oscar Alfa Delta Alfa Lima Oscar Victor Echo Lima "
        "Alfa Charlie Echo"
    ),
    "Hotel Echo Lima Lima Oscar Alfa Delta Alfa",
)
UNSUPPORTED_NAMES = (
    "Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}",
    "\N{LATIN SMALL LETTER DOTLESS I}",
    "\N{LATIN SMALL LETTER LONG S}",
)
NATO_ERROR = "greeting contains letters without NATO code words"
BLANK_ERROR = "name must not be blank"
NATO_PROSE = (
    "`greeting_nato` spells the complete greeting (not the name alone), "
    "including the `Hello, ` prefix, with NATO phonetic alphabet code words "
    "(for example `Ada` gives `Hotel Echo Lima Lima Oscar Alfa Delta Alfa`): "
    "ASCII letters are matched case-insensitively using the ICAO spellings, "
    "including `Alfa`, `Juliett`, and `X-ray`; code words are separated by one "
    "space; characters that are not letters, such as whitespace, punctuation, "
    "digits, and emoji, are skipped; any non-ASCII letter raises "
    "`ValueError(\"greeting contains letters without NATO code words\")`, and "
    "it inherits `greet`'s `ValueError(\"name must not be blank\")` for empty, "
    "whitespace-only, and non-string names."
)
PRIOR_EXPORTS = (
    "greet",
    "greet_many",
    "greeting_adler32",
    "greeting_alnum_count",
    "greeting_alternating_case",
    "greeting_ascii85",
    "greeting_ascii_count",
    "greeting_average_word_length",
    "greeting_base32",
    "greeting_base64",
    "greeting_base85",
    "greeting_bigrams",
    "greeting_binary",
    "greeting_blake2b",
    "greeting_blake2s",
    "greeting_bytes",
    "greeting_camel_case",
    "greeting_capitalize",
    "greeting_casefold",
    "greeting_char_frequency",
    "greeting_cobol_case",
    "greeting_codepoint_sum",
    "greeting_codepoints",
    "greeting_consonant_count",
    "greeting_constant_case",
    "greeting_crc32",
    "greeting_crc_hqx",
    "greeting_digit_count",
    "greeting_dot_case",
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
    "greeting_morse",
    "greeting_nfc",
    "greeting_nfd",
    "greeting_nfkc",
    "greeting_nfkd",
    "greeting_non_ascii_count",
    "greeting_octal",
    "greeting_pascal_case",
    "greeting_path_case",
    "greeting_punctuation_count",
    "greeting_punycode",
    "greeting_quoted_printable",
    "greeting_reversed",
    "greeting_reversed_words",
    "greeting_rot13",
    "greeting_rot47",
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
    "greeting_shell_quoted",
    "greeting_shortest_word",
    "greeting_slug",
    "greeting_snake_case",
    "greeting_sorted_chars",
    "greeting_space_count",
    "greeting_starts_with_hello",
    "greeting_swapcase",
    "greeting_titlecase",
    "greeting_train_case",
    "greeting_trigrams",
    "greeting_unicode_names",
    "greeting_unique_char_count",
    "greeting_uppercase",
    "greeting_uppercase_count",
    "greeting_url_encoded",
    "greeting_utf8_length",
    "greeting_utf16_length",
    "greeting_utf32_length",
    "greeting_uuid5",
    "greeting_vowel_count",
    "greeting_without_punctuation",
    "greeting_without_vowels",
    "greeting_without_whitespace",
    "greeting_word_count",
    "greeting_word_frequency",
    "greeting_word_lengths",
    "greeting_words",
)


@pytest.fixture
def context() -> dict[str, object]:
    return {}


def _spell_or_error(name: str) -> str | ValueError:
    try:
        return greeting_nato(name)
    except ValueError as error:
        return error


@given("the installed nmg_sdlc_smoke package")
def installed_package() -> None:
    assert callable(greeting_nato)


@when("greeting_nato is called with Ada")
def call_for_ada(context: dict[str, object]) -> None:
    context["ada"] = greeting_nato("Ada")


@then('it returns the str "Hotel Echo Lima Lima Oscar Alfa Delta Alfa"')
def ada_result(context: dict[str, object]) -> None:
    assert type(context["ada"]) is str
    assert context["ada"] == ADA_NATO


@given("the names x2y, O'Neil, ada LOVELACE, and Ada smiling-face")
def skip_names(context: dict[str, object]) -> None:
    context["names"] = AC2_NAMES


@given("the names Zo precomposed-e-diaeresis, dotless-i, and long-s")
def unsupported_names(context: dict[str, object]) -> None:
    context["names"] = UNSUPPORTED_NAMES


@when("greeting_nato is called with each name")
def call_for_each_name(context: dict[str, object]) -> None:
    context["results"] = [_spell_or_error(name) for name in context["names"]]


@then("each result is the exact NATO string listed for it in AC2")
def ac2_results(context: dict[str, object]) -> None:
    results = context["results"]
    assert all(type(result) is str for result in results)
    assert results == list(AC2_RESULTS)


@then(
    "each call raises ValueError with message greeting contains letters "
    "without NATO code words"
)
def unsupported_errors(context: dict[str, object]) -> None:
    results = context["results"]
    assert all(isinstance(result, ValueError) for result in results)
    assert [str(result) for result in results] == [NATO_ERROR] * 3


@given("the invalid names empty, space-tab, None, and 42")
def invalid_names(context: dict[str, object]) -> None:
    context["names"] = ("", " \t", None, 42)


@when("greeting_nato is called with each invalid name")
def reject_invalid_names(context: dict[str, object]) -> None:
    errors = []
    for name in context["names"]:
        with pytest.raises(ValueError) as error:
            greeting_nato(name)
        errors.append(str(error.value))
    context["errors"] = errors


@then("each call raises ValueError with message name must not be blank")
def invalid_name_errors(context: dict[str, object]) -> None:
    assert context["errors"] == [BLANK_ERROR] * 4


@given("the nmg_sdlc_smoke package and the README Library section")
def package_and_readme(context: dict[str, object]) -> None:
    context["readme"] = README.read_text(encoding="utf-8")


@when("greeting_nato is imported from nmg_sdlc_smoke")
def import_helper() -> None:
    from nmg_sdlc_smoke import greeting_nato as imported

    assert imported is greeting_nato


@then("greeting_nato is listed in nmg_sdlc_smoke.__all__ with every prior export")
def exported() -> None:
    assert "greeting_nato" in library.__all__
    assert set(PRIOR_EXPORTS) <= set(library.__all__)


@then(
    "the README documents the spellings, separator, skipped characters, and "
    "both ValueError messages"
)
def readme_prose(context: dict[str, object]) -> None:
    assert NATO_PROSE in context["readme"].splitlines()
