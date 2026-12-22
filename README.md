# Vision Bank | Loan portfolio review

Which regions account for the most lending, and how does their average debt-to-income ratio compare? Explore loan volume, compare regions and inspect the records behind a filtered total.

The app starts with [60 fictional records](demo_loans.csv) when no database settings are present. The risk labels are example categories. They do not estimate default probabilities.

[**Explore the interactive dashboard**](https://raskolnikov10884498.github.io/vision-bank-dashboard/) · [View the source data](demo_loans.csv) · [Inspect the Streamlit app](app.py)

[![Vision Bank portfolio overview with regional concentration and debt burden](overview.png)](https://raskolnikov10884498.github.io/vision-bank-dashboard/)

[Automated checks](https://github.com/RASKOLNIKOV10884498/vision-bank-dashboard/actions/workflows/quality.yml) · [Reproduce the browser checks](.github/browser/README.md)

## What to investigate

The 60 fictional loans total **GHS 1,226,500**. South has the largest share at **24.3%**. Select its bar to see the region’s 12 records and compare their average debt-to-income ratio with the overall 36.8%.

At the illustrative 50% debt-to-income threshold, 15 loans account for GHS 336,000. Only seven also carry the High Risk label. The two measures capture different groups. Review the overlap before choosing which records to investigate. Neither measure establishes repayment performance.

The preview runs entirely in the browser. It includes region and label filters, a threshold slider, a loan register and CSV export. It only reads the sample embedded by `python3 build.py`. Run `python3 -m unittest test_preview` to verify the committed snapshot. The separate Streamlit app also supports PostgreSQL.

## Run locally

Use Python 3.12. From a terminal on macOS or Linux, run

```bash
git clone https://github.com/RASKOLNIKOV10884498/vision-bank-dashboard.git
cd vision-bank-dashboard
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Optional PostgreSQL connection

For a local database, put the following keys in `.streamlit/secrets.toml`. Replace the example values locally. Keep credentials out of Git. For hosted Streamlit, enter the same fields in app secrets.

```toml
DB_HOST = "localhost"
DB_PORT = 5432
DB_NAME = "portfolio"
DB_USER = "portfolio_reader"
DB_PASS = "replace-locally"
```

The reader needs SELECT access to `cleaned_loans`. Use one row per loan, text columns `region` and `behavior_score`, GHS amounts `loan_amount` and `monthly_income`, and `dti_ratio` as a fraction. The app counts rows carrying the exact label `High Risk`. Configured database errors stop the app so the sample cannot silently replace live results.
