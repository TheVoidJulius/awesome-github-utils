"""Calculate future Unix timestamp milestones (e.g. 2,000,000,000s)."""
from datetime import datetime, timezone

MILESTONES = [1_700_000_000, 1_800_000_000, 1_900_000_000, 2_000_000_000, 2_147_483_647]

def main():
    print("Unix Epoch Milestones:")
    for m in MILESTONES:
        dt = datetime.fromtimestamp(m, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        print(f"  {m:,} -> {dt}")

if __name__ == "__main__":
    main()
