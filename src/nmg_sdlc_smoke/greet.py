import base64
import binascii
import codecs
import hashlib
import html
import json
import quopri
import re
import shlex
import string
import unicodedata
import uuid
import zlib
from collections.abc import Iterable
from urllib.parse import quote


def greet(name: str) -> str:
    """Return a greeting for a non-blank name."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name must not be blank")
    return f"Hello, {name}"

def greet_many(names: Iterable[str]) -> list[str]:
    if isinstance(names, str):
        raise TypeError("names must not be a str")
    return [greet(name) for name in names]

def greeting_length(name: str) -> int:
    return len(greet(name))


def greeting_smoke_mxglcl4a(name: str) -> str:
    return f"{greet(name)} [mxglcl4a]"

def greeting_bytes(name: str) -> int:
    return len(greet(name).encode("utf-8"))

def greeting_codepoints(name: str) -> list[int]:
    return [ord(ch) for ch in greet(name)]

def greeting_codepoint_sum(name: str) -> int:
    return sum(ord(ch) for ch in greet(name))

def greeting_sorted_chars(name: str) -> str:
    return "".join(sorted(greet(name)))

def greeting_bigrams(name: str) -> list[str]:
    greeting = greet(name)
    return [greeting[i : i + 2] for i in range(len(greeting) - 1)]

def greeting_trigrams(name: str) -> list[str]:
    greeting = greet(name)
    return [greeting[i : i + 3] for i in range(len(greeting) - 2)]

def greeting_unicode_names(name: str) -> list[str]:
    return [unicodedata.name(ch, f"U+{ord(ch):04X}") for ch in greet(name)]

def greeting_utf16_length(name: str) -> int:
    return len(greet(name).encode("utf-16-le")) // 2

def greeting_utf8_length(name: str) -> int:
    return len(greet(name).encode("utf-8"))

def greeting_utf32_length(name: str) -> int:
    return len(greet(name).encode("utf-32-le")) // 4

def greeting_is_ascii(name: str) -> bool:
    return greet(name).isascii()


def greeting_is_printable(name: str) -> bool:
    return greet(name).isprintable()


def greeting_is_title(name: str) -> bool:
    return greet(name).istitle()


def greeting_starts_with_hello(name: str) -> bool:
    return greet(name).startswith("Hello, ")


def greeting_ends_with_name(name: str) -> bool:
    return greet(name).endswith(name)


def greeting_ends_with_exclamation(name: str) -> str:
    return f"{greet(name)}!"


def greeting_casefold(name: str) -> str:
    return greet(name).casefold()


def greeting_swapcase(name: str) -> str:
    return greet(name).swapcase()


def greeting_alternating_case(name: str) -> str:
    chars = []
    letter_index = 0
    for ch in greet(name):
        if ch.isalpha():
            chars.append(ch.upper() if letter_index % 2 else ch.lower())
            letter_index += 1
        else:
            chars.append(ch)
    return "".join(chars)


def greeting_titlecase(name: str) -> str:
    return greet(name).title()


def greeting_capitalize(name: str) -> str:
    return greet(name).capitalize()


def greeting_uppercase(name: str) -> str:
    return greet(name).upper()


def greeting_lowercase(name: str) -> str:
    return greet(name).lower()


def greeting_nfc(name: str) -> str:
    return unicodedata.normalize("NFC", greet(name))


def greeting_nfd(name: str) -> str:
    return unicodedata.normalize("NFD", greet(name))


def greeting_nfkc(name: str) -> str:
    return unicodedata.normalize("NFKC", greet(name))


def greeting_nfkd(name: str) -> str:
    return unicodedata.normalize("NFKD", greet(name))


def greeting_reversed(name: str) -> str:
    return greet(name)[::-1]


def greeting_reversed_words(name: str) -> str:
    return " ".join(reversed(greet(name).split()))


def greeting_slug(name: str) -> str:
    decomposed = unicodedata.normalize("NFKD", greet(name))
    ascii_base = "".join(
        char for char in decomposed if not unicodedata.combining(char)
    )
    return re.sub(r"[^a-z0-9]+", "-", ascii_base.lower()).strip("-")


def greeting_snake_case(name: str) -> str:
    return greeting_slug(name).replace("-", "_")


def greeting_camel_case(name: str) -> str:
    first, *rest = greeting_snake_case(name).split("_")
    return first + "".join(part[0].upper() + part[1:] for part in rest)


def greeting_pascal_case(name: str) -> str:
    return "".join(
        part[0].upper() + part[1:] for part in greeting_snake_case(name).split("_")
    )


def greeting_constant_case(name: str) -> str:
    return greeting_snake_case(name).upper()


def greeting_train_case(name: str) -> str:
    return "-".join(
        part[0].upper() + part[1:] for part in greeting_snake_case(name).split("_")
    )


def greeting_dot_case(name: str) -> str:
    return greeting_snake_case(name).replace("_", ".")


def greeting_path_case(name: str) -> str:
    return greeting_snake_case(name).replace("_", "/")


def greeting_cobol_case(name: str) -> str:
    return greeting_snake_case(name).upper().replace("_", "-")


def greeting_word_count(name: str) -> int:
    return len(greet(name).split())


def greeting_words(name: str) -> list[str]:
    return greet(name).split()


def greeting_word_lengths(name: str) -> list[int]:
    return [len(word) for word in greeting_words(name)]


def greeting_longest_word(name: str) -> str:
    return max(greeting_words(name), key=len)


def greeting_shortest_word(name: str) -> str:
    return min(greeting_words(name), key=len)


def greeting_average_word_length(name: str) -> float:
    return sum(greeting_word_lengths(name)) / len(greeting_words(name))


def greeting_first_word(name: str) -> str:
    return greeting_words(name)[0]


def greeting_last_word(name: str) -> str:
    return greeting_words(name)[-1]


def greeting_word_frequency(name: str) -> dict[str, int]:
    frequency: dict[str, int] = {}
    for word in greeting_words(name):
        frequency[word] = frequency.get(word, 0) + 1
    return frequency


def greeting_initials(name: str) -> str:
    return "".join(word[0] for word in greeting_words(name))


def greeting_vowel_count(name: str) -> int:
    return sum(character in "aeiouAEIOU" for character in greet(name))


def greeting_without_vowels(name: str) -> str:
    return "".join(character for character in greet(name) if character not in "aeiouAEIOU")


def greeting_consonant_count(name: str) -> int:
    return sum(
        character in "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
        for character in greet(name)
    )


def greeting_uppercase_count(name: str) -> int:
    return sum("A" <= character <= "Z" for character in greet(name))


def greeting_lowercase_count(name: str) -> int:
    return sum("a" <= character <= "z" for character in greet(name))


def greeting_digit_count(name: str) -> int:
    return sum("0" <= character <= "9" for character in greet(name))


def greeting_space_count(name: str) -> int:
    return greet(name).count(" ")


def greeting_punctuation_count(name: str) -> int:
    return sum(character in string.punctuation for character in greet(name))


def greeting_without_punctuation(name: str) -> str:
    return "".join(
        character for character in greet(name) if character not in string.punctuation
    )


def greeting_without_whitespace(name: str) -> str:
    return "".join(
        character for character in greet(name) if not character.isspace()
    )


def greeting_unique_char_count(name: str) -> int:
    return len(set(greet(name)))


def greeting_char_frequency(name: str) -> dict[str, int]:
    frequency: dict[str, int] = {}
    for character in greet(name):
        frequency[character] = frequency.get(character, 0) + 1
    return frequency


def greeting_letter_count(name: str) -> int:
    return sum(character.isalpha() for character in greet(name))


def greeting_alnum_count(name: str) -> int:
    return sum(character.isalnum() for character in greet(name))


def greeting_non_ascii_count(name: str) -> int:
    return sum(ord(character) > 127 for character in greet(name))


def greeting_ascii_count(name: str) -> int:
    return sum(ord(character) <= 127 for character in greet(name))


def greeting_sha256(name: str) -> str:
    return hashlib.sha256(greet(name).encode("utf-8")).hexdigest()


def greeting_md5(name: str) -> str:
    return hashlib.md5(greet(name).encode("utf-8")).hexdigest()


def greeting_sha1(name: str) -> str:
    return hashlib.sha1(greet(name).encode("utf-8")).hexdigest()


def greeting_sha512(name: str) -> str:
    return hashlib.sha512(greet(name).encode("utf-8")).hexdigest()


def greeting_sha384(name: str) -> str:
    return hashlib.sha384(greet(name).encode("utf-8")).hexdigest()


def greeting_sha224(name: str) -> str:
    return hashlib.sha224(greet(name).encode("utf-8")).hexdigest()


def greeting_sha3_224(name: str) -> str:
    return hashlib.sha3_224(greet(name).encode("utf-8")).hexdigest()


def greeting_sha3_256(name: str) -> str:
    return hashlib.sha3_256(greet(name).encode("utf-8")).hexdigest()


def greeting_sha3_384(name: str) -> str:
    return hashlib.sha3_384(greet(name).encode("utf-8")).hexdigest()


def greeting_sha3_512(name: str) -> str:
    return hashlib.sha3_512(greet(name).encode("utf-8")).hexdigest()


def greeting_blake2b(name: str) -> str:
    return hashlib.blake2b(greet(name).encode("utf-8")).hexdigest()


def greeting_blake2s(name: str) -> str:
    return hashlib.blake2s(greet(name).encode("utf-8")).hexdigest()


def greeting_shake_128(name: str) -> str:
    return hashlib.shake_128(greet(name).encode("utf-8")).hexdigest(32)


def greeting_shake_256(name: str) -> str:
    return hashlib.shake_256(greet(name).encode("utf-8")).hexdigest(64)


def greeting_base32(name: str) -> str:
    return base64.b32encode(greet(name).encode("utf-8")).decode("ascii")


def greeting_base64(name: str) -> str:
    return base64.b64encode(greet(name).encode("utf-8")).decode("ascii")


def greeting_base85(name: str) -> str:
    return base64.b85encode(greet(name).encode("utf-8")).decode("ascii")


def greeting_ascii85(name: str) -> str:
    return base64.a85encode(greet(name).encode("utf-8")).decode("ascii")


def greeting_rot13(name: str) -> str:
    return codecs.encode(greet(name), "rot13")


def greeting_rot47(name: str) -> str:
    return "".join(
        chr(33 + (ord(char) - 33 + 47) % 94) if "!" <= char <= "~" else char
        for char in greet(name)
    )


_MORSE_CODES = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
    ".": ".-.-.-", ",": "--..--", "?": "..--..", "'": ".----.", "!": "-.-.--",
    "/": "-..-.", "(": "-.--.", ")": "-.--.-", "&": ".-...", ":": "---...",
    ";": "-.-.-.", "=": "-...-", "+": ".-.-.", "-": "-....-", "_": "..--.-",
    '"': ".-..-.", "$": "...-..-", "@": ".--.-.",
}


def greeting_morse(name: str) -> str:
    greeting = greet(name)
    try:
        return " / ".join(
            " ".join(
                _MORSE_CODES[char.upper() if char.isascii() else char]
                for char in word
            )
            for word in greeting.split()
        )
    except KeyError:
        raise ValueError(
            "greeting contains characters without Morse code"
        ) from None


_NATO_CODE_WORDS = {
    "A": "Alfa", "B": "Bravo", "C": "Charlie", "D": "Delta", "E": "Echo",
    "F": "Foxtrot", "G": "Golf", "H": "Hotel", "I": "India", "J": "Juliett",
    "K": "Kilo", "L": "Lima", "M": "Mike", "N": "November", "O": "Oscar",
    "P": "Papa", "Q": "Quebec", "R": "Romeo", "S": "Sierra", "T": "Tango",
    "U": "Uniform", "V": "Victor", "W": "Whiskey", "X": "X-ray",
    "Y": "Yankee", "Z": "Zulu",
}


def greeting_nato(name: str) -> str:
    words = []
    for char in greet(name):
        if not char.isalpha():
            continue
        if not char.isascii():
            raise ValueError("greeting contains letters without NATO code words")
        words.append(_NATO_CODE_WORDS[char.upper()])
    return " ".join(words)


def greeting_url_encoded(name: str) -> str:
    return quote(greet(name), safe="")


def greeting_html_escaped(name: str) -> str:
    return html.escape(greet(name))


def greeting_json(name: str) -> str:
    return json.dumps(greet(name))


def greeting_shell_quoted(name: str) -> str:
    return shlex.quote(greet(name))


def greeting_punycode(name: str) -> str:
    return greet(name).encode("punycode").decode("ascii")


def greeting_binary(name: str) -> str:
    return " ".join(f"{b:08b}" for b in greet(name).encode("utf-8"))


def greeting_octal(name: str) -> str:
    return " ".join(f"{b:03o}" for b in greet(name).encode("utf-8"))


def greeting_quoted_printable(name: str) -> str:
    return quopri.encodestring(greet(name).encode("utf-8")).decode("ascii")


def greeting_crc32(name: str) -> int:
    return zlib.crc32(greet(name).encode("utf-8"))


def greeting_adler32(name: str) -> int:
    return zlib.adler32(greet(name).encode("utf-8"))


def greeting_crc_hqx(name: str) -> int:
    return binascii.crc_hqx(greet(name).encode("utf-8"), 0)


def greeting_uuid5(name: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_URL, greet(name)))


def greeting_has_semicolon(name: str) -> bool:
    return ";" in greet(name)


def greeting_has_colon(name: str) -> bool:
    return ":" in greet(name)


def greeting_has_at_sign(name: str) -> bool:
    return "@" in greet(name)


def greeting_has_question_mark(name: str) -> bool:
    return "?" in greet(name)


def greeting_has_percent(name: str) -> bool:
    return "%" in greet(name)


def greeting_has_hash(name: str) -> bool:
    return "#" in greet(name)


def greeting_has_plus(name: str) -> bool:
    return "+" in greet(name)


def greeting_has_equal(name: str) -> bool:
    return "=" in greet(name)


def greeting_has_backtick(name: str) -> bool:
    return "\u0060" in greet(name)


def greeting_has_asterisk(name: str) -> bool:
    return "*" in greet(name)


def greeting_has_ascii_asterisk(name: str) -> bool:
    return "*" in greet(name)


def greeting_has_exclamation(name: str) -> bool:
    return "!" in greet(name)


def greeting_has_exclamation_or_question(name: str) -> bool:
    greeting = greet(name)
    return "!" in greeting or "?" in greeting


def greeting_has_dollar(name: str) -> bool:
    return "$" in greet(name)


def greeting_has_double_quote(name: str) -> bool:
    return '"' in greet(name)


def greeting_has_underscore(name: str) -> bool:
    return "_" in greet(name)


def greeting_has_slash(name: str) -> bool:
    return "/" in greet(name)


def greeting_has_backslash(name: str) -> bool:
    return "\\" in greet(name)


def greeting_has_apostrophe(name: str) -> bool:
    return "'" in greet(name)
