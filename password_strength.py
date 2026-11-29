"""Calculate password entropy and score strength."""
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
