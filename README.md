# nmg-sdlc-smoke-python

A disposable Python SDLC smoke host used to exercise issue-to-spec-to-delivery workflows against a small, independently verifiable project.

## Requirements

- Python 3.12 or newer
- `VERSION` is the release source of truth; `pyproject.toml` reads it dynamically

## Install

```console
python -m pip install -e ".[dev]"
```

## Library

```python
from nmg_sdlc_smoke import (
    greet,
    greet_many,
    greeting_adler32,
    greeting_alnum_count,
    greeting_alternating_case,
    greeting_ascii85,
    greeting_ascii_count,
    greeting_average_word_length,
    greeting_base32,
    greeting_base64,
    greeting_base85,
    greeting_bigrams,
    greeting_trigrams,
    greeting_binary,
    greeting_blake2b,
    greeting_blake2s,
    greeting_bytes,
    greeting_capitalize,
    greeting_casefold,
    greeting_char_frequency,
    greeting_codepoint_sum,
    greeting_codepoints,
    greeting_unicode_names,
    greeting_consonant_count,
    greeting_crc32,
    greeting_crc_hqx,
    greeting_digit_count,
    greeting_ends_with_exclamation,
    greeting_ends_with_name,
    greeting_first_word,
    greeting_has_apostrophe,
    greeting_has_ascii_asterisk,
    greeting_has_asterisk,
    greeting_has_at_sign,
    greeting_has_backslash,
    greeting_has_backtick,
    greeting_has_colon,
    greeting_has_dollar,
    greeting_has_double_quote,
    greeting_has_equal,
    greeting_has_exclamation,
    greeting_has_exclamation_or_question,
    greeting_has_hash,
    greeting_has_percent,
    greeting_has_plus,
    greeting_has_question_mark,
    greeting_has_semicolon,
    greeting_has_slash,
    greeting_has_underscore,
    greeting_html_escaped,
    greeting_initials,
    greeting_is_ascii,
    greeting_is_printable,
    greeting_is_title,
    greeting_json,
    greeting_last_word,
    greeting_length,
    greeting_letter_count,
    greeting_longest_word,
    greeting_lowercase,
    greeting_lowercase_count,
    greeting_md5,
    greeting_morse,
    greeting_nato,
    greeting_nfc,
    greeting_nfd,
    greeting_nfkc,
    greeting_nfkd,
    greeting_non_ascii_count,
    greeting_octal,
    greeting_punctuation_count,
    greeting_without_punctuation,
    greeting_without_whitespace,
    greeting_punycode,
    greeting_quoted_printable,
    greeting_reversed,
    greeting_reversed_words,
    greeting_rot13,
    greeting_rot47,
    greeting_sha1,
    greeting_sha224,
    greeting_sha256,
    greeting_sha384,
    greeting_sha3_224,
    greeting_sha3_256,
    greeting_sha3_384,
    greeting_sha3_512,
    greeting_sha512,
    greeting_shake_128,
    greeting_shake_256,
    greeting_shell_quoted,
    greeting_shortest_word,
    greeting_slug,
    greeting_smoke_mxglcl4a,
    greeting_snake_case,
    greeting_sorted_chars,
    greeting_camel_case,
    greeting_pascal_case,
    greeting_constant_case,
    greeting_train_case,
    greeting_dot_case,
    greeting_path_case,
    greeting_cobol_case,
    greeting_space_count,
    greeting_starts_with_hello,
    greeting_swapcase,
    greeting_titlecase,
    greeting_url_encoded,
    greeting_unique_char_count,
    greeting_uppercase,
    greeting_uppercase_count,
    greeting_utf16_length,
    greeting_utf8_length,
    greeting_utf32_length,
    greeting_uuid5,
    greeting_vowel_count,
    greeting_without_vowels,
    greeting_word_count,
    greeting_word_frequency,
    greeting_word_lengths,
    greeting_words,
)

greet("Ada")  # "Hello, Ada"
greeting_ends_with_exclamation("Ada")  # "Hello, Ada!"
greet_many(["Ada", "Bob"])  # ["Hello, Ada", "Hello, Bob"]
greeting_length("Ada")  # 10
greeting_bytes("Ada")  # 10
greeting_codepoints("Ada")  # [72, 101, 108, 108, 111, 44, 32, 65, 100, 97]
greeting_codepoint_sum("Ada")  # 838
greeting_sorted_chars("Ada")  # " ,AHadello"
greeting_bigrams("Ada")  # ["He", "el", "ll", "lo", "o,", ", ", " A", "Ad", "da"]
greeting_trigrams("Ada")  # ["Hel", "ell", "llo", "lo,", "o, ", ", A", " Ad", "Ada"]
greeting_unicode_names("Ada")[-1]  # 'LATIN SMALL LETTER A'
greeting_char_frequency("Ada")  # {"H": 1, "e": 1, "l": 2, "o": 1, ",": 1, " ": 1, "A": 1, "d": 1, "a": 1}
greeting_utf16_length("Ada")  # 10
greeting_utf8_length("Ada")  # 10
greeting_utf32_length("Ada")  # 10
greeting_is_ascii("Ada")  # True
greeting_is_printable("Ada")  # True
greeting_is_printable("Ada\tLovelace")  # False
greeting_is_title("Ada")  # True
greeting_is_title("ada")  # False
greeting_casefold("Straße")  # "hello, strasse"
greeting_swapcase("Ada")  # "hELLO, aDA"
greeting_alternating_case("Ada")  # "hElLo, AdA"
greeting_titlecase("ada lovelace")  # "Hello, Ada Lovelace"
greeting_capitalize("Ada Lovelace")  # "Hello, ada lovelace"
greeting_uppercase("Ada")  # "HELLO, ADA"
greeting_lowercase("Ada")  # "hello, ada"
greeting_nfc("Chloe\u0301")  # "Hello, Chloé"
len(greeting_nfd("Chlo\u00e9"))  # 13
greeting_nfkc("\ufb01ona")  # "Hello, fiona"
greeting_nfkd("\ufb01ona")  # "Hello, fiona"
greeting_reversed("Ada")  # "adA ,olleH"
greeting_reversed_words("Mary Ann")  # "Ann Mary Hello,"
greeting_slug("Ada Lovelace")  # "hello-ada-lovelace"
greeting_smoke_mxglcl4a("Ada")  # "Hello, Ada [mxglcl4a]"
greeting_snake_case("Ada Lovelace")  # "hello_ada_lovelace"
greeting_camel_case("Ada Lovelace")  # "helloAdaLovelace"
greeting_pascal_case("Ada Lovelace")  # "HelloAdaLovelace"
greeting_constant_case("Ada Lovelace")  # "HELLO_ADA_LOVELACE"
greeting_train_case("Ada Lovelace")  # "Hello-Ada-Lovelace"
greeting_dot_case("Ada Lovelace")  # "hello.ada.lovelace"
greeting_path_case("Ada Lovelace")  # "hello/ada/lovelace"
greeting_cobol_case("Ada Lovelace")  # "HELLO-ADA-LOVELACE"
greeting_starts_with_hello("Ada")  # True
greeting_ends_with_name("Ada")  # True
greeting_has_apostrophe("O'Brien")  # True
greeting_has_apostrophe("Ada")  # False
greeting_has_apostrophe("O’Brien")  # False
greeting_has_ascii_asterisk("Ada*")  # True
greeting_has_ascii_asterisk("Ada")  # False
greeting_has_asterisk("Ada*")  # True
greeting_has_asterisk("Ada")  # False
greeting_has_asterisk("Ada∗")  # False
greeting_has_backslash("Ada\\")  # True
greeting_has_backslash("Ada")  # False
greeting_has_backtick("Ada`")  # True
greeting_has_backtick("Ada")  # False
greeting_has_backtick("Ada｀")  # False
greeting_has_at_sign("Ada@")  # True
greeting_has_at_sign("Ada")  # False
greeting_has_colon("Ada:")  # True
greeting_has_colon("Ada")  # False
greeting_has_dollar("Ada$")  # True
greeting_has_dollar("Ada")  # False
greeting_has_double_quote('Ada"')  # True
greeting_has_double_quote("Ada")  # False
greeting_has_equal("Ada=")  # True
greeting_has_equal("Ada")  # False
greeting_has_equal("Ada＝")  # False
greeting_has_exclamation("Ada!")  # True
greeting_has_exclamation("Ada")  # False
greeting_has_exclamation_or_question("Ada!")  # True
greeting_has_exclamation_or_question("Ada?")  # True
greeting_has_exclamation_or_question("Ada")  # False
greeting_has_hash("Ada#")  # True
greeting_has_hash("Ada")  # False
greeting_has_percent("Ada%")  # True
greeting_has_percent("Ada")  # False
greeting_has_plus("Ada+")  # True
greeting_has_plus("Ada")  # False
greeting_has_question_mark("Ada?")  # True
greeting_has_question_mark("Ada")  # False
greeting_has_semicolon("Ada;")  # True
greeting_has_semicolon("Ada")  # False
greeting_has_slash("Ada/")  # True
greeting_has_slash("Ada")  # False
greeting_has_underscore("Ada_")  # True
greeting_has_underscore("Ada")  # False
greeting_word_count("Ada")  # 2
greeting_word_count("Ada Lovelace")  # 3
greeting_words("Ada")  # ['Hello,', 'Ada']
greeting_word_lengths("Ada")  # [6, 3]
greeting_longest_word("Ada")  # 'Hello,'
greeting_shortest_word("Ada")  # 'Ada'
greeting_average_word_length("Ada")  # 4.5
greeting_first_word("Ada Lovelace")  # 'Hello,'
greeting_last_word("Ada Lovelace")  # 'Lovelace'
greeting_word_frequency("Bo Bo")  # {"Hello,": 1, "Bo": 2}
greeting_initials("Ada Lovelace")  # "HAL"
greeting_vowel_count("Ada")  # 4
greeting_without_vowels("Ada")  # "Hll, d"
greeting_consonant_count("Ada")  # 4
greeting_uppercase_count("Ada")  # 2
greeting_lowercase_count("Ada")  # 6
greeting_digit_count("R2D2")  # 2
greeting_space_count("Ada Lovelace")  # 2
greeting_punctuation_count("O'Brien")  # 2
greeting_without_punctuation("Ada")  # "Hello Ada"
greeting_without_whitespace("Ada")  # "Hello,Ada"
greeting_unique_char_count("Ada")  # 9
greeting_letter_count("Ada")  # 8
greeting_alnum_count("R2-D2")  # 9
greeting_non_ascii_count("Zoë")  # 1
greeting_ascii_count("Zoë")  # 9
greeting_sha256("Ada")  # "7da4681c4837bb56185adc6967f0c6847c33148afb0ba4aefac709465da75f66"
greeting_md5("Ada")  # "a4f502ca98cce831af61b0fe0a319382"
greeting_sha1("Ada")  # "991f190147e71279d8656214e556b36a22bf73e4"
greeting_sha512("Ada")  # "8abfe44c9cccb8990fcecac86c840fce7ccb1949a4eb49569c0f0cedc1481a8cdac6a37dd286d2d1d8175ebd63ff071b8882052d0a0bd874f88e03ad812215e2"
greeting_sha384("Ada")  # "81cbed2fa5e07b7ec1d2a13da4de9584c07ddbbb2748dc5711aaafb067c07b03c120099ddcd53135b382c0e3c6198f5d"
greeting_sha224("Ada")  # "316233754fcc3ee5160b0102d33639e694a894f689633ca5d2d679ad"
greeting_sha3_224("Ada")  # "4f8b1b1e2d62e0fc1292bbc88641b8883bcccc2d0087052131c359aa"
greeting_sha3_256("Ada")  # "8fe4a55d0487c2a730a2f841a99b44d01ca1f235c30ab3a452af08ca7cd531d4"
greeting_sha3_384("Ada")  # "1a0e27fabec84a7b6ff60b8feb3cb3a8f6c3838c4242005c74f61de0149c524ac44e5f4d417d35726285bd9ee10b470b"
greeting_sha3_512("Ada")  # "0817552f59fade788cc6bfaff1161167b75c5f73a5c0f314be498ad984301ae1a4adf9b9770cd68d4af5d3093d061a5e3b6b306117803a6f359d98cb862a8611"
greeting_blake2b("Ada")  # "dacd0313406557f10115a4268fb435f4452c16872be1455fdf41b27fdcd3d1e6dba61210d8b48f846b7c23c68527c53c13bb10e794168d286a376d63513939d4"
greeting_blake2s("Ada")  # "68d52139de7dbb117ec790dad9989297d2dc4914ebd9b4d177d0e5da344edb14"
greeting_shake_128("Ada")  # "a3930308111b74c13946954b166ee4057689ba55b2b95de0cebdf8f299818774"
greeting_shake_256("Ada")  # "51412b094871bbe3e276da7fa1fad8bd4bfae7cfbeb88db9e732d1f32461e67c41e270771c528e629790ba47af4772e92632de0b5b8f63cf801ef7eb8d6a29a7"
greeting_base64("Ada")  # "SGVsbG8sIEFkYQ=="
greeting_base32("Ada")  # "JBSWY3DPFQQECZDB"
greeting_base85("Ada")  # "NM&qnZ!91|WMK"
greeting_ascii85("Ada")  # "87cURD_*\"sA75"
greeting_url_encoded("Ada")  # "Hello%2C%20Ada"
greeting_html_escaped("<Ada & Bo>")  # "Hello, &lt;Ada &amp; Bo&gt;"
greeting_json("Ada")  # '"Hello, Ada"'
greeting_shell_quoted("Ada")  # "'Hello, Ada'"
greeting_punycode("Zoë")  # "Hello, Zo-34a"
greeting_binary("Hi")  # "01001000 01100101 01101100 01101100 01101111 00101100 00100000 01001000 01101001"
greeting_octal("Hi")  # "110 145 154 154 157 054 040 110 151"
greeting_quoted_printable("Zoë")  # "Hello, Zo=C3=AB"
greeting_rot13("Ada")  # "Uryyb, Nqn"
greeting_rot47("Ada")  # "w6==@[ p52"
greeting_morse("Ada")  # ".... . .-.. .-.. --- --..-- / .- -.. .-"
greeting_nato("Ada")  # "Hotel Echo Lima Lima Oscar Alfa Delta Alfa"
greeting_crc32("Ada")  # 2761732226
greeting_adler32("Ada")  # 312279879
greeting_crc_hqx("Ada")  # 30200
greeting_uuid5("Ada")  # "088ae7fb-68a3-5967-9be2-ac26c7c30231"
```

`greet` rejects blank, whitespace-only, and non-string names with `ValueError("name must not be blank")`.
`greeting_is_printable` returns `str.isprintable()` of the complete greeting (not the name alone), including the `Hello, ` prefix, so it is `True` when every character is printable (the ASCII space counts as printable) and `False` when any character, such as a tab or newline, is not; no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_is_title` returns `str.istitle()` of the complete greeting (not the name alone), including the `Hello, ` prefix, so it is `True` when every cased word starts with an uppercase character followed only by lowercase characters (for example `Ada`, `Ada Lovelace`, or `O'Neil`) and `False` otherwise (for example `ada`, `ADA`, or `McAdam`); no case conversion or Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_casefold` applies Unicode casefolding to the complete greeting and uses the same validation as `greet`; it does not change `greet` or CLI output.
`greeting_codepoints` returns a new `list[int]` of `ord()` values for each character of the complete greeting (not the name alone), including the `Hello, ` prefix, so a character outside the Basic Multilingual Plane contributes exactly one code point (for example `Ada` gives `[72, 101, 108, 108, 111, 44, 32, 65, 100, 97]`); no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_codepoint_sum` returns the `int` sum of the `ord()` values of every character of the complete greeting (not the name alone), including the `Hello, ` prefix, so it always equals `sum(greeting_codepoints(name))` (for example `Ada` gives `838`); no Unicode normalization or case change is applied, so precomposed and decomposed forms of the same visible name give different sums, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.

`greeting_sorted_chars` returns the characters of the complete greeting (not the name alone), including the `Hello, ` prefix, sorted in ascending Unicode code-point order as a `str` with duplicates kept (for example `Ada` gives ` ,AHadello`), so spaces and punctuation sort before uppercase letters, which sort before lowercase letters; no case folding or Unicode normalization is applied, so a combining mark sorts as its own code point, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.

`greeting_bigrams` returns a new `list[str]` of the overlapping two-character substrings of the complete greeting (not the name alone), including the `Hello, ` prefix, in greeting order with duplicates kept, so its length is always one less than the greeting's length in code points (for example `Ada` gives `['He', 'el', 'll', 'lo', 'o,', ', ', ' A', 'Ad', 'da']`); no Unicode normalization or case change is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_trigrams` returns a new `list[str]` of the overlapping three-character substrings of the complete greeting (not the name alone), including the `Hello, ` prefix, in greeting order with duplicates kept, so its length is always two less than the greeting's length in code points (for example `Ada` gives `['Hel', 'ell', 'llo', 'lo,', 'o, ', ', A', ' Ad', 'Ada']`); no Unicode normalization or case change is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.

`greeting_unicode_names` returns a new `list[str]` with the Unicode character name of each code point of the complete greeting (not the name alone), including the `Hello, ` prefix, so a character outside the Basic Multilingual Plane contributes exactly one name (for example the last entry for `Ada` is `LATIN SMALL LETTER A`); a code point with no Unicode name, such as a control character or an unassigned code point, is given as a `U+XXXX` placeholder in uppercase hexadecimal with at least four digits (for example `U+0001`); no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.

`greeting_char_frequency` returns a new plain `dict[str, int]` mapping each character (Unicode code point) of the complete greeting (not the name alone), including the `Hello, ` prefix, comma, and spaces, to the number of times it occurs; keys are case-sensitive and appear in the order each character first occurs (for example `Ada` gives `{"H": 1, "e": 1, "l": 2, "o": 1, ",": 1, " ": 1, "A": 1, "d": 1, "a": 1}`), no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_utf16_length` returns the number of UTF-16 code units in the complete greeting (not the name alone), including the `Hello, ` prefix and excluding any byte-order mark, so a character outside the Basic Multilingual Plane counts as two units (for example `Ada` gives `10` and `😀` gives `9`); no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.

`greeting_utf8_length` returns the number of bytes in the UTF-8 encoding of the complete greeting (not the name alone), including the `Hello, ` prefix, so a non-ASCII character counts as its multi-byte UTF-8 width (for example `Ada` gives `10` and `😀` gives `11`); no Unicode normalization is applied, so precomposed and decomposed spellings of a name can produce different lengths, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.

`greeting_utf32_length` returns the number of UTF-32 code units in the complete greeting (not the name alone), including the `Hello, ` prefix and excluding any byte-order mark, so every code point, including a character outside the Basic Multilingual Plane, counts as one unit (for example `Ada` gives `10` and `😀` gives `8`); no Unicode normalization is applied, so precomposed and decomposed spellings of a name can produce different lengths, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_swapcase` returns `str.swapcase()` of the complete greeting (not the name alone), including the `Hello, ` prefix, so uppercase characters become lowercase, lowercase characters become uppercase, and uncased characters are unchanged (for example `Ada` gives `hELLO, aDA`); no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_alternating_case` returns the complete greeting (not the name alone), including the `Hello, ` prefix, with its letters in alternating case: the first character for which `str.isalpha()` is true is lowercased, the second uppercased, and so on, while spaces, punctuation, digits, and combining marks are copied unchanged and do not advance the alternation (for example `Ada` gives `hElLo, AdA` and `R2-D2` gives `hElLo, R2-d2`); uncased letters such as `李` still advance the alternation, no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_titlecase` returns `str.title()` of the complete greeting (not the name alone), including the `Hello, ` prefix, so each run of letters starts with an uppercase character followed by lowercase characters, and a letter after a digit or apostrophe also starts a new run (for example `ada lovelace` gives `Hello, Ada Lovelace` and `o'brien` gives `Hello, O'Brien`); it matches `nmg-smoke --titlecase` output without the trailing newline, applies no Unicode normalization, and inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_capitalize` returns `str.capitalize()` of the complete greeting (not the name alone), including the `Hello, ` prefix, so the first character stays uppercase and every other cased character becomes lowercase while uncased characters are unchanged (for example `Ada Lovelace` gives `Hello, ada lovelace`); no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_uppercase` returns `str.upper()` of the complete greeting (not the name alone), including the `Hello, ` prefix, using full Unicode upper-casing so a character such as `ß` expands to `SS` while uncased characters are unchanged (for example `Ada` gives `HELLO, ADA`); it matches `nmg-smoke --uppercase` output without the trailing newline, applies no Unicode normalization, and inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_lowercase` returns `str.lower()` of the complete greeting (not the name alone), including the `Hello, ` prefix, so cased characters become lowercase without case folding (for example `Ada` gives `hello, ada` and `Straße` keeps its `ß` as `hello, straße`) while uncased characters are unchanged; it matches `nmg-smoke --lowercase` output without the trailing newline, applies no Unicode normalization, and inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_nfc` returns the complete greeting (not the name alone), including the `Hello, ` prefix, in Unicode Normalization Form C using `unicodedata.normalize("NFC", ...)`, so a base character followed by combining marks is composed into its precomposed form where one exists (for example `Chloe` plus U+0301 gives `Hello, Chloé`) and already-composed text is unchanged; only canonical composition is applied, so compatibility characters such as `ﬁ` are kept and no case, whitespace, or accent stripping change is made, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_nfd` returns the complete greeting (not the name alone), including the `Hello, ` prefix, in Unicode Normalization Form D using `unicodedata.normalize("NFD", ...)`, so a precomposed character is decomposed into its base character followed by combining marks (for example `Chloé` gives `Hello, Chloe` plus U+0301, 13 code points) and text with no decomposable characters is unchanged; only canonical decomposition is applied, so compatibility characters such as `ﬁ` are kept and no case, whitespace, or accent stripping change is made, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_nfkc` returns the complete greeting (not the name alone), including the `Hello, ` prefix, in Unicode Normalization Form KC using `unicodedata.normalize("NFKC", ...)`, so compatibility characters are replaced by their standard equivalents (for example `ﬁona` gives `Hello, fiona`, full-width `Ａｄａ` gives `Hello, Ada`, and a no-break space becomes a regular space) and the result is canonically composed (for example `Chloe` plus U+0301 gives `Hello, Chloé`); already-normalized text is unchanged, no case change, whitespace collapsing, or accent stripping is made, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_nfkd` returns the complete greeting (not the name alone), including the `Hello, ` prefix, in Unicode Normalization Form KD using `unicodedata.normalize("NFKD", ...)`, so compatibility characters are replaced by their compatibility equivalents (for example `ﬁona` gives `Hello, fiona`, full-width `Ａda` gives `Hello, Ada`, and `Ada²` gives `Hello, Ada2`) and precomposed characters are decomposed into a base character followed by combining marks (for example `Chloé` gives `Hello, Chloe` plus U+0301, 13 code points); already-normalized text is unchanged, no case change, whitespace collapsing, or accent stripping is made, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_reversed` reverses the complete greeting by Unicode code point (not by grapheme cluster) and uses the same validation as `greet`; it does not change `greet` or CLI output.
`greeting_reversed_words` splits the complete greeting (not the name alone), including the `Hello,` word, on runs of whitespace and returns its words in reverse order joined by single spaces in a `str` (for example `Mary Ann` gives `Ann Mary Hello,`); characters inside each word keep their order, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_slug` returns a lowercase ASCII slug of the complete greeting (not the name alone): it applies Unicode NFKD normalization and drops combining marks (so `Zoë` gives `hello-zoe`), lowercases, replaces every run of characters other than `a`–`z` and `0`–`9` with a single `-`, and trims leading and trailing `-` (for example `Ada Lovelace` gives `hello-ada-lovelace`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_smoke_mxglcl4a` returns the complete greeting followed by the literal suffix ` [mxglcl4a]` (for example `Ada` gives `Hello, Ada [mxglcl4a]`); it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_snake_case` returns the complete greeting (not the name alone) as a lowercase ASCII snake_case `str`: it applies the same normalization as `greeting_slug` but uses `_` as the separator, so it applies Unicode NFKD normalization and drops combining marks (so `Zoë` gives `hello_zoe`), lowercases, replaces every run of characters other than `a`–`z` and `0`–`9` with a single `_`, and trims leading and trailing `_` (for example `Ada Lovelace` gives `hello_ada_lovelace`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_camel_case` returns the complete greeting (not the name alone) as a lowerCamelCase ASCII `str`: it splits the `greeting_snake_case` result on `_`, keeps the first part, uppercases the first character of each later part, and joins the parts with no separator, so it inherits the same normalization (for example `Ada Lovelace` gives `helloAdaLovelace`, `Zoë` gives `helloZoe`, and `R2-D2` gives `helloR2D2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_pascal_case` returns the complete greeting (not the name alone) as an UpperCamelCase (PascalCase) ASCII `str`: it splits the `greeting_snake_case` result on `_`, uppercases the first character of every part, and joins the parts with no separator, so it inherits the same normalization (for example `Ada Lovelace` gives `HelloAdaLovelace`, `Zoë` gives `HelloZoe`, and `R2-D2` gives `HelloR2D2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_constant_case` returns the complete greeting (not the name alone) as a CONSTANT_CASE (SCREAMING_SNAKE_CASE) ASCII `str`: it uppercases the `greeting_snake_case` result, so it inherits the same normalization (for example `Ada Lovelace` gives `HELLO_ADA_LOVELACE`, `Zoë` gives `HELLO_ZOE`, and `R2-D2` gives `HELLO_R2_D2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_train_case` returns the complete greeting (not the name alone) as a Train-Case ASCII `str`: it capitalizes the first character of each word of the `greeting_snake_case` result and joins the words with hyphens, so it inherits the same normalization (for example `Ada Lovelace` gives `Hello-Ada-Lovelace`, `Zoë` gives `Hello-Zoe`, and `R2-D2` gives `Hello-R2-D2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_dot_case` returns the complete greeting (not the name alone) as a dot.case ASCII `str`: it joins the words of the `greeting_snake_case` result with dots, so it inherits the same normalization (for example `Ada Lovelace` gives `hello.ada.lovelace`, `Zoë` gives `hello.zoe`, and `R2-D2` gives `hello.r2.d2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_path_case` returns the complete greeting (not the name alone) as a path/case ASCII `str`: it joins the words of the `greeting_snake_case` result with `/`, so it inherits the same normalization (for example `Ada Lovelace` gives `hello/ada/lovelace`, `Zoë` gives `hello/zoe`, and `R2-D2` gives `hello/r2/d2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_cobol_case` returns the complete greeting (not the name alone) as a COBOL-CASE ASCII `str`: it joins the uppercased words of the `greeting_snake_case` result with `-`, so it inherits the same normalization (for example `Ada Lovelace` gives `HELLO-ADA-LOVELACE`, `Zoë` gives `HELLO-ZOE`, and `R2-D2` gives `HELLO-R2-D2`); characters with no ASCII base, such as `李`, act as separators, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_word_count` counts whitespace-separated words in the complete greeting using Python's `str.split()` semantics and the same validation as `greet`.
`greeting_words` returns a new `list[str]` of the whitespace-separated words of the complete greeting (not the name alone), using Python's `str.split()` semantics so runs of any whitespace separate words and punctuation stays attached (for example `Ada` gives `['Hello,', 'Ada']`); its length always equals `greeting_word_count`, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_word_lengths` returns a new `list[int]` with the length in Unicode code points of each whitespace-separated word of the complete greeting (not the name alone), in order, using the same `str.split()` words as `greeting_words` so runs of any whitespace separate words, no empty words appear, and punctuation stays attached (for example `Ada` gives `[6, 3]`); no Unicode normalization is applied, its length always equals `greeting_word_count`, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_longest_word` returns the longest whitespace-separated word of the complete greeting (not the name alone) as a `str`, using the same `str.split()` words as `greeting_words` with punctuation attached and length measured in Unicode code points with no normalization; when several words share the greatest length the first one wins (for example `Ada` gives `Hello,` and `Ada Lovelace` gives `Lovelace`), and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_shortest_word` returns the shortest whitespace-separated word of the complete greeting (not the name alone) as a `str`, using the same `str.split()` words as `greeting_words` with punctuation attached and length measured in Unicode code points with no normalization; when several words share the smallest length the first one wins (for example `Ada` gives `Ada` and `Bertha` gives `Hello,`), and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_average_word_length` returns the mean length of the whitespace-separated words of the complete greeting (not the name alone) as an unrounded `float`, using the same `str.split()` words as `greeting_words` with punctuation attached and length measured in Unicode code points with no normalization (for example `Ada` gives `4.5` and `Bertha` gives `6.0`), and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_first_word` returns the first whitespace-separated word of the complete greeting (not the name alone) as a `str`, using the same `str.split()` words as `greeting_words` and returning that word unchanged with the comma attached and no case change or Unicode normalization (so every valid name gives `Hello,`), and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_last_word` returns the last whitespace-separated word of the complete greeting (not the name alone) as a `str`, using the same `str.split()` words as `greeting_words` and returning that word unchanged with punctuation attached and no case change or Unicode normalization (for example `Ada` gives `Ada` and `Ada Lovelace` gives `Lovelace`), and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_word_frequency` returns a new plain `dict[str, int]` mapping each whitespace-separated word of the complete greeting (not the name alone) to the number of times it occurs, using the same `str.split()` words as `greeting_words`; keys are the words unchanged and case-sensitive, with punctuation attached and no Unicode normalization, and appear in the order each word first occurs (for example `Bo Bo` gives `{"Hello,": 1, "Bo": 2}`), so the values always sum to `greeting_word_count(name)`, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_initials` returns a `str` made of the first character of each whitespace-separated word of the complete greeting (not the name alone), using the same `str.split()` words as `greeting_words` with the original case preserved and no separator (for example `Ada Lovelace` gives `HAL` and `ada lovelace` gives `Hal`); its length always equals `greeting_word_count`, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_vowel_count` counts the ten ASCII vowels `a e i o u A E I O U` in the complete greeting (not the name alone); `y`, accented, and fullwidth letters are not counted, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_without_vowels` returns the complete greeting (not the name alone), including the `Hello, ` prefix, as a `str` with every one of the ten ASCII vowels `a e i o u A E I O U` removed and all other characters kept in order (for example `Ada` gives `Hll, d`); `y`, accented, and fullwidth letters are kept, no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_consonant_count` counts the 42 ASCII consonant letters (every letter `A`–`Z` and `a`–`z` except `a e i o u A E I O U`, so `y` and `Y` count) in the complete greeting (not the name alone); vowels, digits, spaces, punctuation, accented, and fullwidth letters are not counted, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_uppercase_count` counts the 26 ASCII capitals `A`–`Z` in the complete greeting (not the name alone), including the `H` in `Hello`; lowercase, accented, and fullwidth letters are not counted, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_lowercase_count` counts the 26 ASCII lowercase letters `a`–`z` in the complete greeting (not the name alone), including the `ello` in `Hello`; uppercase, accented, and fullwidth letters are not counted, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_digit_count` counts the ten ASCII digits `0`–`9` in the complete greeting (not the name alone); fullwidth, other-script, and superscript digits are not counted, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_space_count` counts the ASCII space U+0020 in the complete greeting (not the name alone), including the space after `Hello,`; tabs, newlines, no-break spaces, and other Unicode whitespace are not counted, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_punctuation_count` counts the 32 ASCII punctuation characters in Python's `string.punctuation` in the complete greeting (not the name alone), including the comma after `Hello`; non-ASCII punctuation and look-alikes such as `！`, `’`, and `、` are not counted, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_without_punctuation` returns the complete greeting (not the name alone), including the `Hello, ` prefix, as a `str` with every one of the 32 ASCII punctuation characters in Python's `string.punctuation` removed and all other characters kept in order (for example `Ada` gives `Hello Ada`); whitespace is kept without collapsing, non-ASCII characters such as `¡`, `—`, and accented letters are kept, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_without_whitespace` returns the complete greeting (not the name alone), including the `Hello, ` prefix, as a `str` with every character for which `str.isspace()` is `True` removed and all other characters kept in order (for example `Ada` gives `Hello,Ada`); ASCII and Unicode whitespace such as tabs, newlines, and the non-breaking space U+00A0 are removed, punctuation and non-ASCII letters are kept, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_unique_char_count` counts the distinct Unicode code points in the complete greeting (not the name alone), including the characters of `Hello, `; the count is case-sensitive and applies no Unicode normalization, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_letter_count` counts the characters in the complete greeting (not the name alone) for which `str.isalpha()` is true, including the five letters of `Hello`; non-ASCII letters such as `ë` are counted, while digits, spaces, and punctuation are not, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_alnum_count` counts the characters in the complete greeting (not the name alone) for which `str.isalnum()` is true, including the five letters of `Hello`, so `Ada` gives `8` and `R2-D2` gives `9`; non-ASCII letters such as `ë` and Unicode digits such as U+0663 are counted, while spaces, punctuation, combining marks, and emoji are not, no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_non_ascii_count` counts the Unicode code points above U+007F in the complete greeting (not the name alone), so `Ada` gives `0` and `Zoë` gives `1`; it counts code points rather than UTF-8 bytes or grapheme clusters and applies no Unicode normalization, so `Zoe` plus U+0308 also gives `1`, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_ascii_count` counts the Unicode code points at or below U+007F in the complete greeting (not the name alone), so `Ada` gives `10` and `Zoë` gives `9`; it counts code points rather than UTF-8 bytes or grapheme clusters and applies no Unicode normalization, so `Zoe` plus U+0308 gives `10`, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_sha256` encodes the complete greeting (not the name alone) as UTF-8 and returns its SHA-256 digest as 64 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_md5` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its MD5 digest from `hashlib.md5` as 32 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_sha1` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its SHA-1 digest from `hashlib.sha1` as 40 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_sha512` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its SHA-512 digest from `hashlib.sha512` as 128 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_sha384` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its SHA-384 digest from `hashlib.sha384` as 96 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_sha224` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its SHA-224 digest from `hashlib.sha224` as 56 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_sha3_224` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its SHA3-224 digest from `hashlib.sha3_224` as 56 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_sha3_256` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its SHA3-256 digest from `hashlib.sha3_256` as 64 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_sha3_384` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its SHA3-384 digest from `hashlib.sha3_384` as 96 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_sha3_512` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its SHA3-512 digest from `hashlib.sha3_512` as 128 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_blake2b` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its BLAKE2b digest from `hashlib.blake2b` with default parameters (64-byte digest, no key, salt, or personalization) as 128 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_blake2s` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its BLAKE2s digest from `hashlib.blake2s` with default parameters (32-byte digest, no key, salt, or personalization) as 64 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_shake_128` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its SHAKE-128 output from `hashlib.shake_128` with a fixed 32-byte length as 64 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_shake_256` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its SHAKE-256 output from `hashlib.shake_256` with a fixed 64-byte length as 128 lowercase hexadecimal characters; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different digests, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_base64` encodes the complete greeting (not the name alone) as UTF-8 and returns its standard Base64 encoding as a `str`, using the RFC 4648 alphabet with `+` and `/`, `=` padding, and no line breaks; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different results, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_base32` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its standard Base32 encoding from `base64.b32encode` as a `str`, using the RFC 4648 alphabet of uppercase `A`–`Z` and `2`–`7`, `=` padding, and no line breaks; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different results, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_base85` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its Base85 encoding from `base64.b85encode` as a `str`, using the RFC 1924 alphabet with no padding, no `<~ ~>` delimiters, and no line breaks; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different results, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_ascii85` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its Ascii85 encoding from `base64.a85encode` with default arguments as a `str`, with no `<~ ~>` delimiters, no `y` folding of spaces, and no line wrapping; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different results, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_rot13` applies ROT13 to the complete greeting (not the name alone), rotating only the ASCII letters `A`–`Z` and `a`–`z` by 13 places within their case and leaving every other character, including non-ASCII letters, unchanged; applying ROT13 again restores the greeting, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_rot47` applies ROT47 to the complete greeting (not the name alone), rotating every character from `!` through `~` (code points 33–126) by 47 places within that range, so letters, digits, and punctuation all change, and leaving every other character, including the space and non-ASCII characters, unchanged; applying ROT47 again restores the greeting, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_morse` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as International Morse code (for example `Ada` gives `.... . .-.. .-.. --- --..-- / .- -.. .-`): ASCII letters are matched case-insensitively, together with the digits `0`–`9` and the punctuation `. , ? ' ! / ( ) & : ; = + - _ " $ @`; codes within a word are separated by one space and words (runs of whitespace) by ` / `; any other character, including non-ASCII letters, raises `ValueError("greeting contains characters without Morse code")`, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_nato` spells the complete greeting (not the name alone), including the `Hello, ` prefix, with NATO phonetic alphabet code words (for example `Ada` gives `Hotel Echo Lima Lima Oscar Alfa Delta Alfa`): ASCII letters are matched case-insensitively using the ICAO spellings, including `Alfa`, `Juliett`, and `X-ray`; code words are separated by one space; characters that are not letters, such as whitespace, punctuation, digits, and emoji, are skipped; any non-ASCII letter raises `ValueError("greeting contains letters without NATO code words")`, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_url_encoded` percent-encodes the complete greeting (not the name alone) as UTF-8 with uppercase hex digits, leaving only `A`–`Z`, `a`–`z`, `0`–`9`, `-`, `.`, `_`, and `~` unencoded (so a space becomes `%20` and `/` becomes `%2F`); `urllib.parse.unquote` restores the greeting, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_html_escaped` escapes the complete greeting (not the name alone), including the `Hello, ` prefix, with `html.escape` and its default `quote=True`, so `&`, `<`, `>`, `"`, and `'` become `&amp;`, `&lt;`, `&gt;`, `&quot;`, and `&#x27;` while every other character, including non-ASCII, is unchanged; it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_json` returns `json.dumps` of the complete greeting (not the name alone), including the `Hello, ` prefix, with default settings, so the result is a JSON string literal with surrounding double quotes in which `"`, `\`, and control characters are escaped and every non-ASCII character becomes a `\uXXXX` escape (for example `Ada` gives `"Hello, Ada"`); decoding it with `json.loads` returns the greeting, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_shell_quoted` returns `shlex.quote` of the complete greeting (not the name alone), including the `Hello, ` prefix, so the result is always wrapped in single quotes, each embedded `'` becomes `'"'"'`, and shell metacharacters such as `$`, `;`, and backticks stay literal (for example `Ada` gives `'Hello, Ada'`); splitting it with `shlex.split` returns the greeting as one argument, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_punycode` returns the Punycode encoding of the complete greeting (not the name alone), including the `Hello, ` prefix, as an ASCII `str`: ASCII characters are kept in order, followed by `-` and the encoded non-ASCII characters (for example `Ada` gives `Hello, Ada-` and `Zoë` gives `Hello, Zo-34a`); decoding it with the `punycode` codec returns the greeting, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_binary` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its bytes as space-separated, zero-padded 8-bit binary octets in a `str` (for example `Hi` gives `01001000 01100101 01101100 01101100 01101111 00101100 00100000 01001000 01101001`); non-ASCII characters produce one octet per UTF-8 byte, no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_octal` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its bytes as space-separated, zero-padded 3-digit octal values in a `str` (for example `Hi` gives `110 145 154 154 157 054 040 110 151`); non-ASCII characters produce one octal value per UTF-8 byte, no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_quoted_printable` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its quoted-printable form from `quopri.encodestring` with default options as an ASCII `str`, so `=` and non-ASCII bytes become `=XX` escapes with uppercase hex digits and trailing whitespace is escaped while other printable ASCII is unchanged; no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_crc32` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its unsigned CRC-32 checksum from `zlib.crc32` as an `int` between `0` and `4294967295`; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different checksums, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_adler32` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its unsigned Adler-32 checksum from `zlib.adler32` as an `int` between `0` and `4294967295`; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different checksums, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_crc_hqx` encodes the complete greeting (not the name alone), including the `Hello, ` prefix, as UTF-8 and returns its 16-bit CRC-CCITT (XMODEM, initial value 0) checksum from `binascii.crc_hqx` as an `int` between `0` and `65535`; no Unicode normalization is applied, so precomposed and decomposed spellings of a name produce different checksums, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_uuid5` returns the version-5 UUID of the complete greeting (not the name alone), including the `Hello, ` prefix, in the URL namespace (`uuid.NAMESPACE_URL`) as a lowercase hyphenated 36-character `str`, so the same name always gives the same UUID and different names give different UUIDs; no Unicode normalization is applied, and it inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_has_semicolon` checks for a literal `;` in the complete greeting and uses the same name validation as `greet`.
`greeting_has_colon` checks for a literal `:` in the complete greeting and uses the same invalid-name validation as `greet`.
`greeting_has_dollar` checks for a literal `$` in the complete greeting (not the fullwidth `＄`) and inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_has_double_quote` checks for a literal `"` in the complete greeting (not the fullwidth `＂`) and inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_has_underscore` checks for a literal `_` (U+005F) in the completed greeting (not the fullwidth `＿`) and inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_has_ascii_asterisk` checks for a literal ASCII `*` in the completed greeting and inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_has_asterisk` matches only a literal ASCII `*` (U+002A) in the completed greeting, not U+2217 `∗`, and inherits `greet`'s `ValueError("name must not be blank")`.
`greeting_has_backtick` matches only a literal ASCII backtick (U+0060) in the complete greeting, not the fullwidth lookalike U+FF40, and inherits `greet`'s `ValueError("name must not be blank")`.

`greeting_has_backslash` matches only a literal ASCII backslash `\` (U+005C) in the completed greeting, not `/` (U+002F), the fullwidth `＼` (U+FF3C), or `∖` (U+2216), and inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_has_at_sign` checks for a literal `@` in the completed greeting and uses the same name validation as `greet`.
`greeting_has_equal` matches only a literal ASCII `=` in the complete greeting (not a fullwidth `＝`) and inherits `greet`'s invalid-name `ValueError`.
`greeting_has_exclamation` checks for a literal `!` in the completed greeting (not the fullwidth `！`) and inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_has_exclamation_or_question` checks whether the completed greeting contains a literal `!` or `?` (not the fullwidth `！` or `？`) and inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_has_hash` checks for a literal `#` in the complete greeting and uses the same invalid-name validation as `greet`.
`greeting_has_question_mark` checks for a literal `?` in the complete greeting and uses the same invalid-name validation as `greet`.
`greeting_has_percent` checks for a literal `%` in the complete greeting and uses the same invalid-name validation as `greet`.
`greeting_has_plus` checks for a literal `+` in the complete greeting and uses the same invalid-name validation as `greet`.
`greeting_has_slash` checks for a literal `/` in the complete greeting (not the fullwidth `／`) and inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.
`greeting_has_apostrophe` checks for a literal ASCII `'` (U+0027) in the completed greeting (not `’` U+2019, `ʼ` U+02BC, or `` ` `` U+0060) and inherits `greet`'s `ValueError("name must not be blank")` for empty, whitespace-only, and non-string names.

## CLI

```console
$ nmg-smoke Ada
Hello, Ada
```

Use `--uppercase` to capitalize the complete greeting:

```console
$ nmg-smoke --uppercase Ada
HELLO, ADA
```

Use `--lowercase` to lowercase the complete greeting:

```console
$ nmg-smoke --lowercase Ada
hello, ada
```

Lowercasing uses Python `str.lower()` and applies before the literal prefix, so
prefix text keeps its original case. Combining `--lowercase` with `--uppercase`
is rejected with exit status 2.

Use `--swapcase` to invert the letter case of the complete greeting:

```console
$ nmg-smoke --swapcase Ada
hELLO, aDA
```

Case swapping uses Python `str.swapcase()` and applies before the literal
prefix, so prefix text keeps its original case. Combining `--swapcase` with
`--uppercase` or `--lowercase` is rejected with exit status 2.

Use `--titlecase` to title-case the complete greeting:

```console
$ nmg-smoke --titlecase ada
Hello, Ada
```

Title-casing uses Python `str.title()` and applies before the literal prefix,
so prefix text keeps its original case. Combining `--titlecase` with
`--uppercase`, `--lowercase`, or `--swapcase` is rejected with exit status 2.

Use `--casefold` to casefold the complete greeting for caseless comparison:

```console
$ nmg-smoke --casefold Straße
hello, strasse
```

Casefolding uses Python `str.casefold()` and applies before the literal prefix,
so prefix text keeps its original case. Combining `--casefold` with
`--uppercase`, `--lowercase`, `--swapcase`, or `--titlecase` is rejected with
exit status 2.

Use `--repeat COUNT` to print the greeting once per line:

```console
$ nmg-smoke --repeat 3 Ada
Hello, Ada
Hello, Ada
Hello, Ada
```

Use `--prefix TEXT` to prepend text exactly as supplied:

```console
$ nmg-smoke --prefix 'OK: ' Ada
OK: Hello, Ada
```

Use `--no-newline` to omit the trailing newline from successful output:

```console
$ nmg-smoke --no-newline Ada
Hello, Ada
```

The output above is exactly `Hello, Ada` without a trailing newline.

Use `--parentheses` to enclose each fully composed greeting in literal parentheses:

```console
$ nmg-smoke --parentheses --uppercase --prefix 'ok: ' --repeat 2 --no-newline Ada
(ok: HELLO, ADA)
(ok: HELLO, ADA)
```

Uppercase applies before the literal prefix; parentheses wrap the complete message
once before repetition and newline handling. The example has one separating LF
and no final LF. Existing parentheses and internal newlines are preserved without
escaping. Without `--parentheses`, composed and default output remain unchanged.

Use `--braces` to enclose each fully formatted greeting in literal curly braces:

```console
$ nmg-smoke --braces --parentheses --uppercase --prefix 'ok: ' --repeat 2 --no-newline Ada
{(ok: HELLO, ADA)}
{(ok: HELLO, ADA)}
```

Braces wrap the complete message after parentheses and before repetition and
newline handling, so they are always outermost. Without `--braces`, composed
and default output remain byte-identical.

Use `--quotes` to enclose the fully composed greeting in literal double quotes:

```console
$ nmg-smoke --quotes --uppercase --prefix 'ok: ' --parentheses --braces Ada
"{(ok: HELLO, ADA)}"
```

Quotes wrap the complete message after braces and before repetition and newline
handling. Without `--quotes`, output remains byte-identical.

A blank name exits 1 and writes no greeting to stdout.

## Verification

```console
python -m pytest
python -m pytest tests/features
python -m ruff check .
```

Unit tests cover the library and CLI. pytest-bdd scenarios under `tests/features/` cover the approved acceptance criteria. Ruff checks `src/` and `tests/`. GitHub Actions runs the same Python checks on pull requests and pushes to `main`.

## Layout

- `src/nmg_sdlc_smoke/` — import package and console entry point
- `tests/` — pytest unit tests
- `tests/features/` — pytest-bdd features and steps
- `specs/` — current approved issue contracts
- `steering/` — product, technology, and structure guidance
- `VERSION` — 3.x version source synchronized into package metadata

This repository is intentionally minimal. Git history, not the working tree, archives the copied plugin that preceded the Python host.
