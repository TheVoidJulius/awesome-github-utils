"""Validate UUID strings and inspect version number."""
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
