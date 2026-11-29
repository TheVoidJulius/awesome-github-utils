"""Calculate the difference between two ISO dates."""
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
