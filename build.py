"""Build the static preview exclusively from the public demonstration CSV."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def preview():
    with (ROOT / "demo_loans.csv").open() as f:
        records = list(csv.DictReader(f))
    loans = [[r['region'], r['behavior_score'], int(r['loan_amount']),
              int(r['monthly_income']), float(r['dti_ratio'])] for r in records]
    if len(loans) != 60 or sum(r[2] for r in loans) != 1226500:
        raise ValueError("Unexpected demo portfolio")
    if sum(r[2] for r in loans if r[4] > .50) != 336000:
        raise ValueError("Check the strict DTI threshold")
    data = json.dumps(loans).replace("<", r"\u003c")
    return (ROOT / "preview.html").read_text().replace("__LOANS__", data)


if __name__ == "__main__":
    (ROOT / "docs/index.html").write_text(preview())
