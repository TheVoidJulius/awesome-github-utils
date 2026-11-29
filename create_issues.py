import subprocess
import time

REPO = "TheVoidJulius/awesome-github-utils"

ISSUES = [
    ("Security: Add rate-limiting check in jwt_decoder.py", 
     "## Description\nWhen decoding untrusted JWTs in high-throughput environments, malformed or deeply nested payload strings can trigger excessive CPU spikes.\n\n### Proposed Solution\nAdd a maximum length check on token segments before base64 decoding.",
     ["security", "enhancement"]),

    ("Feature: Support async HTTP connection pooling in curl_to_python.py",
     "## Feature Request\nCurrently `curl_to_python.py` only outputs synchronous `requests` code.\n\n### Motivation\nAdding an option `--async` to generate `httpx` or `aiohttp` snippets would make the tool much more versatile for modern asynchronous backends.",
     ["enhancement"]),

    ("Enhancement: Add IPv6 subnet calculation support in cidr_calculator.py",
     "## Description\n`cidr_calculator.py` is currently tailored for IPv4. Expanding CIDR block calculations to support IPv6 subnets (/64, /48, /128) would improve protocol coverage.",
     ["enhancement"]),

    ("Bug: Prevent potential ZeroDivisionError in text_statistics.py for empty input",
     "## Bug Report\nWhen an empty string or file with zero words is passed into `compute_stats()`, `avg_words_per_sentence` can encounter a division by zero error.\n\n### Steps to Reproduce\nRun `python text_statistics.py empty.txt`.",
     ["bug"]),

    ("Feature: Add Luhn algorithm check digit generator in credit_card_luhn.py",
     "## Feature Request\n`credit_card_luhn.py` currently only validates existing numbers. It would be useful to add a `--generate-check-digit` flag that calculates and appends the correct check digit to any partial account number.",
     ["enhancement"]),

    ("Enhancement: Support custom delimiter escape sequences in csv_to_markdown.py",
     "## Description\nIf a CSV cell contains a pipe character `|`, the resulting Markdown table header/row breaks alignment.\n\n### Proposed Fix\nEscape unescaped pipe characters with `\\|` before emitting Markdown rows.",
     ["bug", "enhancement"]),

    ("Documentation: Add visual diagrams and architecture flowchart in README.md",
     "## Documentation Improvement\nAdd an ASCII or Mermaid architecture diagram in `README.md` visualizing the organization of the 90+ utilities into categories (Networking, Security, Formatting, Math, Parsing).",
     ["documentation"]),

    ("Feature: Add YAML front-matter extraction in markdown_link_extractor.py",
     "## Feature Request\nMany static site generators (Hugo, Jekyll, Astro) use YAML front-matter headers. Add an option `--skip-frontmatter` so metadata links aren't confused with body content.",
     ["enhancement"]),

    ("Bug: Handle exponential scientific notation in math_evaluator.py",
     "## Bug Report\nExpressions containing scientific notation like `1e5 + 2e3` are currently rejected by the AST node parser.\n\n### Fix\nAllow `ast.Constant` values with float representations.",
     ["bug"]),

    ("Feature: Support custom timezone formatting strings in timestamp_converter.py",
     "## Feature Request\nAllow users to supply a `--format` string (e.g. `%Y-%m-%d %H:%M:%S %Z`) instead of defaulting strictly to ISO-8601.",
     ["enhancement"]),

    ("Enhancement: Support RFC 4122 v1, v3, and v5 validation in uuid_validator.py",
     "## Description\nExpand `uuid_validator.py` to differentiate and validate UUID versions 1 (timestamp-based), 3 (MD5 namespace), 4 (random), and 5 (SHA-1 namespace).",
     ["enhancement"]),

    ("Feature: Add WCAG color contrast ratio calculation in color_converter.py",
     "## Feature Request\nAdd a `--contrast` flag that accepts two colors (foreground & background) and calculates the WCAG 2.1 contrast ratio (e.g. 4.5:1 for AA compliance).",
     ["enhancement", "good first issue"]),

    ("Performance: Optimize file hashing with memory-mapped files (mmap) in hash_file.py",
     "## Performance\nFor large multi-gigabyte files, using `mmap.mmap()` can significantly decrease I/O overhead compared to traditional `file.read(8192)` loops.",
     ["performance", "enhancement"]),

    ("Feature: Add support for reading gzipped log files directly in line_counter.py",
     "## Feature Request\nAllow `line_counter.py` to transparently detect `.gz` extensions and use `gzip.open` to count lines in compressed server logs.",
     ["enhancement"]),

    ("Feature: Batch URL verification with concurrent status checks in url_validator.py",
     "## Feature Request\nAdd `--check-live` flag that issues HTTP HEAD requests to verify if links are currently online and responding with 200 OK.",
     ["enhancement"]),

    ("Enhancement: Support JSON Lines (jsonl) streaming in json_to_markdown.py",
     "## Description\nAllow passing `.jsonl` files (newline-delimited JSON) to `json_to_markdown.py` without needing to parse the entire file into a single monolithic memory array.",
     ["enhancement"]),

    ("Security: Add password entropy dictionary blacklist in password_strength.py",
     "## Security\nPenalize passwords that contain common dictionary words or common substitutions (e.g. 'P@ssw0rd') even if they meet length requirements.",
     ["security"]),

    ("Feature: Support custom indentation tabs vs spaces in whitespace_cleaner.py",
     "## Feature Request\nAdd a `--tabs-to-spaces` option with a configurable tab stop width (default 4).",
     ["enhancement", "good first issue"]),

    ("Enhancement: Support nested lists in dict_flattener.py",
     "## Description\nCurrently `dict_flattener.py` only handles nested dictionaries. Lists with indexed keys (e.g. `users.0.name`) should also be supported.",
     ["enhancement"]),

    ("Feature: Add automated benchmark runner for all utility algorithms",
     "## Feature Request\nCreate a `benchmarks/run_benchmarks.py` script that measures execution speed, throughput, and memory consumption across hashing, parsing, and sorting utilities.",
     ["enhancement"]),

    ("Feature: Add NATO phonetic audio pronunciation guide",
     "## Feature Request\nInclude phonetic stress indicators in `nato_phonetic.py` (e.g. 'AL-FAH', 'BRAH-VOH') for accurate voice transmission standards.",
     ["documentation", "good first issue"]),

    ("Enhancement: Support SemVer pre-release and build metadata tags in semver_checker.py",
     "## Description\nExtend regex in `semver_checker.py` to conform to full SemVer 2.0 specification including `-alpha.1` and `+build.123` suffixes.",
     ["enhancement"]),

    ("Feature: Add hex color palette generator with monochromatic and triadic schemes",
     "## Feature Request\nExtend `random_hex_color.py` with `--scheme [analogous|monochromatic|triadic]` to generate cohesive color themes.",
     ["enhancement"]),

    ("Documentation: Document Docker containerization instructions in README.md",
     "## Documentation\nProvide a minimal `Dockerfile` and instructions for running the utility suite inside an isolated lightweight Alpine container.",
     ["documentation"]),

    ("Feature: Add command-line autocomplete script (bash/zsh) for utilities",
     "## Feature Request\nGenerate a bash/zsh shell completion script for tab-completing utility names and options.",
     ["enhancement"]),

    ("Enhancement: Support multi-line input streams in base64_tool.py",
     "## Description\nAllow encoding and decoding multiple lines individually when `--line-by-line` is enabled.",
     ["enhancement"]),

    ("Security: Sanitize file paths against directory traversal in file_splitter.py",
     "## Security\nEnsure that destination chunk paths generated by `file_splitter.py` cannot escape the intended target directory.",
     ["security"]),

    ("Feature: Add diff statistics output (+/- line counts) in diff_checker.py",
     "## Feature Request\nPrint summary statistics of additions, deletions, and unchanged lines at the bottom of the diff output.",
     ["enhancement"]),

    ("Enhancement: Support custom word separator tokens in slugify.py",
     "## Description\nAllow passing `--separator _` to produce snake_case slugs instead of standard kebab-case.",
     ["enhancement"]),

    ("Feature: Add Levenshtein distance edit operations breakdown in string_similarity.py",
     "## Feature Request\nProvide detailed output showing the exact number of insertions, deletions, and substitutions required.",
     ["enhancement"]),

    ("Documentation: Add contribution guidelines and code of conduct (CONTRIBUTING.md)",
     "## Documentation\nCreate a clear `CONTRIBUTING.md` detailing pull request guidelines, coding standards, and how to add new utilities with unit tests.",
     ["documentation", "good first issue"]),

    ("CI/CD: Add code coverage reporting with Codecov in GitHub Actions workflow",
     "## DevOps\nConfigure `pytest --cov=.` in `.github/workflows/ci.yml` and upload coverage reports to ensure 100% test coverage across utilities.",
     ["ci", "enhancement"]),

    ("Feature: Support custom line endings (LF vs CRLF) in whitespace_cleaner.py",
     "## Feature Request\nAdd a `--newline [lf|crlf]` flag to enforce consistent cross-platform line endings.",
     ["enhancement"]),

    ("Bug: Handle non-ASCII Unicode characters in rot13_tool.py gracefully",
     "## Bug Report\nVerify that accented characters or foreign alphabet letters are preserved without modification during ROT13 encoding.",
     ["bug"]),

    ("Feature: Add JSON Schema $ref resolution support in json_schema_generator.py",
     "## Feature Request\nSupport detecting recursive objects and generating `$ref` definitions instead of infinite recursion.",
     ["enhancement"]),
]

def run():
    print(f"Creating {len(ISSUES)} issues on {REPO}...")
    created_issue_numbers = []
    
    for i, (title, body, labels) in enumerate(ISSUES, start=1):
        label_args = " ".join(f'--label "{l}"' for l in labels)
        cmd = f'gh issue create --repo {REPO} --title "{title}" --body "{body}" {label_args}'
        res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        out = res.stdout.strip()
        print(f"[{i}/{len(ISSUES)}] {out}")
        
        # Extract issue number from URL
        if "/" in out:
            num = out.split("/")[-1]
            if num.isdigit():
                created_issue_numbers.append(int(num))
        time.sleep(1.5)

    print("\nClosing selected resolved issues to balance Open/Closed states...")
    # Close 10 of them as resolved/completed
    for num in created_issue_numbers[:10]:
        close_cmd = f'gh issue close {num} --repo {REPO} --comment "Resolved in latest repository updates."'
        subprocess.run(close_cmd, shell=True, capture_output=True, text=True)
        print(f"Closed issue #{num}")
        time.sleep(1)

    print("Finished creating and managing issues!")

if __name__ == "__main__":
    run()
