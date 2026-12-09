import os
import subprocess
import sys
from pathlib import Path

import pytest
from pytest_bdd import given, scenarios, then, when

import nmg_sdlc_smoke as library
from nmg_sdlc_smoke import greet, greeting_alternating_case

scenarios("../add_greeting_alternating_case_library_helper.feature")

README = Path(__file__).resolve().parents[3] / "README.md"
ZOE = "Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"
ZOE_DECOMPOSED = "Zoe\N{COMBINING DIAERESIS}"
CJK_ADA = "\N{CJK UNIFIED IDEOGRAPH-674E} Ada"

# Literal copy of nmg_sdlc_smoke.__all__ before the greeting_alternating_case export.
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

PROSE = (
    "`greeting_alternating_case` returns the complete greeting (not the name alone), "
    "including the `Hello, ` prefix, with its letters in alternating case: the first "
    "character for which `str.isalpha()` is true is lowercased, the second uppercased, "
    "and so on, while spaces, punctuation, digits, and combining marks are copied "
    "unchanged and do not advance the alternation (for example `Ada` gives "
    "`hElLo, AdA` and `R2-D2` gives `hElLo, R2-d2`); uncased letters such as "
    "`\N{CJK UNIFIED IDEOGRAPH-674E}` still advance the alternation, no Unicode "
    "normalization is applied, and it inherits `greet`'s "
    '`ValueError("name must not be blank")` for empty, whitespace-only, and '
    "non-string names."
)


@pytest.fixture
def context() -> dict[str, object]:
    return {}


@given("the installed nmg_sdlc_smoke package")
def installed_package_for_alternating_case() -> None:
    assert callable(greeting_alternating_case)


@when("greeting_alternating_case is called with Ada")
def call_for_alternating_case_ascii(context: dict[str, object]) -> None:
    context["ada"] = greeting_alternating_case("Ada")


@then("it returns the str hElLo, AdA")
def alternating_case_ascii_result(context: dict[str, object]) -> None:
    assert type(context["ada"]) is str
    assert context["ada"] == "hElLo, AdA"


@given(
    "the names Ada Lovelace, R2-D2, Zo precomposed-e-diaeresis, Zoe "
    "combining-diaeresis, and CJK-ideograph Ada"
)
def names_for_alternating_case(context: dict[str, object]) -> None:
    context["names"] = ("Ada Lovelace", "R2-D2", ZOE, ZOE_DECOMPOSED, CJK_ADA)


@when("greeting_alternating_case is called with each name")
def call_for_each_alternating_case_name(context: dict[str, object]) -> None:
    context["results"] = {
        name: greeting_alternating_case(name) for name in context["names"]
    }


@then(
    "the results are hElLo, AdA lOvElAcE; hElLo, R2-d2; hElLo, Zo capital-E-diaeresis; "
    "hElLo, ZoE combining-diaeresis; and hElLo, CJK-ideograph aDa respectively"
)
def alternating_case_expected_results(context: dict[str, object]) -> None:
    assert list(context["results"].values()) == [
        "hElLo, AdA lOvElAcE",
        "hElLo, R2-d2",
        "hElLo, Zo\N{LATIN CAPITAL LETTER E WITH DIAERESIS}",
        "hElLo, ZoE\N{COMBINING DIAERESIS}",
        "hElLo, \N{CJK UNIFIED IDEOGRAPH-674E} aDa",
    ]


@then("each result lowercased equals the lowercased greeting")
def alternating_case_lowercases_to_greeting(context: dict[str, object]) -> None:
    for name, result in context["results"].items():
        assert type(result) is str
        assert result.lower() == greet(name).lower()


@given("the invalid names empty, space-tab, None, and 42")
def invalid_names_for_alternating_case(context: dict[str, object]) -> None:
    context["names"] = ("", " \t", None, 42)


@when("greeting_alternating_case is called with each invalid name")
def reject_invalid_alternating_case_names(context: dict[str, object]) -> None:
    errors = []
    for name in context["names"]:
        with pytest.raises(ValueError) as error:
            greeting_alternating_case(name)
        errors.append(str(error.value))
    context["errors"] = errors


@then("each call raises ValueError with message name must not be blank")
def invalid_alternating_case_name_errors(context: dict[str, object]) -> None:
    assert context["errors"] == ["name must not be blank"] * 4


@given("the README Library section")
def readme_library_for_alternating_case(context: dict[str, object]) -> None:
    context["readme"] = README.read_text(encoding="utf-8")


@when("the README Library example runs and prints greeting_alternating_case of Ada")
def run_readme_alternating_case_example(context: dict[str, object]) -> None:
    readme = context["readme"]
    start = readme.index("```python\n") + len("```python\n")
    example = readme[start : readme.index("```", start)]
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    code = example + 'print(greeting_alternating_case("Ada"))\n'
    context["run"] = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        encoding="utf-8",
        env=env,
        check=False,
    )


@then(
    "it prints hElLo, AdA and greeting_alternating_case is listed in "
    "nmg_sdlc_smoke.__all__ with every prior export"
)
def alternating_case_example_output_and_export(context: dict[str, object]) -> None:
    result = context["run"]
    assert (result.returncode, result.stdout, result.stderr) == (
        0,
        "hElLo, AdA\n",
        "",
    )
    assert "greeting_alternating_case" in library.__all__
    assert set(PRIOR_EXPORTS) <= set(library.__all__)


@then(
    "the README documents the alternation rule, the non-letter rule, the lack of "
    "normalization, and the inherited invalid-name error"
)
def alternating_case_readme_prose(context: dict[str, object]) -> None:
    assert PROSE in context["readme"].splitlines()
