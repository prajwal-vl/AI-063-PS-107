"""Application entry point for the PS-107 PG billing project."""

import argparse
from datetime import date
from pathlib import Path

from src.parser.csv_loader import CSVLoader
from src.services.monthly_billing import build_monthly_bills
from src.reports.billing_report import write_billing_report


def _default_billing_month(data):
    """Use the latest meter-reading month as the sample-data default."""
    dates = [
        date.fromisoformat(row["reading_date"])
        for row in data.get("meter_readings", [])
        if row.get("reading_date")
    ]
    if dates:
        latest = max(dates)
        return latest.year, latest.month
    today = date.today()
    return today.year, today.month


def main():
    parser = argparse.ArgumentParser(description="Co-living PG monthly billing")
    parser.add_argument("--year", type=int, help="Billing year, e.g. 2026")
    parser.add_argument("--month", type=int, help="Billing month, 1-12")
    args = parser.parse_args()

    project_dir = Path(__file__).resolve().parent
    loader = CSVLoader(project_dir / "data")

    print("=" * 58)
    print("CO-LIVING PG MANAGEMENT SYSTEM - PS-107")
    print("=" * 58)

    try:
        data = loader.load_all()
        print("\nCSV DATA LOADING SUMMARY")
        for name, records in data.items():
            print(f"{name.replace('_', ' ').title()}: {len(records)} records")

        default_year, default_month = _default_billing_month(data)
        year = args.year if args.year is not None else default_year
        month = args.month if args.month is not None else default_month
        if not 1 <= month <= 12:
            raise ValueError("Month must be between 1 and 12")

        result = build_monthly_bills(data, year, month)
        detail_path, summary_path = write_billing_report(
            result, project_dir / "outputs"
        )

        print(f"\nMONTHLY BILLING: {result['billing_month']}")
        print("-" * 40)
        for bill in result["bills"]:
            print(
                f"{bill['resident_id']}: "
                f"Rent={bill['rent']} | Meals={bill['meals']} | "
                f"Electricity={bill['electricity']} | "
                f"Add-ons={bill['addons']} | Total={bill['total']}"
            )
        print(f"\nUnallocated electricity: {result['unallocated_electricity']}")
        print(f"Billing report saved: {detail_path}")
        print(f"Summary report saved: {summary_path}")

    except (FileNotFoundError, ValueError, KeyError, TypeError, OSError) as error:
        print(f"\nERROR: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
