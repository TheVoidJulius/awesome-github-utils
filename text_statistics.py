"""Compute reading time and basic readability statistics."""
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
