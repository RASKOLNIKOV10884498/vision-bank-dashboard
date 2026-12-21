# Vision Bank | Loan portfolio review

Which regions account for the most lending, and how does their average debt-to-income ratio compare? Explore loan volume, compare regions and inspect the records behind a filtered total.

The app starts with [60 fictional records](demo_loans.csv) when no database settings are present. The risk labels are example categories. They do not estimate default probabilities.

<img width="1414" height="809" alt="Screenshot 2026-08-25 at 6 05 56 AM" src="https://github.com/user-attachments/assets/78a1de6d-2825-4a7a-93b0-c0e039a27d18" />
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
