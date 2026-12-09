import os
import subprocess
import sys
from pathlib import Path

import pytest
from pytest_bdd import given, scenarios, then, when

import nmg_sdlc_smoke as library
from nmg_sdlc_smoke import greet, greeting_trigrams

scenarios("../add_greeting_trigrams_library_helper.feature")

README = Path(__file__).resolve().parents[3] / "README.md"
ZOE = "Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"

# Literal copy of nmg_sdlc_smoke.__all__ before the greeting_trigrams export.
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
    "greeting_space_count",
    "greeting_starts_with_hello",
    "greeting_swapcase",
    "greeting_titlecase",
    "greeting_train_case",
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

PROSE = (
    "`greeting_trigrams` returns a new `list[str]` of the overlapping three-character "
    "substrings of the complete greeting (not the name alone), including the "
    "`Hello, ` prefix, in greeting order with duplicates kept, so its length is "
    "always two less than the greeting's length in code points (for example `Ada` "
    "gives `['Hel', 'ell', 'llo', 'lo,', 'o, ', ', A', ' Ad', 'Ada']`); no Unicode "
    "normalization or case change is applied, and it inherits `greet`'s "
    '`ValueError("name must not be blank")` for empty, whitespace-only, and '
    "non-string names."
)


@pytest.fixture
def context() -> dict[str, object]:
    return {}


@given("the installed nmg_sdlc_smoke package")
def installed_package_for_trigrams() -> None:
    assert callable(greeting_trigrams)


@when("greeting_trigrams is called with Ada")
def call_for_trigrams_ascii(context: dict[str, object]) -> None:
    context["ada"] = greeting_trigrams("Ada")


@then('it returns the list "Hel", "ell", "llo", "lo,", "o, ", ", A", " Ad", "Ada"')
def trigrams_ascii_result(context: dict[str, object]) -> None:
    assert type(context["ada"]) is list
    assert context["ada"] == ["Hel", "ell", "llo", "lo,", "o, ", ", A", " Ad", "Ada"]


@given("the names Ada Lovelace, Zo e-diaeresis, and two-space-padded Ada")
def names_for_trigrams_slices(context: dict[str, object]) -> None:
    context["names"] = ("Ada Lovelace", ZOE, "  Ada  ")


@when("greeting_trigrams is called with each name")
def call_for_each_trigrams_name(context: dict[str, object]) -> None:
    context["results"] = {name: greeting_trigrams(name) for name in context["names"]}


@then("each result is a list of three-character strings two shorter than the greeting")
def trigrams_are_triples_two_shorter(context: dict[str, object]) -> None:
    for name, result in context["results"].items():
        assert type(result) is list
        assert all(type(item) is str and len(item) == 3 for item in result)
        assert len(result) == len(greet(name)) - 2


@then("each element equals the greeting slice of three characters at its index")
def trigrams_match_greeting_slices(context: dict[str, object]) -> None:
    for name, result in context["results"].items():
        greeting = greet(name)
        for index, item in enumerate(result):
            assert item == greeting[index : index + 3]


@then('the Zo e-diaeresis result ends with "Zo" e-diaeresis')
def zoe_trigrams_end_with_zoe(context: dict[str, object]) -> None:
    assert context["results"][ZOE][-1] == ZOE


@given("the invalid names empty, space-tab, None, and 42")
def invalid_names_for_trigrams(context: dict[str, object]) -> None:
    context["names"] = ("", " \t", None, 42)


@when("greeting_trigrams is called with each invalid name")
def reject_invalid_trigrams_names(context: dict[str, object]) -> None:
    errors = []
    for name in context["names"]:
        with pytest.raises(ValueError) as error:
            greeting_trigrams(name)
        errors.append(str(error.value))
    context["errors"] = errors


@then("each call raises ValueError with message name must not be blank")
def invalid_trigrams_name_errors(context: dict[str, object]) -> None:
    assert context["errors"] == ["name must not be blank"] * 4


@given("the README Library section")
def readme_library_for_trigrams(context: dict[str, object]) -> None:
    context["readme"] = README.read_text(encoding="utf-8")


@when("the README Library example runs and prints greeting_trigrams of Ada")
def run_readme_trigrams_example(context: dict[str, object]) -> None:
    readme = context["readme"]
    start = readme.index("```python\n") + len("```python\n")
    example = readme[start : readme.index("```", start)]
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    code = example + 'print(greeting_trigrams("Ada"))\n'
    context["run"] = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        encoding="utf-8",
        env=env,
        check=False,
    )


@then(
    'it prints the trigram list of "Hello, Ada" and greeting_trigrams is listed in '
    "nmg_sdlc_smoke.__all__ with every prior export"
)
def trigrams_example_output_and_export(context: dict[str, object]) -> None:
    result = context["run"]
    assert (result.returncode, result.stdout, result.stderr) == (
        0,
        "['Hel', 'ell', 'llo', 'lo,', 'o, ', ', A', ' Ad', 'Ada']\n",
        "",
    )
    assert "greeting_trigrams" in library.__all__
    assert set(PRIOR_EXPORTS) <= set(library.__all__)


@then(
    "the README documents the overlapping three-character rule and the inherited "
    "invalid-name error"
)
def trigrams_readme_prose(context: dict[str, object]) -> None:
    assert PROSE in context["readme"].splitlines()
