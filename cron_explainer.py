"""Provide readable explanations for 5-part cron schedules."""
import argparse

def describe_cron(expr: str) -> str:
    parts = expr.strip().split()
    if len(parts) != 5:
        return "Expected 5-part cron format (minute hour day-of-month month day-of-week)"
    m, h, dom, mon, dow = parts
    return f"Cron Schedule: Min={m}, Hour={h}, DayOfMonth={dom}, Month={mon}, DayOfWeek={dow}"

def main():
    parser = argparse.ArgumentParser(description="Explain standard cron expressions.")
    parser.add_argument("cron", help="Cron expression string")
    args = parser.parse_args()
    print(describe_cron(args.cron))

if __name__ == "__main__":
    main()
