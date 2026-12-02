import os
import subprocess
import sys
from pathlib import Path

import pytest
from pytest_bdd import given, scenarios, then, when

import nmg_sdlc_smoke as library
from nmg_sdlc_smoke import greet, greeting_rot47

scenarios("../add_greeting_rot47_library_helper.feature")

README = Path(__file__).resolve().parents[3] / "README.md"
ZOE = "Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"
ROT47_SOURCE = "".join(chr(code) for code in range(33, 127))
ROT47_TABLE = str.maketrans(ROT47_SOURCE, ROT47_SOURCE[47:] + ROT47_SOURCE[:47])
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
    "`greeting_rot47` applies ROT47 to the complete greeting (not the name alone), "
    "rotating every character from `!` through `~` (code points 33–126) by 47 "
    "places within that range, so letters, digits, and punctuation all change, "
    "and leaving every other character, including the space and non-ASCII "
    "characters, unchanged; applying ROT47 again restores the greeting, and it "
    "inherits `greet`'s `ValueError(\"name must not be blank\")` for empty, "
    "whitespace-only, and non-string names."
)


@pytest.fixture
def context() -> dict[str, object]:
    return {}


@given("the installed nmg_sdlc_smoke package")
def installed_package() -> None:
    assert callable(greeting_rot47)


@when("greeting_rot47 is called with Ada and R2-D2")
def call_for_ada_and_r2d2(context: dict[str, object]) -> None:
    context["ada"] = greeting_rot47("Ada")
    context["r2d2"] = greeting_rot47("R2-D2")


@then("Ada gives w6==@[ p52 and R2-D2 gives w6==@[ #a backslash sa")
def ada_and_r2d2_results(context: dict[str, object]) -> None:
    assert type(context["ada"]) is str
    assert type(context["r2d2"]) is str
    assert context["ada"] == "w6==@[ p52"
    assert context["r2d2"] == "w6==@[ #a\\sa"


@when("greeting_rot47 is called with Zo e-diaeresis")
def call_for_zoe(context: dict[str, object]) -> None:
    context["zoe"] = greeting_rot47(ZOE)


@then("it returns w6==@[ +@ followed by the unchanged e-diaeresis")
def zoe_result(context: dict[str, object]) -> None:
    assert type(context["zoe"]) is str
    assert context["zoe"] == "w6==@[ +@\N{LATIN SMALL LETTER E WITH DIAERESIS}"


@given("the names Ada, R2-D2, Zo e-diaeresis, and Mary Ann")
def round_trip_names(context: dict[str, object]) -> None:
    context["names"] = ("Ada", "R2-D2", ZOE, "Mary Ann")


@when("the ROT47 transform is applied to greeting_rot47 of each name")
def apply_rot47_again(context: dict[str, object]) -> None:
    context["results"] = [
        greeting_rot47(name).translate(ROT47_TABLE) for name in context["names"]
    ]


@then("each result equals greet of the same name")
def round_trip_results(context: dict[str, object]) -> None:
    assert context["results"] == [greet(name) for name in context["names"]]


@given("the invalid names empty, space-tab, None, and 42")
def invalid_names(context: dict[str, object]) -> None:
    context["names"] = ("", " \t", None, 42)


@when("greeting_rot47 is called with each invalid name")
def reject_invalid_names(context: dict[str, object]) -> None:
    errors = []
    for name in context["names"]:
        with pytest.raises(ValueError) as error:
            greeting_rot47(name)
        errors.append(str(error.value))
    context["errors"] = errors


@then("each call raises ValueError with message name must not be blank")
def invalid_name_errors(context: dict[str, object]) -> None:
    assert context["errors"] == ["name must not be blank"] * 4


@given("the README Library section")
def readme_library(context: dict[str, object]) -> None:
    context["readme"] = README.read_text(encoding="utf-8")


@when("the README Library example runs and prints greeting_rot47 of Ada")
def run_readme_example(context: dict[str, object]) -> None:
    readme = context["readme"]
    start = readme.index("```python\n") + len("```python\n")
    example = readme[start : readme.index("```", start)]
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    context["run"] = subprocess.run(
        [sys.executable, "-c", example + 'print(greeting_rot47("Ada"))\n'],
        capture_output=True,
        encoding="utf-8",
        env=env,
        check=False,
    )


@then(
    "it prints w6==@[ p52 and greeting_rot47 is listed in nmg_sdlc_smoke.__all__ "
    "with every prior export"
)
def example_output_and_export(context: dict[str, object]) -> None:
    result = context["run"]
    assert (result.returncode, result.stdout, result.stderr) == (
        0,
        "w6==@[ p52\n",
        "",
    )
    assert "greeting_rot47" in library.__all__
    expected = set(PRIOR_EXPORTS) | set(NEW_EXPORTS)
    assert expected <= set(library.__all__)


@then(
    "the README documents ROT47 of the complete greeting and the inherited "
    "invalid-name error"
)
def readme_prose(context: dict[str, object]) -> None:
    assert PROSE in context["readme"].splitlines()
