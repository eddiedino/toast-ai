from analytics import get_daily_summary


def print_report(summary):
    print("\n" + "=" * 55)
    print("               TOAST AI DAILY REPORT")
    print("=" * 55)

    print(f"\nDate: {summary['date']}")

    print("\nSALES")
    print("-" * 55)
    print(f"Total Sales:      ${summary['sales']:.2f}")
    print(f"Orders:           {summary['orders']}")
    print(f"Average Ticket:   ${summary['average_ticket']:.2f}")

    print("\nLABOR")
    print("-" * 55)
    print(f"Labor Cost:       ${summary['labor_cost']:.2f}")
    print(f"Labor %:          {summary['labor_percent']:.2f}%")

    print("\nPAYMENTS")
    print("-" * 55)
    print(f"Cash Sales:       ${summary['cash_sales']:.2f}")
    print(f"Card Sales:       ${summary['card_sales']:.2f}")

    print("\nOPERATIONS")
    print("-" * 55)

    if summary["busiest_hour"] is not None:
        hour = int(summary["busiest_hour"])

        if hour == 0:
            display_hour = "12 AM"
        elif hour < 12:
            display_hour = f"{hour} AM"
        elif hour == 12:
            display_hour = "12 PM"
        else:
            display_hour = f"{hour - 12} PM"

        print(f"Busiest Hour:     {display_hour}")

    print("\nTOP ITEMS")
    print("-" * 55)

    for i, (item, qty) in enumerate(summary["top_items"], start=1):
        print(f"{i}. {item} ({int(qty)})")

    print("\nAI INSIGHTS")
    print("-" * 55)

    for insight in summary["insights"]:
        print(insight)

    print("\n" + "=" * 55)


def main():
    business_date = input("Business Date (YYYY-MM-DD): ")

    summary = get_daily_summary(business_date)

    print_report(summary)


if __name__ == "__main__":
    main()