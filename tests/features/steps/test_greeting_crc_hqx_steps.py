import binascii
import os
import subprocess
import sys
from pathlib import Path

import pytest
from pytest_bdd import given, scenarios, then, when

import nmg_sdlc_smoke as library

scenarios("../add_greeting_crc_hqx_library_helper.feature")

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
    "greeting_sha224",
    "greeting_sha256",
    "greeting_sha384",
    "greeting_sha512",
    "greeting_sha3_224",
    "greeting_sha3_256",
    "greeting_sha3_384",
    "greeting_sha3_512",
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
    "greeting_utf16_length",
    "greeting_vowel_count",
    "greeting_word_count",
    "greeting_word_frequency",
    "greeting_word_lengths",
    "greeting_words",
)
PROSE = (
    "`greeting_crc_hqx` encodes the complete greeting (not the name alone), including "
    "the `Hello, ` prefix, as UTF-8 and returns its 16-bit CRC-CCITT (XMODEM, initial "
    "value 0) checksum from `binascii.crc_hqx` as an `int` between `0` and `65535`; "
    "no Unicode normalization is applied, so precomposed and decomposed spellings of a "
    "name produce different checksums, and it inherits `greet`'s "
    '`ValueError("name must not be blank")` for empty, whitespace-only, and '
    "non-string names."
)


@pytest.fixture
def context() -> dict[str, object]:
    return {}


@given("the installed nmg_sdlc_smoke package")
def installed_package() -> None:
    assert callable(library.greeting_crc_hqx)


@when(
    "greeting_crc_hqx is called with Ada, Zo U+00EB, U+674E U+96F7, and Ada space U+1F600"
)
def checksum_four_names(context: dict[str, object]) -> None:
    names = (
        "Ada",
        "Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}",
        "\N{CJK UNIFIED IDEOGRAPH-674E}\N{CJK UNIFIED IDEOGRAPH-96F7}",
        "Ada \N{GRINNING FACE}",
    )
    context["names"] = names
    context["results"] = [library.greeting_crc_hqx(name) for name in names]


@then("the results are 30200, then 23782, then 27226, then 59236")
def checksum_values(context: dict[str, object]) -> None:
    assert context["results"] == [30200, 23782, 27226, 59236]


@then(
    "each result is an int between 0 and 65535 equal to binascii crc_hqx of the UTF-8 "
    "greeting with initial value 0"
)
def checksum_contract(context: dict[str, object]) -> None:
    for name, result in zip(context["names"], context["results"], strict=True):
        assert type(result) is int
        assert 0 <= result <= 65535
        assert result == binascii.crc_hqx(library.greet(name).encode("utf-8"), 0)


@when("greeting_crc_hqx is called with Zoe U+0308")
def checksum_decomposed(context: dict[str, object]) -> None:
    context["result"] = library.greeting_crc_hqx("Zoe\N{COMBINING DIAERESIS}")
    context["precomposed"] = library.greeting_crc_hqx(
        "Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"
    )


@then("the result is 61560, which differs from the precomposed result 23782")
def decomposed_checksum(context: dict[str, object]) -> None:
    result = context["result"]
    assert type(result) is int
    assert result == 61560
    assert context["precomposed"] == 23782
    assert result != context["precomposed"]


@given("the invalid names empty, space-tab, None, and 42")
def invalid_names(context: dict[str, object]) -> None:
    context["names"] = ("", " \t", None, 42)


@when("greeting_crc_hqx is called with each invalid name")
def reject_invalid_names(context: dict[str, object]) -> None:
    errors = []
    for name in context["names"]:
        with pytest.raises(ValueError) as error:
            library.greeting_crc_hqx(name)
        errors.append(str(error.value))
    context["errors"] = errors


@then("each call raises ValueError with message name must not be blank")
def existing_validation(context: dict[str, object]) -> None:
    assert context["errors"] == ["name must not be blank"] * 4


@given("the README Library section")
def readme_library(context: dict[str, object]) -> None:
    context["readme"] = README.read_text(encoding="utf-8")


@when("the README Library example runs and prints greeting_crc_hqx of Ada")
def run_readme_example(context: dict[str, object]) -> None:
    readme = context["readme"]
    start = readme.index("```python\n") + len("```python\n")
    example = readme[start : readme.index("```", start)]
    context["run"] = subprocess.run(
        [sys.executable, "-c", example + 'print(greeting_crc_hqx("Ada"))\n'],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        check=False,
    )


@then(
    "it prints 30200 and greeting_crc_hqx is listed in nmg_sdlc_smoke.__all__ with "
    "every prior export"
)
def example_output_and_exports(context: dict[str, object]) -> None:
    result = context["run"]
    assert (result.returncode, result.stdout, result.stderr) == (0, "30200\n", "")
    assert "greeting_crc_hqx" in library.__all__
    assert set(PRIOR_EXPORTS) <= set(library.__all__)


@then(
    "the README documents the CRC-CCITT XMODEM 0 to 65535 result, no normalization, "
    "and the inherited invalid-name error"
)
def readme_prose(context: dict[str, object]) -> None:
    assert PROSE in context["readme"].splitlines()
