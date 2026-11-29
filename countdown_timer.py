"""CLI countdown timer."""
import time
import argparse

def countdown(seconds: int):
    for s in range(seconds, 0, -1):
        print(f"Remaining: {s}s ", end="", flush=True)
        time.sleep(1)
    print("
Time's up!")

def main():
    parser = argparse.ArgumentParser(description="CLI countdown timer.")
    parser.add_argument("seconds", type=int, help="Countdown duration in seconds")
    args = parser.parse_args()
    countdown(args.seconds)

if __name__ == "__main__":
    main()
