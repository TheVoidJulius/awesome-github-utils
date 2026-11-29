"""Convert simple curl command line to Python requests snippet."""
import re
import argparse

def convert_curl(curl_cmd: str) -> str:
    url_match = re.search(r"curl\s+(?:-[A-Za-z]+\s+)*['"]?(https?://[^\s'"]+)", curl_cmd)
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
