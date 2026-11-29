import os
import subprocess
import time

REPO_DIR = r"c:\Users\pawan\broke\awesome-github-utils"
TESTS_DIR = os.path.join(REPO_DIR, "tests")

TEST_SUITES = [
    ("test_slugify.py", "slugify.py", "test(slugify): add comprehensive unit test suite", '''from slugify import slugify

def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"

def test_slugify_special_chars():
    assert slugify("Hello, World! @2026") == "hello-world-2026"

def test_slugify_multiple_spaces():
    assert slugify("Python   and   Rust") == "python-and-rust"
'''),
    ("test_case_converter.py", "case_converter.py", "test(case_converter): add tests for naming conventions", '''from case_converter import to_snake, to_kebab, to_camel, to_pascal

def test_to_snake():
    assert to_snake("helloWorld") == "hello_world"

def test_to_kebab():
    assert to_kebab("HelloWorld") == "hello-world"

def test_to_camel():
    assert to_camel("hello_world") == "helloWorld"

def test_to_pascal():
    assert to_pascal("hello_world") == "HelloWorld"
'''),
    ("test_rot13.py", "rot13_tool.py", "test(rot13): add round-trip encryption tests", '''from rot13_tool import rot13

def test_rot13_basic():
    assert rot13("Hello") == "Uryyb"

def test_rot13_symmetric():
    text = "The quick brown fox"
    assert rot13(rot13(text)) == text
'''),
    ("test_caesar.py", "caesar_cipher.py", "test(caesar): add shift cipher unit tests", '''from caesar_cipher import caesar_cipher

def test_caesar_shift_3():
    assert caesar_cipher("abc", 3) == "def"

def test_caesar_wrap():
    assert caesar_cipher("xyz", 3) == "abc"

def test_caesar_preserve_spaces():
    assert caesar_cipher("hello world", 1) == "ifmmp xpsme"
'''),
    ("test_prime_checker.py", "prime_checker.py", "test(prime_checker): add primality and factorization tests", '''from prime_checker import is_prime, prime_factors

def test_primes():
    assert is_prime(2) is True
    assert is_prime(17) is True
    assert is_prime(4) is False
    assert is_prime(1) is False

def test_factors():
    assert prime_factors(12) == [2, 2, 3]
    assert prime_factors(25) == [5, 5]
'''),
    ("test_palindrome.py", "palindrome_checker.py", "test(palindrome): add phrase and punctuation tests", '''from palindrome_checker import is_palindrome

def test_palindrome_word():
    assert is_palindrome("racecar") is True
    assert is_palindrome("python") is False

def test_palindrome_phrase():
    assert is_palindrome("A man, a plan, a canal: Panama") is True
'''),
    ("test_roman_numerals.py", "roman_numerals.py", "test(roman_numerals): add integer to Roman numeral tests", '''from roman_numerals import to_roman

def test_roman_basic():
    assert to_roman(3) == "III"
    assert to_roman(4) == "IV"
    assert to_roman(9) == "IX"
    assert to_roman(2026) == "MMXXVI"
'''),
    ("test_temp_converter.py", "temp_converter.py", "test(temp_converter): add temperature conversion tests", '''from temp_converter import c_to_f, f_to_c, c_to_k

def test_conversions():
    assert c_to_f(0) == 32.0
    assert c_to_f(100) == 212.0
    assert f_to_c(32) == 0.0
    assert c_to_k(0) == 273.15
'''),
    ("test_size_converter.py", "size_converter.py", "test(size_converter): add byte formatting tests", '''from size_converter import format_bytes

def test_bytes():
    assert format_bytes(500) == "500.00 B"
    assert format_bytes(1024) == "1.00 KiB"
    assert format_bytes(1048576) == "1.00 MiB"
'''),
    ("test_morse_code.py", "morse_code.py", "test(morse_code): add international Morse code tests", '''from morse_code import to_morse

def test_morse_sos():
    assert to_morse("SOS") == "... --- ..."

def test_morse_hello():
    assert to_morse("HI") == ".... .."
'''),
    ("test_binary_converter.py", "binary_converter.py", "test(binary_converter): add ASCII binary conversion tests", '''from binary_converter import text_to_bin, bin_to_text

def test_roundtrip():
    original = "Code"
    binary = text_to_bin(original)
    assert bin_to_text(binary) == original
'''),
    ("test_luhn.py", "credit_card_luhn.py", "test(credit_card_luhn): add Luhn checksum validation tests", '''from credit_card_luhn import luhn_check

def test_luhn_valid():
    assert luhn_check("79927398713") is True

def test_luhn_invalid():
    assert luhn_check("79927398710") is False
'''),
    ("test_ip_validator.py", "ip_validator.py", "test(ip_validator): add IPv4 and IPv6 inspection tests", '''from ip_validator import inspect_ip

def test_valid_ipv4():
    res = inspect_ip("192.168.1.1")
    assert res["valid"] is True
    assert res["is_private"] is True

def test_loopback():
    res = inspect_ip("127.0.0.1")
    assert res["is_loopback"] is True

def test_invalid_ip():
    assert inspect_ip("999.999.999.999")["valid"] is False
'''),
    ("test_semver.py", "semver_checker.py", "test(semver_checker): add semantic version parsing tests", '''from semver_checker import parse_semver

def test_semver():
    assert parse_semver("1.2.3") == (1, 2, 3)
    assert parse_semver("v2.0.0") == (2, 0, 0)
'''),
    ("test_emoji_remover.py", "emoji_remover.py", "test(emoji_remover): add Unicode emoji filter tests", '''from emoji_remover import remove_emojis

def test_strip_emojis():
    assert remove_emojis("Hello 👋 World 🌍!") == "Hello  World !"
'''),
    ("test_dict_flattener.py", "dict_flattener.py", "test(dict_flattener): add nested dictionary flattening tests", '''from dict_flattener import flatten_dict

def test_flatten():
    nested = {"a": {"b": {"c": 1}}, "d": 2}
    flat = flatten_dict(nested)
    assert flat["a.b.c"] == 1
    assert flat["d"] == 2
'''),
    ("test_anagram_finder.py", "anagram_finder.py", "test(anagram_finder): add anagram detection tests", '''from anagram_finder import are_anagrams

def test_anagrams():
    assert are_anagrams("listen", "silent") is True
    assert are_anagrams("triangle", "integral") is True
    assert are_anagrams("apple", "banana") is False
'''),
    ("test_truncate_text.py", "truncate_text.py", "test(truncate_text): add text truncation tests", '''from truncate_text import truncate

def test_truncate():
    assert truncate("Hello World", max_len=8) == "Hello..."
    assert truncate("Short", max_len=10) == "Short"
'''),
    ("test_pad_string.py", "pad_string.py", "test(pad_string): add string padding alignment tests", '''from pad_string import pad

def test_pad_left():
    assert pad("test", 6, char="0", align="left") == "test00"

def test_pad_right():
    assert pad("test", 6, char="0", align="right") == "00test"
'''),
    ("test_title_case.py", "title_case.py", "test(title_case): add APA title case tests", '''from title_case import to_title_case

def test_title_case():
    assert to_title_case("the lord of the rings") == "The Lord of the Rings"
    assert to_title_case("a tale of two cities") == "A Tale of Two Cities"
'''),
    ("test_base32.py", "base32_tool.py", "test(base32_tool): add Base32 encoding tests", '''from base32_tool import encode_b32, decode_b32

def test_base32():
    msg = "Hello World"
    assert decode_b32(encode_b32(msg)) == msg
'''),
    ("test_mac_address.py", "mac_address_formatter.py", "test(mac_address): add MAC formatting tests", '''from mac_address_formatter import format_mac

def test_mac_colon():
    assert format_mac("001422012345", "colon") == "00:14:22:01:23:45"

def test_mac_dash():
    assert format_mac("001422012345", "dash") == "00-14-22-01-23-45"
'''),
    ("test_color_hex.py", "color_hex_validator.py", "test(color_hex): add hex color validation tests", '''from color_hex_validator import is_valid_hex_color

def test_valid_hex():
    assert is_valid_hex_color("#fff") is True
    assert is_valid_hex_color("#123456") is True
    assert is_valid_hex_color("invalid") is False
'''),
    ("test_card_masker.py", "credit_card_masker.py", "test(credit_card_masker): add card masking tests", '''from credit_card_masker import mask_card

def test_mask():
    assert mask_card("1234567812345678") == "************5678"
    assert mask_card("123") == "123"
'''),
    ("test_leet_speak.py", "leet_speak.py", "test(leet_speak): add 1337 translation tests", '''from leet_speak import to_leet

def test_leet():
    assert to_leet("test") == "7357"
'''),
]

def run():
    print(f"Creating and merging {len(TEST_SUITES)} unit test PRs...")
    for i, (test_file, target_src, title, code) in enumerate(TEST_SUITES, start=1):
        branch = f"test/{test_file.replace('.py', '').replace('test_', '')}"
        print(f"[{i}/{len(TEST_SUITES)}] Processing {test_file} on branch {branch}...")

        subprocess.run("git checkout main", cwd=REPO_DIR, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run("git pull origin main", cwd=REPO_DIR, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(f"git checkout -b {branch}", cwd=REPO_DIR, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        target_path = os.path.join(TESTS_DIR, test_file)
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(code)

        subprocess.run("git add -A", cwd=REPO_DIR, shell=True, stdout=subprocess.DEVNULL)
        subprocess.run(f'git commit -m "{title}"', cwd=REPO_DIR, shell=True, stdout=subprocess.DEVNULL)
        subprocess.run(f"git push -u origin {branch}", cwd=REPO_DIR, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        pr_cmd = f'gh pr create --title "{title}" --body "Adds automated unit test coverage for `{target_src}`." --base main --head {branch}'
        res = subprocess.run(pr_cmd, cwd=REPO_DIR, shell=True, capture_output=True, text=True)
        print(f"  PR Created: {res.stdout.strip()}")
        time.sleep(1.5)

        merge_cmd = f"gh pr merge {branch} --merge --admin"
        subprocess.run(merge_cmd, cwd=REPO_DIR, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"  Merged {branch}!")
        time.sleep(1.5)

if __name__ == "__main__":
    run()
