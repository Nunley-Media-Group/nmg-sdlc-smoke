import os
import subprocess
import sys
from pathlib import Path

import pytest
from pytest_bdd import given, scenarios, then, when

import nmg_sdlc_smoke as library
from nmg_sdlc_smoke import greeting_cobol_case, greeting_constant_case, greeting_slug

scenarios("../add_greeting_cobol_case_library_helper.feature")

README = Path(__file__).resolve().parents[3] / "README.md"
ZOE = "Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"
O_BRIEN = "O'Brien"
R2_D2 = "R2-D2"
DIGIT_NAME = "2pac"
TAB_NAME = "a\tb"
SLASH_NAME = "a/b"
CJK_LI = "\N{CJK UNIFIED IDEOGRAPH-674E}"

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

EXTRA_EXPORTS = (
    "greeting_rot47",
    "greeting_uuid5",
    "greeting_without_vowels",
    "greeting_without_punctuation",
    "greeting_without_whitespace",
)

PROSE = (
    "`greeting_cobol_case` returns the complete greeting (not the name alone) as a "
    "COBOL-CASE ASCII `str`: it joins the uppercased words of the "
    "`greeting_snake_case` result with `-`, so it inherits the same normalization "
    "(for example `Ada Lovelace` gives `HELLO-ADA-LOVELACE`, "
    "`Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}` gives `HELLO-ZOE`, and `R2-D2` gives "
    "`HELLO-R2-D2`); characters with no ASCII base, such as "
    "`\N{CJK UNIFIED IDEOGRAPH-674E}`, act as separators, and it inherits "
    '`greet`\'s `ValueError("name must not be blank")` for empty, whitespace-only, and '
    "non-string names."
)


@pytest.fixture
def context() -> dict[str, object]:
    return {}


@given("the installed nmg_sdlc_smoke package")
def installed_package_for_cobol_case() -> None:
    assert callable(greeting_cobol_case)


@when("greeting_cobol_case is called with Ada, Ada Lovelace, and space-padded Ada")
def call_for_cobol_case_ascii_names(context: dict[str, object]) -> None:
    context["ada"] = greeting_cobol_case("Ada")
    context["ada_lovelace"] = greeting_cobol_case("Ada Lovelace")
    context["padded_ada"] = greeting_cobol_case(" Ada ")


@then(
    'Ada gives "HELLO-ADA", Ada Lovelace gives "HELLO-ADA-LOVELACE", and '
    'space-padded Ada gives "HELLO-ADA"'
)
def cobol_case_ascii_results(context: dict[str, object]) -> None:
    assert type(context["ada"]) is str
    assert type(context["ada_lovelace"]) is str
    assert type(context["padded_ada"]) is str
    assert context["ada"] == "HELLO-ADA"
    assert context["ada_lovelace"] == "HELLO-ADA-LOVELACE"
    assert context["padded_ada"] == "HELLO-ADA"


@given(
    "the names Zo e-diaeresis, O'Brien, R2-D2, 2pac, a-tab-b, a-slash-b, "
    "and the CJK ideograph li"
)
def names_with_separators_for_cobol_case(context: dict[str, object]) -> None:
    context["names"] = (
        ZOE,
        O_BRIEN,
        R2_D2,
        DIGIT_NAME,
        TAB_NAME,
        SLASH_NAME,
        CJK_LI,
    )


@when("greeting_cobol_case is called with each name")
def call_for_each_cobol_case_name(context: dict[str, object]) -> None:
    context["results"] = {name: greeting_cobol_case(name) for name in context["names"]}


@then(
    'Zo e-diaeresis gives "HELLO-ZOE", '
    'O\'Brien gives "HELLO-O-BRIEN", '
    'R2-D2 gives "HELLO-R2-D2", 2pac gives "HELLO-2PAC", a-tab-b gives "HELLO-A-B", '
    'a-slash-b gives "HELLO-A-B", and the CJK ideograph li gives "HELLO"'
)
def cobol_case_results(context: dict[str, object]) -> None:
    results = context["results"]
    assert all(type(result) is str for result in results.values())
    assert results[ZOE] == "HELLO-ZOE"
    assert results[O_BRIEN] == "HELLO-O-BRIEN"
    assert results[R2_D2] == "HELLO-R2-D2"
    assert results[DIGIT_NAME] == "HELLO-2PAC"
    assert results[TAB_NAME] == "HELLO-A-B"
    assert results[SLASH_NAME] == "HELLO-A-B"
    assert results[CJK_LI] == "HELLO"


@then("no result starts or ends with a hyphen or contains a double hyphen")
def cobol_case_hyphen_shape(context: dict[str, object]) -> None:
    for result in context["results"].values():
        assert not result.startswith("-")
        assert not result.endswith("-")
        assert "--" not in result


@then(
    "each result lowercased equals the greeting_slug result and with hyphens "
    "replaced by underscores equals the greeting_constant_case result"
)
def cobol_case_matches_slug_and_constant(context: dict[str, object]) -> None:
    for name, result in context["results"].items():
        assert result.lower() == greeting_slug(name)
        assert result.replace("-", "_") == greeting_constant_case(name)


@given("the invalid names empty, space-tab, None, and 42")
def invalid_names_for_cobol_case(context: dict[str, object]) -> None:
    context["names"] = ("", " \t", None, 42)


@when("greeting_cobol_case is called with each invalid name")
def reject_invalid_cobol_case_names(context: dict[str, object]) -> None:
    errors = []
    for name in context["names"]:
        with pytest.raises(ValueError) as error:
            greeting_cobol_case(name)
        errors.append(str(error.value))
    context["errors"] = errors


@then("each call raises ValueError with message name must not be blank")
def invalid_cobol_case_name_errors(context: dict[str, object]) -> None:
    assert context["errors"] == ["name must not be blank"] * 4


@given("the README Library section")
def readme_library_for_cobol_case(context: dict[str, object]) -> None:
    context["readme"] = README.read_text(encoding="utf-8")


@when("the README Library example runs and prints greeting_cobol_case of Ada Lovelace")
def run_readme_cobol_case_example(context: dict[str, object]) -> None:
    readme = context["readme"]
    start = readme.index("```python\n") + len("```python\n")
    example = readme[start : readme.index("```", start)]
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    code = example + 'print(greeting_cobol_case("Ada Lovelace"))\n'
    context["run"] = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        encoding="utf-8",
        env=env,
        check=False,
    )


@then(
    'it prints "HELLO-ADA-LOVELACE" and greeting_cobol_case is listed in '
    "nmg_sdlc_smoke.__all__ with every prior export"
)
def cobol_case_example_output_and_export(context: dict[str, object]) -> None:
    result = context["run"]
    assert (result.returncode, result.stdout, result.stderr) == (
        0,
        "HELLO-ADA-LOVELACE\n",
        "",
    )
    assert "greeting_cobol_case" in library.__all__
    expected = (
        set(PRIOR_EXPORTS)
        | set(NEW_EXPORTS)
        | set(EXTRA_EXPORTS)
        | {
            "greeting_camel_case",
            "greeting_constant_case",
            "greeting_dot_case",
            "greeting_path_case",
            "greeting_pascal_case",
            "greeting_snake_case",
            "greeting_train_case",
        }
    )
    assert expected <= set(library.__all__)


@then(
    "the README documents the uppercase hyphen-joined greeting_snake_case rule and "
    "the inherited invalid-name error"
)
def cobol_case_readme_prose(context: dict[str, object]) -> None:
    assert PROSE in context["readme"].splitlines()
