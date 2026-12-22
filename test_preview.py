import unittest
from build import ROOT, preview


class PreviewTest(unittest.TestCase):
    def test_snapshot(self):
        self.assertEqual((ROOT / "docs/index.html").read_text(), preview())

    def test_portfolio_metrics(self):
        import csv
        from decimal import Decimal

        with (ROOT / "demo_loans.csv").open(newline="") as source:
            rows = list(csv.DictReader(source))
        self.assertEqual(len(rows), 60)
        self.assertEqual(sum(int(r["loan_amount"]) for r in rows), 1226500)
        self.assertEqual({r["region"] for r in rows}, {"North", "East", "South", "West", "Central"})
        south = [r for r in rows if r["region"] == "South"]
        self.assertEqual(len(south), 12)
        self.assertEqual(round(sum(int(r["loan_amount"]) for r in south) * 100 / 1226500, 1), 24.3)
        flagged = [r for r in rows if Decimal(r["dti_ratio"]) > Decimal("0.50")]
        self.assertEqual(len(flagged), 15)
        self.assertEqual(sum(int(r["loan_amount"]) for r in flagged), 336000)
        self.assertEqual(sum(r["behavior_score"] == "High Risk" for r in flagged), 7)
