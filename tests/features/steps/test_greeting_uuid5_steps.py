import os
import subprocess
import sys
import uuid
from pathlib import Path

import pytest
from pytest_bdd import given, scenarios, then, when

import nmg_sdlc_smoke as library
from nmg_sdlc_smoke import greet, greeting_uuid5

scenarios("../add_greeting_uuid5_library_helper.feature")

README = Path(__file__).resolve().parents[3] / "README.md"
ZOE = "Zo\N{LATIN SMALL LETTER E WITH DIAERESIS}"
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
    "`greeting_uuid5` returns the version-5 UUID of the complete greeting (not the name alone), "
    "including the `Hello, ` prefix, in the URL namespace (`uuid.NAMESPACE_URL`) as a lowercase "
    "hyphenated 36-character `str`, so the same name always gives the same UUID and different "
    "names give different UUIDs; no Unicode normalization is applied, and it inherits "
    "`greet`'s `ValueError(\"name must not be blank\")` for empty, whitespace-only, and "
    "non-string names."
)


@pytest.fixture
def context() -> dict[str, object]:
    return {}


@given("the installed nmg_sdlc_smoke package")
def installed_package() -> None:
    assert callable(greeting_uuid5)


@when("greeting_uuid5 is called with Ada and R2-D2")
def call_for_ada_and_r2d2(context: dict[str, object]) -> None:
    context["ada"] = greeting_uuid5("Ada")
    context["r2d2"] = greeting_uuid5("R2-D2")


@then(
    "Ada gives 088ae7fb-68a3-5967-9be2-ac26c7c30231 and R2-D2 gives "
    "b7c2ecf6-7a8f-5295-b181-765fc378f457"
)
def ada_and_r2d2_results(context: dict[str, object]) -> None:
    assert type(context["ada"]) is str
    assert type(context["r2d2"]) is str
    assert context["ada"] == "088ae7fb-68a3-5967-9be2-ac26c7c30231"
    assert context["r2d2"] == "b7c2ecf6-7a8f-5295-b181-765fc378f457"


@given("the names Ada, R2-D2, Zo e-diaeresis, and Mary Ann")
def names_for_v5(context: dict[str, object]) -> None:
    context["names"] = ("Ada", "R2-D2", ZOE, "Mary Ann")


@when("greeting_uuid5 is called with each name")
def call_for_each_name(context: dict[str, object]) -> None:
    context["results"] = {name: greeting_uuid5(name) for name in context["names"]}


@then("Zo e-diaeresis gives b51e61ea-a172-5ac8-8146-327774e2705d")
def zoe_result(context: dict[str, object]) -> None:
    assert type(context["results"][ZOE]) is str
    assert context["results"][ZOE] == "b51e61ea-a172-5ac8-8146-327774e2705d"


@then("each result is a 36-character lowercase version-5 UUID equal to uuid5 of the URL namespace and greet of the name")
def each_result_is_uuid5(context: dict[str, object]) -> None:
    for name, result in context["results"].items():
        assert len(result) == 36
        assert result == result.lower()
        assert uuid.UUID(result).version == 5
        assert result == str(uuid.uuid5(uuid.NAMESPACE_URL, greet(name)))


@given("the names Ada and Ada with a trailing space")
def ada_and_trailing_space(context: dict[str, object]) -> None:
    context["names"] = ("Ada", "Ada ")


@when("greeting_uuid5 is called twice with Ada and once with Ada with a trailing space")
def call_for_determinism(context: dict[str, object]) -> None:
    context["first"] = greeting_uuid5("Ada")
    context["second"] = greeting_uuid5("Ada")
    context["trailing"] = greeting_uuid5("Ada ")


@then("both Ada results are equal and the trailing-space result differs")
def determinism_results(context: dict[str, object]) -> None:
    assert context["first"] == context["second"]
    assert context["trailing"] != context["first"]


@given("the invalid names empty, space-tab, None, and 42")
def invalid_names(context: dict[str, object]) -> None:
    context["names"] = ("", " \t", None, 42)


@when("greeting_uuid5 is called with each invalid name")
def reject_invalid_names(context: dict[str, object]) -> None:
    errors = []
    for name in context["names"]:
        with pytest.raises(ValueError) as error:
            greeting_uuid5(name)
        errors.append(str(error.value))
    context["errors"] = errors


@then("each call raises ValueError with message name must not be blank")
def invalid_name_errors(context: dict[str, object]) -> None:
    assert context["errors"] == ["name must not be blank"] * 4


@given("the README Library section")
def readme_library(context: dict[str, object]) -> None:
    context["readme"] = README.read_text(encoding="utf-8")


@when("the README Library example runs and prints greeting_uuid5 of Ada")
def run_readme_example(context: dict[str, object]) -> None:
    readme = context["readme"]
    start = readme.index("```python\n") + len("```python\n")
    example = readme[start : readme.index("```", start)]
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    context["run"] = subprocess.run(
        [sys.executable, "-c", example + 'print(greeting_uuid5("Ada"))\n'],
        capture_output=True,
        encoding="utf-8",
        env=env,
        check=False,
    )


@then(
    "it prints 088ae7fb-68a3-5967-9be2-ac26c7c30231 and greeting_uuid5 is listed "
    "in nmg_sdlc_smoke.__all__ with every prior export"
)
def example_output_and_export(context: dict[str, object]) -> None:
    result = context["run"]
    assert (result.returncode, result.stdout, result.stderr) == (
        0,
        "088ae7fb-68a3-5967-9be2-ac26c7c30231\n",
        "",
    )
    assert "greeting_uuid5" in library.__all__
    expected = set(PRIOR_EXPORTS) | set(NEW_EXPORTS) | {"greeting_rot47"}
    assert expected <= set(library.__all__)


@then(
    "the README documents the URL-namespace UUID5 of the complete greeting and the "
    "inherited invalid-name error"
)
def readme_prose(context: dict[str, object]) -> None:
    assert PROSE in context["readme"].splitlines()
