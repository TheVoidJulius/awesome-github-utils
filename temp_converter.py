"""Convert temperatures between C, F, and K."""
import argparse

def c_to_f(c: float) -> float:
    return (c * 9/5) + 32

def f_to_c(f: float) -> float:
    return (f - 32) * 5/9

def c_to_k(c: float) -> float:
    return c + 273.15

def main():
    parser = argparse.ArgumentParser(description="Convert temperatures.")
    parser.add_argument("temp", type=float, help="Temperature value")
    parser.add_argument("--from-unit", choices=["c", "f", "k"], default="c")
    args = parser.parse_args()
    if args.from_unit == "c":
        print(f"Fahrenheit: {c_to_f(args.temp):.2f}°F")
        print(f"Kelvin: {c_to_k(args.temp):.2f}K")
    elif args.from_unit == "f":
        c = f_to_c(args.temp)
        print(f"Celsius: {c:.2f}°C")
        print(f"Kelvin: {c_to_k(c):.2f}K")

if __name__ == "__main__":
    main()
