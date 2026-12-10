
import csv
import tempfile
import unittest

from pathlib import Path

from src.parser.csv_loader import CSVLoader


class TestCSVLoader(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_dir = Path(self.temp_dir.name)
        self.loader = CSVLoader(self.data_dir)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_empty_csv(self):
        (self.data_dir / "properties.csv").write_text(
            "", encoding="utf-8"
        )

        result = self.loader.load_csv("properties.csv")

        self.assertEqual(result, [])

    def test_valid_csv(self):
        file_path = self.data_dir / "properties.csv"

        with file_path.open(
            "w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=CSVLoader.FILE_SCHEMAS[
                    "properties.csv"
                ]
            )
            writer.writeheader()
            writer.writerow({
                "property_id": "P001",
                "property_name": "Sunshine PG",
                "address": "Bangalore"
            })

        result = self.loader.load_csv("properties.csv")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["property_id"], "P001")

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            self.loader.load_csv("properties.csv")

    def test_invalid_headers(self):
        file_path = self.data_dir / "properties.csv"
        file_path.write_text(
            "wrong_id,wrong_name\nP001,Test\n",
            encoding="utf-8"
        )

        with self.assertRaises(ValueError):
            self.loader.load_csv("properties.csv")


if __name__ == "__main__":
    unittest.main()
