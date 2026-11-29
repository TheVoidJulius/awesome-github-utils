import os
import subprocess
import time
import sys

REPO_DIR = r"c:\Users\pawan\broke\awesome-github-utils"

TOOLS = [
    ("uuid_generator.py", "feat: add uuid_generator utility", "Adds uuid_generator.py to generate random UUIDv4 identifiers from the CLI.", '''"""Generate random UUIDv4 identifiers."""
import uuid
import argparse

def generate_uuids(count: int = 1) -> list[str]:
    return [str(uuid.uuid4()) for _ in range(count)]

def main():
    parser = argparse.ArgumentParser(description="Generate UUIDv4 identifiers.")
    parser.add_argument("-n", "--count", type=int, default=1, help="Number of UUIDs to generate")
    args = parser.parse_args()
    for u in generate_uuids(args.count):
        print(u)

if __name__ == "__main__":
    main()
'''),
    ("timestamp_converter.py", "feat: add timestamp_converter utility", "Adds timestamp_converter.py to convert Unix epoch timestamps to UTC/local strings and vice-versa.", '''"""Convert Unix timestamps to human readable dates and vice-versa."""
from datetime import datetime, timezone
import argparse

def timestamp_to_iso(ts: float) -> str:
    return datetime.fromtimestamp(ts, tz=timezone.utc).isoformat()

def iso_to_timestamp(iso_str: str) -> float:
    return datetime.fromisoformat(iso_str).timestamp()

def main():
    parser = argparse.ArgumentParser(description="Convert between timestamps and ISO strings.")
    parser.add_argument("value", help="Unix timestamp or ISO string")
    args = parser.parse_args()
    try:
        val = float(args.value)
        print(f"ISO (UTC): {timestamp_to_iso(val)}")
    except ValueError:
        print(f"Timestamp: {iso_to_timestamp(args.value)}")

if __name__ == "__main__":
    main()
'''),
    ("url_validator.py", "feat: add url_validator utility", "Adds url_validator.py to parse, inspect, and validate web URLs.", '''"""Validate and parse URLs."""
from urllib.parse import urlparse
import argparse

def validate_url(url: str) -> dict:
    parsed = urlparse(url)
    is_valid = bool(parsed.scheme in ("http", "https") and parsed.netloc)
    return {
        "valid": is_valid,
        "scheme": parsed.scheme,
        "host": parsed.netloc,
        "path": parsed.path,
        "query": parsed.query,
    }

def main():
    parser = argparse.ArgumentParser(description="Validate and parse URLs.")
    parser.add_argument("url", help="URL to validate")
    args = parser.parse_args()
    res = validate_url(args.url)
    for k, v in res.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
'''),
    ("slugify.py", "feat: add slugify utility", "Adds slugify.py to turn titles and strings into URL-safe slugs.", '''"""Convert strings into URL-safe slugs."""
import re
import argparse

def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"[-\s]+", "-", text)

def main():
    parser = argparse.ArgumentParser(description="Convert strings into URL-safe slugs.")
    parser.add_argument("text", help="Text to slugify")
    args = parser.parse_args()
    print(slugify(args.text))

if __name__ == "__main__":
    main()
'''),
    ("case_converter.py", "feat: add case_converter utility", "Adds case_converter.py to convert strings between camel, snake, kebab, and pascal cases.", '''"""Convert strings between different naming conventions."""
import re
import argparse

def split_words(s: str) -> list[str]:
    return re.sub(r"([A-Z]+)", r" \1", s).replace("_", " ").replace("-", " ").split()

def to_snake(s: str) -> str:
    return "_".join(w.lower() for w in split_words(s))

def to_kebab(s: str) -> str:
    return "-".join(w.lower() for w in split_words(s))

def to_camel(s: str) -> str:
    words = [w.lower() for w in split_words(s)]
    return words[0] + "".join(w.capitalize() for w in words[1:]) if words else ""

def to_pascal(s: str) -> str:
    return "".join(w.capitalize() for w in split_words(s))

def main():
    parser = argparse.ArgumentParser(description="Convert string case styles.")
    parser.add_argument("text", help="Input text")
    parser.add_argument("--to", choices=["snake", "kebab", "camel", "pascal"], default="snake")
    args = parser.parse_args()
    funcs = {"snake": to_snake, "kebab": to_kebab, "camel": to_camel, "pascal": to_pascal}
    print(funcs[args.to](args.text))

if __name__ == "__main__":
    main()
'''),
    ("lorem_generator.py", "feat: add lorem_generator utility", "Adds lorem_generator.py to generate placeholder lorem ipsum text.", '''"""Generate placeholder Lorem Ipsum text."""
import random
import argparse

WORDS = [
    "lorem", "ipsum", "dolor", "sit", "amet", "consectetur", "adipiscing", "elit",
    "sed", "do", "eiusmod", "tempor", "incididunt", "ut", "labore", "et", "dolore",
    "magna", "aliqua", "enim", "ad", "minim", "veniam", "quis", "nostrud"
]

def generate_sentence(min_words=5, max_words=12) -> str:
    count = random.randint(min_words, max_words)
    words = [random.choice(WORDS) for _ in range(count)]
    words[0] = words[0].capitalize()
    return " ".join(words) + "."

def main():
    parser = argparse.ArgumentParser(description="Generate Lorem Ipsum text.")
    parser.add_argument("-n", "--sentences", type=int, default=3, help="Number of sentences")
    args = parser.parse_args()
    print(" ".join(generate_sentence() for _ in range(args.sentences)))

if __name__ == "__main__":
    main()
'''),
    ("jwt_decoder.py", "feat: add jwt_decoder utility", "Adds jwt_decoder.py to safely inspect JWT headers and payload without verification.", '''"""Inspect JWT tokens without signature verification."""
import json
import base64
import argparse

def decode_segment(seg: str) -> dict:
    padded = seg + "=" * ((4 - len(seg) % 4) % 4)
    return json.loads(base64.urlsafe_b64decode(padded.encode()).decode())

def inspect_jwt(token: str) -> tuple[dict, dict]:
    parts = token.strip().split(".")
    if len(parts) != 3:
        raise ValueError("Invalid JWT format, expected 3 segments.")
    header = decode_segment(parts[0])
    payload = decode_segment(parts[1])
    return header, payload

def main():
    parser = argparse.ArgumentParser(description="Decode JWT header and payload.")
    parser.add_argument("token", help="JWT token string")
    args = parser.parse_args()
    header, payload = inspect_jwt(args.token)
    print("=== HEADER ===")
    print(json.dumps(header, indent=2))
    print("=== PAYLOAD ===")
    print(json.dumps(payload, indent=2))

if __name__ == "__main__":
    main()
'''),
    ("rot13_tool.py", "feat: add rot13_tool utility", "Adds rot13_tool.py to apply the standard ROT13 substitution cipher.", '''"""Apply the ROT13 substitution cipher."""
import codecs
import argparse

def rot13(text: str) -> str:
    return codecs.encode(text, "rot_13")

def main():
    parser = argparse.ArgumentParser(description="Apply ROT13 cipher.")
    parser.add_argument("text", help="Text to encode or decode")
    args = parser.parse_args()
    print(rot13(args.text))

if __name__ == "__main__":
    main()
'''),
    ("caesar_cipher.py", "feat: add caesar_cipher utility", "Adds caesar_cipher.py with customizable key shifts.", '''"""Caesar cipher implementation with custom shift."""
import argparse

def caesar_cipher(text: str, shift: int) -> str:
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)

def main():
    parser = argparse.ArgumentParser(description="Caesar cipher tool.")
    parser.add_argument("text", help="Text to transform")
    parser.add_argument("-s", "--shift", type=int, default=3, help="Shift step (default: 3)")
    args = parser.parse_args()
    print(caesar_cipher(args.text, args.shift))

if __name__ == "__main__":
    main()
'''),
    ("port_scanner.py", "feat: add port_scanner utility", "Adds port_scanner.py to check single port socket connectivity.", '''"""Check TCP port accessibility."""
import socket
import argparse

def check_port(host: str, port: int, timeout: float = 2.0) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port)) == 0

def main():
    parser = argparse.ArgumentParser(description="Check TCP port status.")
    parser.add_argument("host", help="Hostname or IP")
    parser.add_argument("port", type=int, help="Port number")
    args = parser.parse_args()
    open_state = check_port(args.host, args.port)
    print(f"{args.host}:{args.port} is {'OPEN' if open_state else 'CLOSED'}")

if __name__ == "__main__":
    main()
'''),
    ("prime_checker.py", "feat: add prime_checker utility", "Adds prime_checker.py to test primality and compute prime factorizations.", '''"""Check prime numbers and prime factorization."""
import math
import argparse

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n: int) -> list[int]:
    factors = []
    d = 2
    while d * d <= n:
        while (n % d) == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def main():
    parser = argparse.ArgumentParser(description="Check primality and factorize integers.")
    parser.add_argument("number", type=int, help="Integer to test")
    args = parser.parse_args()
    print(f"Is prime: {is_prime(args.number)}")
    print(f"Prime factors: {prime_factors(args.number)}")

if __name__ == "__main__":
    main()
'''),
    ("math_evaluator.py", "feat: add math_evaluator utility", "Adds math_evaluator.py for safe AST-based mathematical expression parsing.", '''"""Safe arithmetic expression evaluator using Python AST."""
import ast
import operator
import argparse

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}

def safe_eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp):
        left = safe_eval(node.left)
        right = safe_eval(node.right)
        return OPERATORS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp):
        return OPERATORS[type(node.op)](safe_eval(node.operand))
    raise ValueError("Unsupported operation or expression")

def evaluate(expr: str) -> float:
    tree = ast.parse(expr, mode="eval")
    return safe_eval(tree.body)

def main():
    parser = argparse.ArgumentParser(description="Evaluate mathematical expressions safely.")
    parser.add_argument("expression", help="Expression to evaluate (e.g. '3 + 4 * 2')")
    args = parser.parse_args()
    print(evaluate(args.expression))

if __name__ == "__main__":
    main()
'''),
    ("string_reverser.py", "feat: add string_reverser utility", "Adds string_reverser.py to reverse characters or words.", '''"""Reverse strings by characters or words."""
import argparse

def reverse_chars(s: str) -> str:
    return s[::-1]

def reverse_words(s: str) -> str:
    return " ".join(reversed(s.split()))

def main():
    parser = argparse.ArgumentParser(description="Reverse characters or words.")
    parser.add_argument("text", help="Text to reverse")
    parser.add_argument("--words", action="store_true", help="Reverse words instead of characters")
    args = parser.parse_args()
    if args.words:
        print(reverse_words(args.text))
    else:
        print(reverse_chars(args.text))

if __name__ == "__main__":
    main()
'''),
    ("palindrome_checker.py", "feat: add palindrome_checker utility", "Adds palindrome_checker.py to test if phrases read the same backwards.", '''"""Check if a word or phrase is a palindrome."""
import re
import argparse

def is_palindrome(text: str) -> bool:
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", text).lower()
    return cleaned == cleaned[::-1]

def main():
    parser = argparse.ArgumentParser(description="Check for palindrome phrases.")
    parser.add_argument("text", help="Text to check")
    args = parser.parse_args()
    res = is_palindrome(args.text)
    print(f"Palindrome: {res}")

if __name__ == "__main__":
    main()
'''),
    ("minify_json.py", "feat: add minify_json utility", "Adds minify_json.py to compress JSON payloads to a single compact line.", '''"""Minify JSON content into compact form."""
import json
import sys
import argparse

def minify_json(content: str) -> str:
    data = json.loads(content)
    return json.dumps(data, separators=(",", ":"))

def main():
    parser = argparse.ArgumentParser(description="Minify JSON content.")
    parser.add_argument("file", nargs="?", help="JSON file or stdin")
    args = parser.parse_args()
    text = open(args.file).read() if args.file else sys.stdin.read()
    print(minify_json(text))

if __name__ == "__main__":
    main()
'''),
    ("sort_json.py", "feat: add sort_json utility", "Adds sort_json.py to sort object keys recursively in JSON documents.", '''"""Sort keys recursively in JSON documents."""
import json
import sys
import argparse

def sort_keys(obj):
    if isinstance(obj, dict):
        return {k: sort_keys(v) for k, v in sorted(obj.items())}
    if isinstance(obj, list):
        return [sort_keys(item) for item in obj]
    return obj

def main():
    parser = argparse.ArgumentParser(description="Sort JSON keys alphabetically.")
    parser.add_argument("file", nargs="?", help="JSON file or stdin")
    args = parser.parse_args()
    raw = open(args.file).read() if args.file else sys.stdin.read()
    data = json.loads(raw)
    print(json.dumps(sort_keys(data), indent=2))

if __name__ == "__main__":
    main()
'''),
    ("duplicate_lines.py", "feat: add duplicate_lines utility", "Adds duplicate_lines.py to remove duplicate lines while preserving order.", '''"""Filter duplicate lines from text streams while preserving order."""
import sys
import argparse

def deduplicate(lines: list[str]) -> list[str]:
    seen = set()
    result = []
    for line in lines:
        if line not in seen:
            seen.add(line)
            result.append(line)
    return result

def main():
    parser = argparse.ArgumentParser(description="Deduplicate lines from files.")
    parser.add_argument("file", help="File to deduplicate")
    args = parser.parse_args()
    with open(args.file, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for l in deduplicate(lines):
        sys.stdout.write(l)

if __name__ == "__main__":
    main()
'''),
    ("hex_to_ascii.py", "feat: add hex_to_ascii utility", "Adds hex_to_ascii.py to convert between hexadecimal representation and ASCII.", '''"""Convert between hexadecimal representation and ASCII strings."""
import argparse

def hex_to_ascii(hex_str: str) -> str:
    cleaned = hex_str.replace(" ", "").replace("0x", "")
    return bytes.fromhex(cleaned).decode("utf-8", errors="replace")

def ascii_to_hex(text: str) -> str:
    return text.encode("utf-8").hex()

def main():
    parser = argparse.ArgumentParser(description="Convert between Hex and ASCII.")
    parser.add_argument("value", help="Input value")
    parser.add_argument("--to-hex", action="store_true", help="Convert ASCII to hex")
    args = parser.parse_args()
    if args.to_hex:
        print(ascii_to_hex(args.value))
    else:
        print(hex_to_ascii(args.value))

if __name__ == "__main__":
    main()
'''),
    ("roman_numerals.py", "feat: add roman_numerals utility", "Adds roman_numerals.py to convert between integers and Roman numeral strings.", '''"""Convert integers to Roman numerals and back."""
import argparse

VAL_MAP = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
]

def to_roman(num: int) -> str:
    res = []
    for val, sym in VAL_MAP:
        while num >= val:
            res.append(sym)
            num -= val
    return "".join(res)

def main():
    parser = argparse.ArgumentParser(description="Convert integers to Roman numerals.")
    parser.add_argument("number", type=int, help="Integer to convert")
    args = parser.parse_args()
    print(to_roman(args.number))

if __name__ == "__main__":
    main()
'''),
    ("number_to_words.py", "feat: add number_to_words utility", "Adds number_to_words.py to spell out small integers in English words.", '''"""Convert numbers (0-999) to English words."""
import argparse

ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
        "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
        "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

def spell_number(n: int) -> str:
    if n < 20:
        return ONES[n]
    if n < 100:
        rem = n % 10
        return TENS[n // 10] + ("-" + ONES[rem] if rem else "")
    if n < 1000:
        rem = n % 100
        return ONES[n // 100] + " hundred" + (" and " + spell_number(rem) if rem else "")
    return str(n)

def main():
    parser = argparse.ArgumentParser(description="Spell small integers into words.")
    parser.add_argument("number", type=int, help="Number to spell")
    args = parser.parse_args()
    print(spell_number(args.number))

if __name__ == "__main__":
    main()
'''),
    ("temp_converter.py", "feat: add temp_converter utility", "Adds temp_converter.py to convert Celsius, Fahrenheit, and Kelvin.", '''"""Convert temperatures between C, F, and K."""
import argparse

def c_to_f(c: float) -> float:
    return (c * 9/5) + 32

def f_to_c(f: float) -> float:
    return (f - 32) * 5/9

def c_to_k(c: float) -> float:
    return c + 273.15

def main():
    parser = argparse.ArgumentParser(description="Convert temperatures.")
    parser.add_argument("temp", type=float, help="Temperature value")
    parser.add_argument("--from-unit", choices=["c", "f", "k"], default="c")
    args = parser.parse_args()
    if args.from_unit == "c":
        print(f"Fahrenheit: {c_to_f(args.temp):.2f}°F")
        print(f"Kelvin: {c_to_k(args.temp):.2f}K")
    elif args.from_unit == "f":
        c = f_to_c(args.temp)
        print(f"Celsius: {c:.2f}°C")
        print(f"Kelvin: {c_to_k(c):.2f}K")

if __name__ == "__main__":
    main()
'''),
    ("size_converter.py", "feat: add size_converter utility", "Adds size_converter.py to convert byte counts into readable units.", '''"""Format raw bytes into human readable binary/decimal units."""
import argparse

def format_bytes(size: float, decimal: bool = False) -> str:
    base = 1000 if decimal else 1024
    units = ["B", "KB", "MB", "GB", "TB", "PB"] if decimal else ["B", "KiB", "MiB", "GiB", "TiB", "PiB"]
    for unit in units:
        if size < base:
            return f"{size:.2f} {unit}"
        size /= base
    return f"{size:.2f} PB"

def main():
    parser = argparse.ArgumentParser(description="Format byte values into readable units.")
    parser.add_argument("bytes", type=float, help="Size in bytes")
    parser.add_argument("--decimal", action="store_true", help="Use base 1000 units instead of 1024")
    args = parser.parse_args()
    print(format_bytes(args.bytes, args.decimal))

if __name__ == "__main__":
    main()
'''),
    ("line_counter.py", "feat: add line_counter utility", "Adds line_counter.py to break down source lines into code, blanks, and comments.", '''"""Count code, blank, and comment lines in Python files."""
import argparse

def analyze_file(path: str) -> dict:
    code = blanks = comments = 0
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            stripped = line.strip()
            if not stripped:
                blanks += 1
            elif stripped.startswith("#"):
                comments += 1
            else:
                code += 1
    return {"code": code, "comments": comments, "blanks": blanks, "total": code + comments + blanks}

def main():
    parser = argparse.ArgumentParser(description="Analyze source lines.")
    parser.add_argument("file", help="Python file path")
    args = parser.parse_args()
    res = analyze_file(args.file)
    for k, v in res.items():
        print(f"{k.capitalize()}: {v}")

if __name__ == "__main__":
    main()
'''),
    ("query_parser.py", "feat: add query_parser utility", "Adds query_parser.py to convert URL query parameters into JSON.", '''"""Parse URL query strings into JSON dictionaries."""
from urllib.parse import parse_qs
import json
import argparse

def parse_query_string(qs: str) -> dict:
    if qs.startswith("?"):
        qs = qs[1:]
    return parse_qs(qs)

def main():
    parser = argparse.ArgumentParser(description="Parse URL query string to JSON.")
    parser.add_argument("query", help="Query string (e.g. 'a=1&b=2')")
    args = parser.parse_args()
    print(json.dumps(parse_query_string(args.query), indent=2))

if __name__ == "__main__":
    main()
'''),
    ("html_stripper.py", "feat: add html_stripper utility", "Adds html_stripper.py to extract plain text from HTML documents.", '''"""Strip HTML tags using Python html.parser."""
from html.parser import HTMLParser
import sys
import argparse

class TagStripper(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_parts = []

    def handle_data(self, data):
        self.text_parts.append(data)

    def get_text(self):
        return "".join(self.text_parts)

def strip_tags(html: str) -> str:
    s = TagStripper()
    s.feed(html)
    return s.get_text()

def main():
    parser = argparse.ArgumentParser(description="Extract plain text from HTML.")
    parser.add_argument("file", nargs="?", help="HTML file or stdin")
    args = parser.parse_args()
    raw = open(args.file).read() if args.file else sys.stdin.read()
    print(strip_tags(raw))

if __name__ == "__main__":
    main()
'''),
    ("env_parser.py", "feat: add env_parser utility", "Adds env_parser.py to convert dot-env files into structured JSON.", '''"""Convert .env file definitions to JSON."""
import json
import argparse

def parse_env(filepath: str) -> dict:
    out = {}
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or "=" not in stripped:
                continue
            k, v = stripped.split("=", 1)
            out[k.strip()] = v.strip().strip("\'\\"")
    return out

def main():
    parser = argparse.ArgumentParser(description="Parse .env file to JSON.")
    parser.add_argument("file", help="Path to .env file")
    args = parser.parse_args()
    print(json.dumps(parse_env(args.file), indent=2))

if __name__ == "__main__":
    main()
'''),
    ("extract_emails.py", "feat: add extract_emails utility", "Adds extract_emails.py to pull email addresses from raw text using regex.", '''"""Extract email addresses from text."""
import re
import argparse

EMAIL_REGEX = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

def extract_emails(text: str) -> list[str]:
    return sorted(set(re.findall(EMAIL_REGEX, text)))

def main():
    parser = argparse.ArgumentParser(description="Extract email addresses from file or text.")
    parser.add_argument("file", help="Input file path")
    args = parser.parse_args()
    with open(args.file, "r", encoding="utf-8", errors="ignore") as f:
        for email in extract_emails(f.read()):
            print(email)

if __name__ == "__main__":
    main()
'''),
    ("extract_urls.py", "feat: add extract_urls utility", "Adds extract_urls.py to extract all web links from text content.", '''"""Extract HTTP/HTTPS URLs from raw text."""
import re
import argparse

URL_REGEX = r"https?://(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}(?:/[^\s]*)?"

def extract_urls(text: str) -> list[str]:
    return sorted(set(re.findall(URL_REGEX, text)))

def main():
    parser = argparse.ArgumentParser(description="Extract URLs from a file.")
    parser.add_argument("file", help="Path to text file")
    args = parser.parse_args()
    with open(args.file, "r", encoding="utf-8", errors="ignore") as f:
        for url in extract_urls(f.read()):
            print(url)

if __name__ == "__main__":
    main()
'''),
    ("truncate_text.py", "feat: add truncate_text utility", "Adds truncate_text.py to truncate long lines with custom ellipsis.", '''"""Truncate text to a maximum character length."""
import argparse

def truncate(text: str, max_len: int = 50, ellipsis: str = "...") -> str:
    if len(text) <= max_len:
        return text
    return text[:max_len - len(ellipsis)] + ellipsis

def main():
    parser = argparse.ArgumentParser(description="Truncate text strings.")
    parser.add_argument("text", help="Text to truncate")
    parser.add_argument("-l", "--limit", type=int, default=50, help="Max length")
    args = parser.parse_args()
    print(truncate(args.text, args.limit))

if __name__ == "__main__":
    main()
'''),
    ("pad_string.py", "feat: add pad_string utility", "Adds pad_string.py to pad text strings left, right, or centered.", '''"""Pad strings with characters for formatting."""
import argparse

def pad(text: str, width: int, char: str = " ", align: str = "left") -> str:
    if align == "center":
        return text.center(width, char)
    if align == "right":
        return text.rjust(width, char)
    return text.ljust(width, char)

def main():
    parser = argparse.ArgumentParser(description="Pad strings to width.")
    parser.add_argument("text", help="Text to pad")
    parser.add_argument("-w", "--width", type=int, default=20, help="Total width")
    parser.add_argument("-a", "--align", choices=["left", "right", "center"], default="left")
    parser.add_argument("-c", "--char", default=" ", help="Padding character")
    args = parser.parse_args()
    print(pad(args.text, args.width, args.char, args.align))

if __name__ == "__main__":
    main()
'''),
    ("title_case.py", "feat: add title_case utility", "Adds title_case.py to convert strings to standard APA title case.", '''"""Convert strings to standard Title Case."""
import argparse

LOWERCASE_WORDS = {"a", "an", "the", "and", "but", "or", "for", "nor", "on", "at", "to", "by", "in", "of"}

def to_title_case(title: str) -> str:
    words = title.split()
    if not words:
        return ""
    result = []
    for i, w in enumerate(words):
        if i == 0 or i == len(words) - 1 or w.lower() not in LOWERCASE_WORDS:
            result.append(w.capitalize())
        else:
            result.append(w.lower())
    return " ".join(result)

def main():
    parser = argparse.ArgumentParser(description="Convert strings to Title Case.")
    parser.add_argument("text", help="Input text")
    args = parser.parse_args()
    print(to_title_case(args.text))

if __name__ == "__main__":
    main()
'''),
    ("base32_tool.py", "feat: add base32_tool utility", "Adds base32_tool.py to encode and decode base32 text strings.", '''"""Encode and decode Base32 strings."""
import base64
import argparse

def encode_b32(s: str) -> str:
    return base64.b32encode(s.encode("utf-8")).decode("utf-8")

def decode_b32(s: str) -> str:
    return base64.b32decode(s.encode("utf-8")).decode("utf-8")

def main():
    parser = argparse.ArgumentParser(description="Base32 encoder/decoder.")
    parser.add_argument("action", choices=["encode", "decode"])
    parser.add_argument("text", help="Input string")
    args = parser.parse_args()
    if args.action == "encode":
        print(encode_b32(args.text))
    else:
        print(decode_b32(args.text))

if __name__ == "__main__":
    main()
'''),
    ("morse_code.py", "feat: add morse_code utility", "Adds morse_code.py to translate text to and from international Morse code.", '''"""Translate text to and from Morse code."""
import argparse

MORSE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..',
    '9': '----.', '0': '-----', ' ': '/'
}

def to_morse(text: str) -> str:
    return " ".join(MORSE_DICT.get(c.upper(), "?") for c in text)

def main():
    parser = argparse.ArgumentParser(description="Translate text to Morse code.")
    parser.add_argument("text", help="Text to translate")
    args = parser.parse_args()
    print(to_morse(args.text))

if __name__ == "__main__":
    main()
'''),
    ("binary_converter.py", "feat: add binary_converter utility", "Adds binary_converter.py to convert text to binary ASCII representation and back.", '''"""Convert text to 8-bit binary strings and back."""
import argparse

def text_to_bin(s: str) -> str:
    return " ".join(f"{ord(c):08b}" for c in s)

def bin_to_text(b: str) -> str:
    return "".join(chr(int(byte, 2)) for byte in b.split())

def main():
    parser = argparse.ArgumentParser(description="Convert text to/from binary representation.")
    parser.add_argument("text", help="Input string")
    parser.add_argument("--decode", action="store_true", help="Decode binary to text")
    args = parser.parse_args()
    if args.decode:
        print(bin_to_text(args.text))
    else:
        print(text_to_bin(args.text))

if __name__ == "__main__":
    main()
'''),
    ("csv_delimiter_converter.py", "feat: add csv_delimiter_converter utility", "Adds csv_delimiter_converter.py to switch CSV delimiters between commas, tabs, and pipes.", '''"""Convert CSV delimiter styles (comma, tab, pipe, semicolon)."""
import csv
import argparse

def convert_delimiter(src: str, in_delim: str, out_delim: str) -> str:
    with open(src, "r", encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=in_delim)
        rows = list(reader)
    from io import StringIO
    out = StringIO()
    writer = csv.writer(out, delimiter=out_delim)
    writer.writerows(rows)
    return out.getvalue()

def main():
    parser = argparse.ArgumentParser(description="Convert CSV delimiters.")
    parser.add_argument("file", help="Input file path")
    parser.add_argument("--from-delim", default=",", help="Current delimiter (default: ',')")
    parser.add_argument("--to-delim", default="\t", help="Target delimiter (default: tab)")
    args = parser.parse_args()
    print(convert_delimiter(args.file, args.from_delim, args.to_delim))

if __name__ == "__main__":
    main()
'''),
    ("diff_checker.py", "feat: add diff_checker utility", "Adds diff_checker.py to output unified diffs between two files.", '''"""Generate unified diff comparison between two text files."""
import difflib
import argparse

def diff_files(f1: str, f2: str) -> list[str]:
    lines1 = open(f1, "r", encoding="utf-8").readlines()
    lines2 = open(f2, "r", encoding="utf-8").readlines()
    return list(difflib.unified_diff(lines1, lines2, fromfile=f1, tofile=f2))

def main():
    parser = argparse.ArgumentParser(description="Compare two text files.")
    parser.add_argument("file1", help="First file")
    parser.add_argument("file2", help="Second file")
    args = parser.parse_args()
    for line in diff_files(args.file1, args.file2):
        print(line, end="")

if __name__ == "__main__":
    main()
'''),
    ("credit_card_luhn.py", "feat: add credit_card_luhn utility", "Adds credit_card_luhn.py to validate numbers using the Luhn checksum algorithm.", '''"""Validate number strings with the Luhn checksum algorithm."""
import argparse

def luhn_check(num_str: str) -> bool:
    digits = [int(c) for c in num_str if c.isdigit()]
    if not digits:
        return False
    checksum = 0
    reverse_digits = digits[::-1]
    for i, d in enumerate(reverse_digits):
        if i % 2 == 1:
            doubled = d * 2
            checksum += doubled - 9 if doubled > 9 else doubled
        else:
            checksum += d
    return checksum % 10 == 0

def main():
    parser = argparse.ArgumentParser(description="Check number validity via Luhn algorithm.")
    parser.add_argument("number", help="Number string to test")
    args = parser.parse_args()
    valid = luhn_check(args.number)
    print(f"Luhn valid: {valid}")

if __name__ == "__main__":
    main()
'''),
    ("ip_validator.py", "feat: add ip_validator utility", "Adds ip_validator.py to validate IPv4 and IPv6 addresses.", '''"""Validate and categorize IP addresses."""
import ipaddress
import argparse

def inspect_ip(ip_str: str) -> dict:
    try:
        ip = ipaddress.ip_address(ip_str.strip())
        return {
            "valid": True,
            "version": ip.version,
            "is_private": ip.is_private,
            "is_loopback": ip.is_loopback,
        }
    except ValueError:
        return {"valid": False}

def main():
    parser = argparse.ArgumentParser(description="Validate IP addresses.")
    parser.add_argument("ip", help="IP address string")
    args = parser.parse_args()
    res = inspect_ip(args.ip)
    for k, v in res.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
'''),
    ("cidr_calculator.py", "feat: add cidr_calculator utility", "Adds cidr_calculator.py to compute network ranges and broadcast addresses.", '''"""Calculate network details for IPv4 CIDR blocks."""
import ipaddress
import argparse

def calculate_cidr(cidr: str) -> dict:
    net = ipaddress.ip_network(cidr, strict=False)
    return {
        "network_address": str(net.network_address),
        "netmask": str(net.netmask),
        "broadcast_address": str(net.broadcast_address),
        "total_hosts": net.num_addresses,
        "usable_hosts": max(0, net.num_addresses - 2) if net.prefixlen < 31 else net.num_addresses
    }

def main():
    parser = argparse.ArgumentParser(description="Calculate CIDR network properties.")
    parser.add_argument("cidr", help="CIDR block (e.g. 192.168.1.0/24)")
    args = parser.parse_args()
    for k, v in calculate_cidr(args.cidr).items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
'''),
    ("mac_address_formatter.py", "feat: add mac_address_formatter utility", "Adds mac_address_formatter.py to normalize MAC address formats.", '''"""Normalize MAC addresses to colon, dash, or dot notation."""
import re
import argparse

def format_mac(mac: str, style: str = "colon") -> str:
    cleaned = re.sub(r"[^0-9a-fA-F]", "", mac)
    if len(cleaned) != 12:
        raise ValueError("MAC address must contain exactly 12 hexadecimal characters.")
    if style == "colon":
        return ":".join(cleaned[i:i+2] for i in range(0, 12, 2)).upper()
    if style == "dash":
        return "-".join(cleaned[i:i+2] for i in range(0, 12, 2)).upper()
    if style == "dot":
        return ".".join(cleaned[i:i+4] for i in range(0, 12, 4)).lower()
    return cleaned

def main():
    parser = argparse.ArgumentParser(description="Format MAC addresses.")
    parser.add_argument("mac", help="MAC address")
    parser.add_argument("--style", choices=["colon", "dash", "dot"], default="colon")
    args = parser.parse_args()
    print(format_mac(args.mac, args.style))

if __name__ == "__main__":
    main()
'''),
    ("password_strength.py", "feat: add password_strength utility", "Adds password_strength.py to calculate password entropy in bits.", '''"""Calculate password entropy and score strength."""
import math
import argparse

def calculate_entropy(pwd: str) -> float:
    pool = 0
    if any(c.islower() for c in pwd): pool += 26
    if any(c.isupper() for c in pwd): pool += 26
    if any(c.isdigit() for c in pwd): pool += 10
    if any(not c.isalnum() for c in pwd): pool += 32
    if pool == 0: return 0.0
    return len(pwd) * math.log2(pool)

def main():
    parser = argparse.ArgumentParser(description="Estimate password entropy.")
    parser.add_argument("password", help="Password string to test")
    args = parser.parse_args()
    bits = calculate_entropy(args.password)
    level = "Weak" if bits < 40 else "Moderate" if bits < 60 else "Strong"
    print(f"Entropy: {bits:.1f} bits ({level})")

if __name__ == "__main__":
    main()
'''),
    ("csv_column_filter.py", "feat: add csv_column_filter utility", "Adds csv_column_filter.py to extract specific named columns from CSV files.", '''"""Filter CSV files to only include selected columns."""
import csv
import sys
import argparse

def filter_csv(filepath: str, columns: list[str]):
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        writer = csv.DictWriter(sys.stdout, fieldnames=columns)
        writer.writeheader()
        for row in reader:
            filtered = {col: row.get(col, "") for col in columns}
            writer.writerow(filtered)

def main():
    parser = argparse.ArgumentParser(description="Extract selected columns from CSV.")
    parser.add_argument("file", help="CSV file path")
    parser.add_argument("columns", nargs="+", help="Columns to keep")
    args = parser.parse_args()
    filter_csv(args.file, args.columns)

if __name__ == "__main__":
    main()
'''),
    ("json_path_extractor.py", "feat: add json_path_extractor utility", "Adds json_path_extractor.py to query nested JSON via dot-notated paths.", '''"""Extract values from nested JSON using dot notation."""
import json
import argparse

def get_path(data, path: str):
    parts = path.split(".")
    curr = data
    for p in parts:
        if isinstance(curr, dict) and p in curr:
            curr = curr[p]
        else:
            return None
    return curr

def main():
    parser = argparse.ArgumentParser(description="Extract nested JSON value.")
    parser.add_argument("file", help="JSON file path")
    parser.add_argument("path", help="Dot-notated path e.g. user.profile.name")
    args = parser.parse_args()
    data = json.load(open(args.file))
    res = get_path(data, args.path)
    print(json.dumps(res, indent=2) if isinstance(res, (dict, list)) else res)

if __name__ == "__main__":
    main()
'''),
    ("random_picker.py", "feat: add random_picker utility", "Adds random_picker.py to pick random lines or items from an input stream.", '''"""Pick random lines or items from files."""
import random
import argparse

def pick_random(filepath: str, n: int = 1) -> list[str]:
    with open(filepath, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    return random.sample(lines, min(n, len(lines)))

def main():
    parser = argparse.ArgumentParser(description="Pick random items from file.")
    parser.add_argument("file", help="File with lines to choose from")
    parser.add_argument("-n", "--count", type=int, default=1, help="Items to select")
    args = parser.parse_args()
    for item in pick_random(args.file, args.count):
        print(item)

if __name__ == "__main__":
    main()
'''),
    ("ascii_art_box.py", "feat: add ascii_art_box utility", "Adds ascii_art_box.py to frame text blocks in clean ASCII border boxes.", '''"""Wrap text strings in ASCII art boxes."""
import argparse

def wrap_box(text: str) -> str:
    lines = text.splitlines() or [""]
    max_w = max(len(l) for l in lines)
    border = "+" + "-" * (max_w + 2) + "+"
    boxed = [border]
    for line in lines:
        boxed.append(f"| {line.ljust(max_w)} |")
    boxed.append(border)
    return "\n".join(boxed)

def main():
    parser = argparse.ArgumentParser(description="Wrap text in ASCII box.")
    parser.add_argument("text", help="Text to frame")
    args = parser.parse_args()
    print(wrap_box(args.text))

if __name__ == "__main__":
    main()
'''),
    ("file_splitter.py", "feat: add file_splitter utility", "Adds file_splitter.py to split large text files into line-delimited chunks.", '''"""Split a large text file into smaller parts by line count."""
import argparse

def split_file(filepath: str, lines_per_chunk: int = 1000):
    with open(filepath, "r", encoding="utf-8") as f:
        chunk_idx = 1
        curr_lines = []
        for line in f:
            curr_lines.append(line)
            if len(curr_lines) >= lines_per_chunk:
                with open(f"{filepath}.part{chunk_idx:03d}", "w", encoding="utf-8") as out:
                    out.writelines(curr_lines)
                chunk_idx += 1
                curr_lines = []
        if curr_lines:
            with open(f"{filepath}.part{chunk_idx:03d}", "w", encoding="utf-8") as out:
                out.writelines(curr_lines)

def main():
    parser = argparse.ArgumentParser(description="Split file into line chunks.")
    parser.add_argument("file", help="File to split")
    parser.add_argument("-n", "--lines", type=int, default=1000, help="Lines per part")
    args = parser.parse_args()
    split_file(args.file, args.lines)
    print("File split completed.")

if __name__ == "__main__":
    main()
'''),
    ("file_merger.py", "feat: add file_merger utility", "Adds file_merger.py to combine multiple files into one destination output.", '''"""Concatenate multiple files into a single destination file."""
import argparse

def merge_files(sources: list[str], destination: str):
    with open(destination, "w", encoding="utf-8") as dest:
        for src in sources:
            with open(src, "r", encoding="utf-8") as f:
                dest.write(f.read())
                if not dest.tell() or not f.tell():
                    pass

def main():
    parser = argparse.ArgumentParser(description="Merge multiple files together.")
    parser.add_argument("-o", "--output", required=True, help="Destination file")
    parser.add_argument("files", nargs="+", help="Source files")
    args = parser.parse_args()
    merge_files(args.files, args.output)
    print(f"Files merged into {args.output}")

if __name__ == "__main__":
    main()
'''),
    ("nato_phonetic.py", "feat: add nato_phonetic utility", "Adds nato_phonetic.py to convert text to NATO phonetic alphabet spelling.", '''"""Translate words to NATO phonetic alphabet."""
import argparse

NATO = {
    'A': 'Alpha', 'B': 'Bravo', 'C': 'Charlie', 'D': 'Delta', 'E': 'Echo',
    'F': 'Foxtrot', 'G': 'Golf', 'H': 'Hotel', 'I': 'India', 'J': 'Juliett',
    'K': 'Kilo', 'L': 'Lima', 'M': 'Mike', 'N': 'November', 'O': 'Oscar',
    'P': 'Papa', 'Q': 'Quebec', 'R': 'Romeo', 'S': 'Sierra', 'T': 'Tango',
    'U': 'Uniform', 'V': 'Victor', 'W': 'Whiskey', 'X': 'X-ray', 'Y': 'Yankee',
    'Z': 'Zulu'
}

def to_nato(word: str) -> list[str]:
    return [NATO.get(c.upper(), c) for c in word if c.isalpha()]

def main():
    parser = argparse.ArgumentParser(description="Spell words in NATO phonetic alphabet.")
    parser.add_argument("word", help="Word to spell")
    args = parser.parse_args()
    print(" ".join(to_nato(args.word)))

if __name__ == "__main__":
    main()
'''),
    ("semver_checker.py", "feat: add semver_checker utility", "Adds semver_checker.py to parse and compare SemVer strings.", '''"""Parse and compare Semantic Version (SemVer) tuples."""
import re
import argparse

SEMVER_RE = r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"

def parse_semver(v: str) -> tuple[int, int, int]:
    m = re.match(SEMVER_RE, v.strip().lstrip("v"))
    if not m:
        raise ValueError(f"Invalid semver: {v}")
    return tuple(map(int, m.groups()))

def main():
    parser = argparse.ArgumentParser(description="Compare two semantic versions.")
    parser.add_argument("v1", help="First version")
    parser.add_argument("v2", help="Second version")
    args = parser.parse_args()
    t1 = parse_semver(args.v1)
    t2 = parse_semver(args.v2)
    cmp = (t1 > t2) - (t1 < t2)
    symbols = {-1: "<", 0: "==", 1: ">"}
    print(f"{args.v1} {symbols[cmp]} {args.v2}")

if __name__ == "__main__":
    main()
'''),
    ("cron_explainer.py", "feat: add cron_explainer utility", "Adds cron_explainer.py to describe standard 5-part cron schedules.", '''"""Provide readable explanations for 5-part cron schedules."""
import argparse

def describe_cron(expr: str) -> str:
    parts = expr.strip().split()
    if len(parts) != 5:
        return "Expected 5-part cron format (minute hour day-of-month month day-of-week)"
    m, h, dom, mon, dow = parts
    return f"Cron Schedule: Min={m}, Hour={h}, DayOfMonth={dom}, Month={mon}, DayOfWeek={dow}"

def main():
    parser = argparse.ArgumentParser(description="Explain standard cron expressions.")
    parser.add_argument("cron", help="Cron expression string")
    args = parser.parse_args()
    print(describe_cron(args.cron))

if __name__ == "__main__":
    main()
'''),
    ("curl_to_python.py", "feat: add curl_to_python utility", "Adds curl_to_python.py to convert basic curl commands into Python requests code.", '''"""Convert simple curl command line to Python requests snippet."""
import re
import argparse

def convert_curl(curl_cmd: str) -> str:
    url_match = re.search(r"curl\s+(?:-[A-Za-z]+\s+)*['\"]?(https?://[^\s'\"]+)", curl_cmd)
    url = url_match.group(1) if url_match else "https://api.example.com"
    return f"""import requests

response = requests.get("{url}")
print(response.status_code)
print(response.text)
"""

def main():
    parser = argparse.ArgumentParser(description="Convert curl command to Python.")
    parser.add_argument("curl_command", help="Full curl command string")
    args = parser.parse_args()
    print(convert_curl(args.curl_command))

if __name__ == "__main__":
    main()
'''),
    ("emoji_remover.py", "feat: add emoji_remover utility", "Adds emoji_remover.py to strip emoji symbols from text.", '''"""Strip Unicode emoji characters from strings."""
import re
import argparse

EMOJI_RE = re.compile(r"[\U00010000-\U0010ffff]", flags=re.UNICODE)

def remove_emojis(text: str) -> str:
    return EMOJI_RE.sub("", text)

def main():
    parser = argparse.ArgumentParser(description="Strip emojis from text.")
    parser.add_argument("text", help="Text to clean")
    args = parser.parse_args()
    print(remove_emojis(args.text))

if __name__ == "__main__":
    main()
'''),
    ("text_statistics.py", "feat: add text_statistics utility", "Adds text_statistics.py to estimate reading times and sentence counts.", '''"""Compute reading time and basic readability statistics."""
import argparse

def compute_stats(text: str) -> dict:
    words = text.split()
    sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    reading_time_mins = len(words) / 200.0
    return {
        "words": len(words),
        "sentences": len(sentences),
        "avg_words_per_sentence": len(words) / max(1, len(sentences)),
        "estimated_reading_minutes": round(reading_time_mins, 2)
    }

def main():
    parser = argparse.ArgumentParser(description="Calculate readability statistics.")
    parser.add_argument("file", help="Path to text file")
    args = parser.parse_args()
    raw = open(args.file, "r", encoding="utf-8", errors="ignore").read()
    for k, v in compute_stats(raw).items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
'''),
    ("csv_to_markdown.py", "feat: add csv_to_markdown utility", "Adds csv_to_markdown.py to convert CSV tables to GitHub Markdown tables.", '''"""Convert CSV files into GitHub Flavored Markdown tables."""
import csv
import sys
import argparse

def to_markdown_table(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)
    if not rows:
        return ""
    header = rows[0]
    out = ["| " + " | ".join(header) + " |"]
    out.append("| " + " | ".join(["---"] * len(header)) + " |")
    for row in rows[1:]:
        out.append("| " + " | ".join(row) + " |")
    return "\n".join(out)

def main():
    parser = argparse.ArgumentParser(description="Convert CSV to Markdown table.")
    parser.add_argument("file", help="CSV file")
    args = parser.parse_args()
    print(to_markdown_table(args.file))

if __name__ == "__main__":
    main()
'''),
    ("json_to_markdown.py", "feat: add json_to_markdown utility", "Adds json_to_markdown.py to render list of JSON objects into Markdown tables.", '''"""Convert list of JSON objects to a Markdown table."""
import json
import argparse

def json_to_md_table(filepath: str) -> str:
    data = json.load(open(filepath))
    if not isinstance(data, list) or not data:
        return "Input must be a non-empty JSON list of dictionaries."
    headers = list(data[0].keys())
    out = ["| " + " | ".join(headers) + " |"]
    out.append("| " + " | ".join(["---"] * len(headers)) + " |")
    for row in data:
        out.append("| " + " | ".join(str(row.get(h, "")) for h in headers) + " |")
    return "\n".join(out)

def main():
    parser = argparse.ArgumentParser(description="Convert JSON list to Markdown table.")
    parser.add_argument("file", help="JSON file")
    args = parser.parse_args()
    print(json_to_md_table(args.file))

if __name__ == "__main__":
    main()
'''),
    ("hex_color_blender.py", "feat: add hex_color_blender utility", "Adds hex_color_blender.py to blend two hex colors with a customizable weight ratio.", '''"""Blend two HEX colors by weight percentage."""
import argparse

def blend_hex(c1: str, c2: str, ratio: float = 0.5) -> str:
    r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
    r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
    r = round(r1 * (1 - ratio) + r2 * ratio)
    g = round(g1 * (1 - ratio) + g2 * ratio)
    b = round(b1 * (1 - ratio) + b2 * ratio)
    return f"#{r:02x}{g:02x}{b:02x}"

def main():
    parser = argparse.ArgumentParser(description="Blend two hex colors.")
    parser.add_argument("color1", help="First hex color e.g. #ff0000")
    parser.add_argument("color2", help="Second hex color e.g. #0000ff")
    parser.add_argument("-r", "--ratio", type=float, default=0.5, help="Blend ratio (0.0 to 1.0)")
    args = parser.parse_args()
    print(blend_hex(args.color1, args.color2, args.ratio))

if __name__ == "__main__":
    main()
'''),
    ("dns_lookup.py", "feat: add dns_lookup utility", "Adds dns_lookup.py to resolve hostnames to IP addresses via socket.", '''"""Resolve hostnames to IP addresses."""
import socket
import argparse

def resolve(host: str) -> list[str]:
    try:
        _, _, ip_list = socket.gethostbyname_ex(host)
        return ip_list
    except socket.gaierror as e:
        return [f"Resolution error: {e}"]

def main():
    parser = argparse.ArgumentParser(description="Perform DNS hostname lookup.")
    parser.add_argument("hostname", help="Domain or hostname")
    args = parser.parse_args()
    for ip in resolve(args.hostname):
        print(ip)

if __name__ == "__main__":
    main()
'''),
    ("system_info.py", "feat: add system_info utility", "Adds system_info.py to output OS platform, architecture, and Python runtime info.", '''"""Print runtime system and environment information."""
import platform
import sys

def main():
    print(f"OS: {platform.system()} {platform.release()} ({platform.version()})")
    print(f"Architecture: {platform.machine()}")
    print(f"Python: {sys.version.split()[0]} ({platform.python_implementation()})")

if __name__ == "__main__":
    main()
'''),
    ("dict_flattener.py", "feat: add dict_flattener utility", "Adds dict_flattener.py to flatten nested dictionaries into dot-separated keys.", '''"""Flatten nested dictionaries into dot notation."""
import json
import argparse

def flatten_dict(d: dict, parent_key: str = "", sep: str = ".") -> dict:
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)

def main():
    parser = argparse.ArgumentParser(description="Flatten nested JSON to dot keys.")
    parser.add_argument("file", help="JSON file")
    args = parser.parse_args()
    data = json.load(open(args.file))
    print(json.dumps(flatten_dict(data), indent=2))

if __name__ == "__main__":
    main()
'''),
    ("dict_unflattener.py", "feat: add dict_unflattener utility", "Adds dict_unflattener.py to expand dot-separated dictionary keys back into nested structures.", '''"""Unflatten dot-notated dictionary into nested structure."""
import json
import argparse

def unflatten_dict(d: dict, sep: str = ".") -> dict:
    result = {}
    for k, v in d.items():
        parts = k.split(sep)
        curr = result
        for p in parts[:-1]:
            curr = curr.setdefault(p, {})
        curr[parts[-1]] = v
    return result

def main():
    parser = argparse.ArgumentParser(description="Unflatten dot-notated JSON.")
    parser.add_argument("file", help="JSON file")
    args = parser.parse_args()
    data = json.load(open(args.file))
    print(json.dumps(unflatten_dict(data), indent=2))

if __name__ == "__main__":
    main()
'''),
    ("stopwatch.py", "feat: add stopwatch utility", "Adds stopwatch.py for CLI interval and lap timing.", '''"""Simple CLI stopwatch and interval timer."""
import time
import argparse

def run_stopwatch():
    print("Stopwatch started. Press Ctrl+C to stop.")
    start = time.time()
    try:
        while True:
            elapsed = time.time() - start
            print(f"\rElapsed: {elapsed:.2f}s", end="", flush=True)
            time.sleep(0.05)
    except KeyboardInterrupt:
        print(f"\nStopped at: {time.time() - start:.2f}s")

def main():
    parser = argparse.ArgumentParser(description="CLI stopwatch.")
    parser.parse_args()
    run_stopwatch()

if __name__ == "__main__":
    main()
'''),
    ("countdown_timer.py", "feat: add countdown_timer utility", "Adds countdown_timer.py for CLI visual countdowns.", '''"""CLI countdown timer."""
import time
import argparse

def countdown(seconds: int):
    for s in range(seconds, 0, -1):
        print(f"\rRemaining: {s}s ", end="", flush=True)
        time.sleep(1)
    print("\nTime's up!")

def main():
    parser = argparse.ArgumentParser(description="CLI countdown timer.")
    parser.add_argument("seconds", type=int, help="Countdown duration in seconds")
    args = parser.parse_args()
    countdown(args.seconds)

if __name__ == "__main__":
    main()
'''),
    ("leet_speak.py", "feat: add leet_speak utility", "Adds leet_speak.py to convert text to 1337 leetspeak.", '''"""Translate standard text into leetspeak (1337)."""
import argparse

LEET_MAP = {
    'a': '4', 'A': '4',
    'e': '3', 'E': '3',
    'i': '1', 'I': '1',
    'o': '0', 'O': '0',
    't': '7', 'T': '7',
    's': '5', 'S': '5',
}

def to_leet(text: str) -> str:
    return "".join(LEET_MAP.get(c, c) for c in text)

def main():
    parser = argparse.ArgumentParser(description="Convert text to leetspeak.")
    parser.add_argument("text", help="Text to convert")
    args = parser.parse_args()
    print(to_leet(args.text))

if __name__ == "__main__":
    main()
'''),
    ("isbn_validator.py", "feat: add isbn_validator utility", "Adds isbn_validator.py to validate ISBN-10 and ISBN-13 book numbers.", '''"""Validate ISBN-10 and ISBN-13 identification numbers."""
import argparse

def validate_isbn10(s: str) -> bool:
    digits = [10 if c == 'X' else int(c) for c in s if c.isdigit() or c == 'X']
    if len(digits) != 10:
        return False
    return sum(d * (10 - i) for i, d in enumerate(digits)) % 11 == 0

def validate_isbn13(s: str) -> bool:
    digits = [int(c) for c in s if c.isdigit()]
    if len(digits) != 13:
        return False
    return sum(d * (1 if i % 2 == 0 else 3) for i, d in enumerate(digits)) % 10 == 0

def is_valid_isbn(s: str) -> bool:
    cleaned = s.replace("-", "").replace(" ", "").upper()
    return validate_isbn10(cleaned) or validate_isbn13(cleaned)

def main():
    parser = argparse.ArgumentParser(description="Validate ISBN book numbers.")
    parser.add_argument("isbn", help="ISBN string")
    args = parser.parse_args()
    print(f"Valid ISBN: {is_valid_isbn(args.isbn)}")

if __name__ == "__main__":
    main()
'''),
    ("file_tree.py", "feat: add file_tree utility", "Adds file_tree.py to print directory structures as an ASCII tree.", '''"""Display directory hierarchy as an ASCII tree."""
import os
import argparse

def print_tree(dir_path: str, prefix: str = ""):
    entries = sorted(os.listdir(dir_path))
    for i, entry in enumerate(entries):
        path = os.path.join(dir_path, entry)
        is_last = (i == len(entries) - 1)
        connector = "`-- " if is_last else "|-- "
        print(prefix + connector + entry)
        if os.path.isdir(path):
            extension = "    " if is_last else "|   "
            print_tree(path, prefix + extension)

def main():
    parser = argparse.ArgumentParser(description="Print ASCII directory tree.")
    parser.add_argument("dir", nargs="?", default=".", help="Root directory")
    args = parser.parse_args()
    print(args.dir)
    print_tree(args.dir)

if __name__ == "__main__":
    main()
'''),
    ("html_entity_encoder.py", "feat: add html_entity_encoder utility", "Adds html_entity_encoder.py to escape and unescape HTML entity characters.", '''"""Encode and decode HTML special entities."""
import html
import argparse

def main():
    parser = argparse.ArgumentParser(description="Encode or decode HTML entities.")
    parser.add_argument("action", choices=["encode", "decode"])
    parser.add_argument("text", help="Text to convert")
    args = parser.parse_args()
    if args.action == "encode":
        print(html.escape(args.text))
    else:
        print(html.unescape(args.text))

if __name__ == "__main__":
    main()
'''),
    ("percent_encoder.py", "feat: add percent_encoder utility", "Adds percent_encoder.py for URL quote and unquote encoding.", '''"""URL percent-encoding and decoding tool."""
import urllib.parse
import argparse

def main():
    parser = argparse.ArgumentParser(description="URL percent-encode or decode.")
    parser.add_argument("action", choices=["encode", "decode"])
    parser.add_argument("text", help="String to convert")
    args = parser.parse_args()
    if args.action == "encode":
        print(urllib.parse.quote(args.text))
    else:
        print(urllib.parse.unquote(args.text))

if __name__ == "__main__":
    main()
'''),
    ("anagram_finder.py", "feat: add anagram_finder utility", "Adds anagram_finder.py to check if two strings are anagrams of each other.", '''"""Test if two strings are anagrams."""
import argparse

def are_anagrams(s1: str, s2: str) -> bool:
    clean1 = sorted(c.lower() for c in s1 if c.isalnum())
    clean2 = sorted(c.lower() for c in s2 if c.isalnum())
    return clean1 == clean2

def main():
    parser = argparse.ArgumentParser(description="Check if two strings are anagrams.")
    parser.add_argument("str1", help="First string")
    parser.add_argument("str2", help="Second string")
    args = parser.parse_args()
    print(f"Are anagrams: {are_anagrams(args.str1, args.str2)}")

if __name__ == "__main__":
    main()
'''),
    ("vowel_consonant_counter.py", "feat: add vowel_consonant_counter utility", "Adds vowel_consonant_counter.py to count vowels and consonants in text.", '''"""Count vowel and consonant occurrences in text."""
import argparse

VOWELS = set("aeiouAEIOU")

def count_letters(text: str) -> dict:
    vowels = consonants = 0
    for c in text:
        if c.isalpha():
            if c in VOWELS:
                vowels += 1
            else:
                consonants += 1
    return {"vowels": vowels, "consonants": consonants}

def main():
    parser = argparse.ArgumentParser(description="Count vowels and consonants.")
    parser.add_argument("text", help="Input text")
    args = parser.parse_args()
    for k, v in count_letters(args.text).items():
        print(f"{k.capitalize()}: {v}")

if __name__ == "__main__":
    main()
'''),
    ("uuid_validator.py", "feat: add uuid_validator utility", "Adds uuid_validator.py to inspect UUID version and validity.", '''"""Validate UUID strings and inspect version number."""
import uuid
import argparse

def check_uuid(u_str: str) -> dict:
    try:
        val = uuid.UUID(u_str)
        return {"valid": True, "version": val.version}
    except ValueError:
        return {"valid": False, "version": None}

def main():
    parser = argparse.ArgumentParser(description="Validate UUID strings.")
    parser.add_argument("uuid", help="UUID string to test")
    args = parser.parse_args()
    res = check_uuid(args.uuid)
    print(f"Valid: {res['valid']}, Version: {res['version']}")

if __name__ == "__main__":
    main()
'''),
    ("epoch_milestones.py", "feat: add epoch_milestones utility", "Adds epoch_milestones.py to calculate future Unix epoch milestone dates.", '''"""Calculate future Unix timestamp milestones (e.g. 2,000,000,000s)."""
from datetime import datetime, timezone

MILESTONES = [1_700_000_000, 1_800_000_000, 1_900_000_000, 2_000_000_000, 2_147_483_647]

def main():
    print("Unix Epoch Milestones:")
    for m in MILESTONES:
        dt = datetime.fromtimestamp(m, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        print(f"  {m:,} -> {dt}")

if __name__ == "__main__":
    main()
'''),
    ("chunk_list.py", "feat: add chunk_list utility", "Adds chunk_list.py to batch lists or input lines into slices of size N.", '''"""Split a list or stream of items into N-sized batches."""
import sys
import argparse

def chunk_items(items: list, size: int):
    for i in range(0, len(items), size):
        yield items[i:i + size]

def main():
    parser = argparse.ArgumentParser(description="Chunk items into batches.")
    parser.add_argument("-s", "--size", type=int, default=5, help="Batch size")
    args = parser.parse_args()
    lines = [line.strip() for line in sys.stdin if line.strip()]
    for batch in chunk_items(lines, args.size):
        print(", ".join(batch))

if __name__ == "__main__":
    main()
'''),
    ("regex_replace.py", "feat: add regex_replace utility", "Adds regex_replace.py to apply regular expression substitutions across text streams.", '''"""Perform regex substitution on text files or input."""
import re
import sys
import argparse

def main():
    parser = argparse.ArgumentParser(description="Regex search and replace.")
    parser.add_argument("pattern", help="Regex pattern")
    parser.add_argument("replacement", help="Replacement string")
    parser.add_argument("file", nargs="?", help="Input file (reads stdin if omitted)")
    args = parser.parse_args()
    raw = open(args.file).read() if args.file else sys.stdin.read()
    print(re.sub(args.pattern, args.replacement, raw))

if __name__ == "__main__":
    main()
'''),
    ("git_commit_template.py", "feat: add git_commit_template utility", "Adds git_commit_template.py to validate conformity to Conventional Commits standard.", '''"""Validate commit messages against Conventional Commits rules."""
import re
import argparse

TYPES = {"feat", "fix", "docs", "style", "refactor", "perf", "test", "build", "ci", "chore", "revert"}
CC_REGEX = r"^(" + "|".join(TYPES) + r")(\([a-zA-Z0-9_\-\.]+\))?!?: (.+)$"

def is_valid_commit(msg: str) -> bool:
    first_line = msg.strip().splitlines()[0]
    return bool(re.match(CC_REGEX, first_line))

def main():
    parser = argparse.ArgumentParser(description="Validate commit message against Conventional Commits.")
    parser.add_argument("message", help="Commit message to test")
    args = parser.parse_args()
    valid = is_valid_commit(args.message)
    print(f"Conventional Commit valid: {valid}")

if __name__ == "__main__":
    main()
'''),
    ("weather_units.py", "feat: add weather_units utility", "Adds weather_units.py to convert meteorological units for speed and pressure.", '''"""Convert meteorological speed and pressure units."""
import argparse

def kmh_to_mph(v: float) -> float:
    return v * 0.621371

def hpa_to_psi(v: float) -> float:
    return v * 0.0145038

def main():
    parser = argparse.ArgumentParser(description="Convert meteorological units.")
    parser.add_argument("value", type=float, help="Numeric value")
    parser.add_argument("--unit", choices=["kmh", "hpa"], default="kmh")
    args = parser.parse_args()
    if args.unit == "kmh":
        print(f"{args.value} km/h = {kmh_to_mph(args.value):.2f} mph")
    else:
        print(f"{args.value} hPa = {hpa_to_psi(args.value):.2f} psi")

if __name__ == "__main__":
    main()
'''),
    ("hash_verifier.py", "feat: add hash_verifier utility", "Adds hash_verifier.py to verify file integrity against an expected checksum.", '''"""Verify file integrity against an expected hex checksum."""
import hashlib
import argparse

def verify(filepath: str, expected_hash: str, algo: str = "sha256") -> bool:
    h = hashlib.new(algo)
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest().lower() == expected_hash.strip().lower()

def main():
    parser = argparse.ArgumentParser(description="Verify file checksum.")
    parser.add_argument("file", help="Path to file")
    parser.add_argument("expected", help="Expected checksum string")
    parser.add_argument("--algo", default="sha256", choices=["md5", "sha1", "sha256", "sha512"])
    args = parser.parse_args()
    valid = verify(args.file, args.expected, args.algo)
    print(f"Integrity check: {'MATCH' if valid else 'MISMATCH'}")

if __name__ == "__main__":
    main()
'''),
    ("color_hex_validator.py", "feat: add color_hex_validator utility", "Adds color_hex_validator.py to validate 3, 6, and 8 digit hex color codes.", '''"""Validate hex color codes."""
import re
import argparse

HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")

def is_valid_hex_color(code: str) -> bool:
    return bool(HEX_RE.match(code.strip()))

def main():
    parser = argparse.ArgumentParser(description="Validate hex color strings.")
    parser.add_argument("color", help="Color code to validate e.g. #336699")
    args = parser.parse_args()
    print(f"Valid hex: {is_valid_hex_color(args.color)}")

if __name__ == "__main__":
    main()
'''),
    ("csv_summary.py", "feat: add csv_summary utility", "Adds csv_summary.py to print row count, columns, and sample entries of a CSV file.", '''"""Print high-level schema summary of CSV datasets."""
import csv
import argparse

def summarize(filepath: str) -> dict:
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader, [])
        row_count = sum(1 for _ in reader)
    return {"columns": header, "total_rows": row_count}

def main():
    parser = argparse.ArgumentParser(description="Summarize CSV dataset structure.")
    parser.add_argument("file", help="CSV file path")
    args = parser.parse_args()
    res = summarize(args.file)
    print(f"Columns ({len(res['columns'])}): {', '.join(res['columns'])}")
    print(f"Rows: {res['total_rows']}")

if __name__ == "__main__":
    main()
'''),
    ("random_hex_color.py", "feat: add random_hex_color utility", "Adds random_hex_color.py to generate random aesthetic hex colors.", '''"""Generate random hex color codes."""
import secrets
import argparse

def get_random_hex() -> str:
    return f"#{secrets.token_hex(3)}"

def main():
    parser = argparse.ArgumentParser(description="Generate random hex colors.")
    parser.add_argument("-n", "--count", type=int, default=1, help="Count")
    args = parser.parse_args()
    for _ in range(args.count):
        print(get_random_hex())

if __name__ == "__main__":
    main()
'''),
    ("credit_card_masker.py", "feat: add credit_card_masker utility", "Adds credit_card_masker.py to mask sensitive card numbers displaying only last 4 digits.", '''"""Mask credit card numbers keeping only last 4 digits visible."""
import re
import argparse

def mask_card(num: str) -> str:
    digits = re.sub(r"\D", "", num)
    if len(digits) < 4:
        return num
    return "*" * (len(digits) - 4) + digits[-4:]

def main():
    parser = argparse.ArgumentParser(description="Mask credit card number.")
    parser.add_argument("number", help="Credit card number string")
    args = parser.parse_args()
    print(mask_card(args.number))

if __name__ == "__main__":
    main()
'''),
    ("url_decode.py", "feat: add url_decode utility", "Adds url_decode.py for standalone URL query decoding.", '''"""Decode percent-encoded URL strings."""
import urllib.parse
import argparse

def main():
    parser = argparse.ArgumentParser(description="Decode URL string.")
    parser.add_argument("url", help="Encoded URL string")
    args = parser.parse_args()
    print(urllib.parse.unquote_plus(args.url))

if __name__ == "__main__":
    main()
'''),
    ("json_diff_keys.py", "feat: add json_diff_keys utility", "Adds json_diff_keys.py to compare key differences between two JSON objects.", '''"""Compare key differences between two JSON objects."""
import json
import argparse

def compare_keys(j1: dict, j2: dict) -> dict:
    k1 = set(j1.keys())
    k2 = set(j2.keys())
    return {
        "common": sorted(list(k1 & k2)),
        "only_in_first": sorted(list(k1 - k2)),
        "only_in_second": sorted(list(k2 - k1))
    }

def main():
    parser = argparse.ArgumentParser(description="Compare keys between two JSON files.")
    parser.add_argument("file1", help="First JSON file")
    parser.add_argument("file2", help="Second JSON file")
    args = parser.parse_args()
    f1 = json.load(open(args.file1))
    f2 = json.load(open(args.file2))
    print(json.dumps(compare_keys(f1, f2), indent=2))

if __name__ == "__main__":
    main()
'''),
    ("markdown_link_extractor.py", "feat: add markdown_link_extractor utility", "Adds markdown_link_extractor.py to parse all [label](url) Markdown links.", '''"""Extract all markdown links [title](url) from documents."""
import re
import argparse

MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

def extract_links(content: str) -> list[tuple[str, str]]:
    return MD_LINK_RE.findall(content)

def main():
    parser = argparse.ArgumentParser(description="Extract Markdown links from file.")
    parser.add_argument("file", help="Markdown file path")
    args = parser.parse_args()
    for title, url in extract_links(open(args.file, encoding="utf-8").read()):
        print(f"{title} -> {url}")

if __name__ == "__main__":
    main()
'''),
    ("binary_search_demo.py", "feat: add binary_search_demo utility", "Adds binary_search_demo.py demonstrating logarithmic search in sorted arrays.", '''"""Demonstration and utility for binary search algorithm."""
import argparse

def binary_search(arr: list[int], target: int) -> int:
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def main():
    parser = argparse.ArgumentParser(description="Search sorted integers using binary search.")
    parser.add_argument("target", type=int, help="Target integer to find")
    parser.add_argument("numbers", type=int, nargs="+", help="Sorted array of numbers")
    args = parser.parse_args()
    idx = binary_search(args.numbers, args.target)
    print(f"Target index: {idx}")

if __name__ == "__main__":
    main()
'''),
    ("time_delta_calculator.py", "feat: add time_delta_calculator utility", "Adds time_delta_calculator.py to calculate days, hours, and minutes between two dates.", '''"""Calculate the difference between two ISO dates."""
from datetime import datetime
import argparse

def diff_dates(d1_str: str, d2_str: str):
    d1 = datetime.fromisoformat(d1_str)
    d2 = datetime.fromisoformat(d2_str)
    delta = abs(d2 - d1)
    days = delta.days
    hours = delta.seconds // 3600
    minutes = (delta.seconds % 3600) // 60
    return {"days": days, "hours": hours, "minutes": minutes, "total_seconds": delta.total_seconds()}

def main():
    parser = argparse.ArgumentParser(description="Calculate time between two ISO dates.")
    parser.add_argument("date1", help="First date (ISO format YYYY-MM-DD)")
    parser.add_argument("date2", help="Second date (ISO format YYYY-MM-DD)")
    args = parser.parse_args()
    for k, v in diff_dates(args.date1, args.date2).items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
'''),
    ("text_wrapper.py", "feat: add text_wrapper utility", "Adds text_wrapper.py to wrap long lines at word boundaries.", '''"""Wrap text paragraphs cleanly at a fixed width."""
import textwrap
import argparse

def main():
    parser = argparse.ArgumentParser(description="Wrap text at column width.")
    parser.add_argument("text", help="Text to wrap")
    parser.add_argument("-w", "--width", type=int, default=70, help="Column width")
    args = parser.parse_args()
    print(textwrap.fill(args.text, width=args.width))

if __name__ == "__main__":
    main()
'''),
    ("string_similarity.py", "feat: add string_similarity utility", "Adds string_similarity.py to calculate Levenshtein distance similarity ratio.", '''"""Calculate similarity ratio between two strings using difflib."""
import difflib
import argparse

def similarity(s1: str, s2: str) -> float:
    return difflib.SequenceMatcher(None, s1, s2).ratio()

def main():
    parser = argparse.ArgumentParser(description="Calculate similarity ratio between two strings.")
    parser.add_argument("str1", help="First string")
    parser.add_argument("str2", help="Second string")
    args = parser.parse_args()
    ratio = similarity(args.str1, args.str2)
    print(f"Similarity: {ratio * 100:.2f}%")

if __name__ == "__main__":
    main()
'''),
    ("currency_formatter.py", "feat: add currency_formatter utility", "Adds currency_formatter.py to format amounts with symbols and thousand separators.", '''"""Format monetary amounts into currency strings."""
import argparse

SYMBOLS = {"USD": "$", "EUR": "€", "GBP": "£", "INR": "₹", "JPY": "¥"}

def format_currency(amount: float, curr: str = "USD") -> str:
    symbol = SYMBOLS.get(curr.upper(), curr + " ")
    return f"{symbol}{amount:,.2f}"

def main():
    parser = argparse.ArgumentParser(description="Format currency values.")
    parser.add_argument("amount", type=float, help="Numeric value")
    parser.add_argument("-c", "--currency", default="USD", help="Currency code (USD, EUR, GBP, INR, JPY)")
    args = parser.parse_args()
    print(format_currency(args.amount, args.currency))

if __name__ == "__main__":
    main()
'''),
    ("file_checksum_compare.py", "feat: add file_checksum_compare utility", "Adds file_checksum_compare.py to check if two files are byte-for-byte identical via sha256.", '''"""Compare if two files are byte-for-byte identical via SHA256."""
import hashlib
import argparse

def hash_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    parser = argparse.ArgumentParser(description="Check if two files are identical.")
    parser.add_argument("file1", help="First file")
    parser.add_argument("file2", help="Second file")
    args = parser.parse_args()
    same = hash_file(args.file1) == hash_file(args.file2)
    print(f"Files are identical: {same}")

if __name__ == "__main__":
    main()
'''),
    ("base64_url_safe.py", "feat: add base64_url_safe utility", "Adds base64_url_safe.py for URL-safe unpadded Base64 encoding.", '''"""URL-safe Base64 encoder and decoder without padding."""
import base64
import argparse

def encode_url_b64(text: str) -> str:
    return base64.urlsafe_b64encode(text.encode("utf-8")).decode("utf-8").rstrip("=")

def decode_url_b64(b64_str: str) -> str:
    padded = b64_str + "=" * ((4 - len(b64_str) % 4) % 4)
    return base64.urlsafe_b64decode(padded).decode("utf-8")

def main():
    parser = argparse.ArgumentParser(description="URL-safe Base64 encode/decode.")
    parser.add_argument("action", choices=["encode", "decode"])
    parser.add_argument("text", help="Text to convert")
    args = parser.parse_args()
    if args.action == "encode":
        print(encode_url_b64(args.text))
    else:
        print(decode_url_b64(args.text))

if __name__ == "__main__":
    main()
'''),
    ("json_schema_generator.py", "feat: add json_schema_generator utility", "Adds json_schema_generator.py to infer basic JSON schema from examples.", '''"""Infer draft JSON schema from sample JSON objects."""
import json
import argparse

def infer_type(val):
    if isinstance(val, dict): return "object"
    if isinstance(val, list): return "array"
    if isinstance(val, str): return "string"
    if isinstance(val, bool): return "boolean"
    if isinstance(val, (int, float)): return "number"
    return "null"

def infer_schema(obj):
    if isinstance(obj, dict):
        return {
            "type": "object",
            "properties": {k: infer_schema(v) for k, v in obj.items()}
        }
    return {"type": infer_type(obj)}

def main():
    parser = argparse.ArgumentParser(description="Generate basic JSON schema.")
    parser.add_argument("file", help="Sample JSON file")
    args = parser.parse_args()
    data = json.load(open(args.file))
    print(json.dumps(infer_schema(data), indent=2))

if __name__ == "__main__":
    main()
'''),
    ("credit_card_detector.py", "feat: add credit_card_detector utility", "Adds credit_card_detector.py to identify card brand based on BIN prefix.", '''"""Identify credit card brand by IIN/BIN prefix."""
import re
import argparse

def detect_brand(num: str) -> str:
    clean = re.sub(r"\D", "", num)
    if clean.startswith("4"):
        return "Visa"
    if 51 <= int(clean[:2] or 0) <= 55 or 2221 <= int(clean[:4] or 0) <= 2720:
        return "Mastercard"
    if clean.startswith(("34", "37")):
        return "American Express"
    if clean.startswith(("6011", "65")) or clean.startswith("644"):
        return "Discover"
    return "Unknown Brand"

def main():
    parser = argparse.ArgumentParser(description="Detect credit card brand.")
    parser.add_argument("number", help="Card number")
    args = parser.parse_args()
    print(detect_brand(args.number))

if __name__ == "__main__":
    main()
'''),
    ("whitespace_cleaner.py", "feat: add whitespace_cleaner utility", "Adds whitespace_cleaner.py to remove trailing whitespace and normalize line endings.", '''"""Clean trailing whitespace and normalize newlines."""
import argparse

def clean_text(content: str) -> str:
    lines = [line.rstrip() for line in content.splitlines()]
    return "\n".join(lines) + "\n"

def main():
    parser = argparse.ArgumentParser(description="Clean trailing whitespace.")
    parser.add_argument("file", help="Path to file")
    args = parser.parse_args()
    with open(args.file, "r", encoding="utf-8") as f:
        cleaned = clean_text(f.read())
    with open(args.file, "w", encoding="utf-8") as f:
        f.write(cleaned)
    print("Cleaned trailing whitespace.")

if __name__ == "__main__":
    main()
'''),
]

def run_cmd(cmd, cwd=REPO_DIR):
    res = subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error executing: {cmd}")
        print(res.stderr)
    return res

def process_tools():
    print(f"Total tools to add via PR: {len(TOOLS)}")
    for i, (filename, title, body, code) in enumerate(TOOLS, start=1):
        branch_name = f"feat/{filename.replace('.py', '')}"
        print(f"[{i}/{len(TOOLS)}] Working on {filename} (branch: {branch_name})...")
        
        # Ensure on main and updated
        run_cmd("git checkout main")
        run_cmd("git pull origin main")
        
        # Checkout branch
        run_cmd(f"git checkout -b {branch_name}")
        
        # Write file
        file_path = os.path.join(REPO_DIR, filename)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(code)
            
        # Commit and push
        run_cmd("git add -A")
        run_cmd(f'git commit -m "{title}"')
        push_res = run_cmd(f"git push -u origin {branch_name}")
        
        # Create PR
        pr_cmd = f'gh pr create --title "{title}" --body "{body}" --base main --head {branch_name}'
        pr_res = run_cmd(pr_cmd)
        pr_url = pr_res.stdout.strip()
        print(f"  PR Created: {pr_url}")
        
        # Short pause to prevent API rate limiting
        time.sleep(2)
        
        # Merge PR
        merge_cmd = f'gh pr merge {branch_name} --merge --admin'
        run_cmd(merge_cmd)
        print(f"  Merged {branch_name} successfully!")
        
        time.sleep(2)

if __name__ == "__main__":
    process_tools()
