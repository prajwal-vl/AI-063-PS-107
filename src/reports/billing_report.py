"""CSV report generation for monthly resident billing."""

import csv
from pathlib import Path

from src.utils.money import money


BILL_COLUMNS = [
    "resident_id", "billing_month", "rent", "meals",
    "electricity", "addons", "total",
]


def write_billing_report(result, output_directory="outputs"):
    """Write resident-wise bills and a one-row monthly summary.

    Returns the two generated file paths.
    """
    output_dir = Path(output_directory)
    output_dir.mkdir(parents=True, exist_ok=True)
    month = result["billing_month"]

    detail_path = output_dir / f"billing_{month}.csv"
    summary_path = output_dir / f"billing_summary_{month}.csv"

    bills = result.get("bills", [])
    with detail_path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=BILL_COLUMNS)
        writer.writeheader()
        for bill in bills:
            writer.writerow({
                key: str(bill[key]) if key not in ("resident_id", "billing_month")
                else bill[key]
                for key in BILL_COLUMNS
            })

    totals = {
        "rent": money(sum((b["rent"] for b in bills), start=money(0))),
        "meals": money(sum((b["meals"] for b in bills), start=money(0))),
        "electricity": money(sum((b["electricity"] for b in bills), start=money(0))),
        "addons": money(sum((b["addons"] for b in bills), start=money(0))),
        "total_billed": money(sum((b["total"] for b in bills), start=money(0))),
        "unallocated_electricity": money(result["unallocated_electricity"]),
    }
    with summary_path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=["billing_month", *totals.keys()])
        writer.writeheader()
        writer.writerow({"billing_month": month, **{k: str(v) for k, v in totals.items()}})

    return detail_path, summary_path
