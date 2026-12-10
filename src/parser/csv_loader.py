"""CSV input loader with blank-line and schema validation support."""

import csv
from pathlib import Path


class CSVLoader:
    FILE_SCHEMAS = {
        "properties.csv": ["property_id", "property_name", "address"],
        "residents.csv": [
            "resident_id", "resident_name", "property_id", "room_id",
            "bed_id", "room_type", "ac_type", "joining_date", "leaving_date",
        ],
        "events.csv": [
            "event_id", "resident_id", "event_type", "start_date",
            "end_date", "meal_plan", "amount", "description",
        ],
        "meter_readings.csv": [
            "reading_id", "property_id", "room_id", "reading_date",
            "previous_reading", "current_reading", "rate_per_unit",
        ],
    }

    def __init__(self, data_directory="data"):
        self.data_directory = Path(data_directory)

    def load_csv(self, filename):
        if filename not in self.FILE_SCHEMAS:
            raise ValueError(f"Unsupported CSV file: {filename}")

        file_path = self.data_directory / filename
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        if file_path.stat().st_size == 0:
            return []

        with file_path.open("r", newline="", encoding="utf-8-sig") as handle:
            reader = csv.reader(handle)
            headers = None
            for row in reader:
                if row and any(value.strip() for value in row):
                    headers = [value.strip() for value in row]
                    break

            if headers is None:
                return []

            if len(headers) != len(set(headers)):
                raise ValueError(f"{filename}: Duplicate column names")

            required = self.FILE_SCHEMAS[filename]
            missing = set(required) - set(headers)
            if missing:
                raise ValueError(
                    f"{filename}: Missing columns: {', '.join(sorted(missing))}"
                )

            records = []
            for row in reader:
                line_number = reader.line_num
                if not row or not any(value.strip() for value in row):
                    continue
                if len(row) != len(headers):
                    raise ValueError(
                        f"{filename}, line {line_number}: expected "
                        f"{len(headers)} values, got {len(row)}"
                    )
                records.append({
                    headers[index]: value.strip()
                    for index, value in enumerate(row)
                })
            return records

    def load_all(self):
        return {
            filename.removesuffix(".csv"): self.load_csv(filename)
            for filename in self.FILE_SCHEMAS
        }
