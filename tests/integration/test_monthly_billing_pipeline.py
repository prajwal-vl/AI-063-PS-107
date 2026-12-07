from decimal import Decimal
from pathlib import Path

from src.parser.csv_loader import CSVLoader
from src.reports.billing_report import write_billing_report
from src.services.monthly_billing import build_monthly_bills


def test_sample_csv_monthly_billing_and_reports(tmp_path):
    project_root = Path(__file__).resolve().parents[2]
    data = CSVLoader(project_root / "data").load_all()

    result = build_monthly_bills(data, 2026, 1)
    bills = {bill["resident_id"]: bill for bill in result["bills"]}

    assert len(bills) == 3
    assert bills["R001"]["rent"] == Decimal("12000.00")
    assert bills["R001"]["meals"] == Decimal("4500.00")
    assert bills["R001"]["electricity"] == Decimal("600.00")
    assert bills["R001"]["total"] == Decimal("17100.00")

    assert bills["R002"]["meals"] == Decimal("6000.00")
    assert bills["R002"]["total"] == Decimal("18600.00")

    assert bills["R003"]["rent"] == Decimal("7677.42")
    assert bills["R003"]["meals"] == Decimal("2467.74")
    assert bills["R003"]["electricity"] == Decimal("526.45")
    assert bills["R003"]["total"] == Decimal("10671.61")

    assert result["unallocated_electricity"] == Decimal("433.55")

    detail_path, summary_path = write_billing_report(result, tmp_path)
    assert detail_path.exists()
    assert summary_path.exists()
    assert len(detail_path.read_text(encoding="utf-8-sig").splitlines()) == 4
    assert "46371.61" in summary_path.read_text(encoding="utf-8-sig")
