"""Simple CLI stopwatch and interval timer."""
import time
import argparse

def run_stopwatch():
    print("Stopwatch started. Press Ctrl+C to stop.")
    start = time.time()
    try:
        while True:
            elapsed = time.time() - start
            print(f"Elapsed: {elapsed:.2f}s", end="", flush=True)
            time.sleep(0.05)
    except KeyboardInterrupt:
        print(f"
Stopped at: {time.time() - start:.2f}s")

def main():
    parser = argparse.ArgumentParser(description="CLI stopwatch.")
    parser.parse_args()
    run_stopwatch()

if __name__ == "__main__":
    main()
