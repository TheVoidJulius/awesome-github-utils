"""Convert meteorological speed and pressure units."""
import argparse

def kmh_to_mph(v: float) -> float:
    return v * 0.621371

def hpa_to_psi(v: float) -> float:
    return v * 0.0145038

def main():
    parser = argparse.ArgumentParser(description="Convert meteorological units.")
    parser.add_argument("value", type=float, help="Numeric value")
    parser.add_argument("--unit", choices=["kmh", "hpa"], default="kmh")
    args = parser.parse_args()
    if args.unit == "kmh":
        print(f"{args.value} km/h = {kmh_to_mph(args.value):.2f} mph")
    else:
        print(f"{args.value} hPa = {hpa_to_psi(args.value):.2f} psi")

if __name__ == "__main__":
    main()
