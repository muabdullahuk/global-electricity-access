"""Check the public aggregate files without opening source records."""
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree


class Report(unittest.TestCase):
    def test_aggregate_consistency(self):
        root = Path(__file__).parent
        report = json.loads((root / "results.json").read_text())
        self.assertTrue(ElementTree.parse(root / "figure.svg").getroot().tag.endswith("}svg"))
        details = json.loads((root / "diagnostics.json").read_text())
        for endpoint in ("first", "last"):
            row = details[str(report[endpoint])]
            self.assertEqual(row["n"], report["paired"])
            self.assertEqual(row["median"], report[endpoint + "_median_pp"])
        for row in details.values():
            self.assertTrue(0 < row["n"] <= report["paired"])
            self.assertTrue(-100 <= row["median"] <= 100)
