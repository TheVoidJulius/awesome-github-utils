"""Format monetary amounts into currency strings."""
import argparse

SYMBOLS = {"USD": "$", "EUR": "€", "GBP": "£", "INR": "₹", "JPY": "¥"}

def format_currency(amount: float, curr: str = "USD") -> str:
    symbol = SYMBOLS.get(curr.upper(), curr + " ")
    return f"{symbol}{amount:,.2f}"

def main():
    parser = argparse.ArgumentParser(description="Format currency values.")
    parser.add_argument("amount", type=float, help="Numeric value")
    parser.add_argument("-c", "--currency", default="USD", help="Currency code (USD, EUR, GBP, INR, JPY)")
    args = parser.parse_args()
    print(format_currency(args.amount, args.currency))

if __name__ == "__main__":
    main()
