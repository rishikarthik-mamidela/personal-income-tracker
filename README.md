# SpendWise – Personal Income & Expense Tracker

A local single-user Streamlit application. Enter genuine transactions manually; no bank integration, sample records, Flask, FastAPI, custom REST endpoints, or external web services. Streamlit itself runs a local web server and uses its internal browser/server communication.

## Run on Windows (VS Code terminal)
Use Python 3.11 or 3.12. Open this folder (the one containing app.py).

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py --server.port 8501
```
Open http://127.0.0.1:8501. Press Ctrl+C to stop. Internet is needed for initial package installation; the app itself needs no external service.

## Try it
1. Add income of ₹30,000 with category Salary.
2. Add expense of ₹1,200 with category Food, using the same date/month.
3. Check that savings equal ₹28,800. Edit Food to ₹1,500; savings should be ₹28,500.
4. Select the month, inspect charts, download CSV, then test deletion.
5. Stop and restart the application; your transactions should remain. These are practice inputs, not claims about your actual finances.

## Files
- app.py: UI, forms, dashboard, month filtering, edit/delete controls.
- database.py: SQLite schema, validation, CRUD, totals and CSV generation.
- test_database.py: automated tests using a temporary database.
- .streamlit/config.toml: local-only server and disabled usage telemetry.
- tracker.db: created automatically; do not commit to GitHub.

## Architecture
Streamlit widgets -> Python functions -> SQLite database -> Python summaries -> Streamlit charts and CSV.

## Test
` .venv\Scripts\python.exe -m unittest -v ` (remove the surrounding spaces if copying). Five logic/database tests passed in the development environment; app.py also passed syntax checking. Streamlit was unavailable and could not be installed there, so browser runtime remains unverified. Test locally using the checklist above.

## Limits
Local single-user design, no authentication or bank integration. Do not expose the server publicly. Back up tracker.db with the app stopped. All stored monetary amounts are integer paise; dashboard display converts to rupees. CSV user text that looks like a spreadsheet formula is prefixed with an apostrophe.
