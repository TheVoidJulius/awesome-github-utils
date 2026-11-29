"""Convert Unix timestamps to human readable dates and vice-versa."""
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
