# Financial Intelligence Suite
AI-assisted independent portfolio prototype | December 2026

A Python/SQLite accounting engine with a Streamlit interface, synthetic organization scenarios, payroll accruals, and cash forecasting. All figures are fictional. Never enter real client information.

## Run locally
Install Python 3.11 or newer. Open a terminal in this folder.

```sh
python -m venv .venv
```
Activate with `source .venv/bin/activate` on macOS/Linux or `.venv\Scripts\activate` on Windows Command Prompt. Then:
```sh
python -m pip install -r requirements.txt
python -m unittest -v
python -m streamlit run app.py
```
On Mac use `python3` initially if `python` is unavailable.

## Demonstration
Select one of three independent fictional ledgers: Maison Beauty Studio (owner-operated salon), Aurelia Retail Group (corporation), or Community Roots Foundation (nonprofit). Each has distinct opening entries, transaction categories, payroll defaults and forecast assumptions. Post a fictional Adobe expense, check the ledger and try the same reference again to demonstrate duplicate rejection. Review industry-specific metrics and payroll accruals. The nonprofit grant budget is illustrative and separate from the ledger.

## Architecture
- `engine.py`: SQLite schema, balanced posting, category suggestions, reporting, payroll and forecasts. Integer cents for accounting amounts.
- `app.py`: Streamlit interface.
- `test_engine.py`: six automated tests.
- `index.html`: static portfolio landing page, editable for GitHub Pages.

## Scope and limitations
Session-only in-memory database; refresh/restart may lose changes. No authentication, encryption, actual bank feed, CSV import, invoice matching, reconciliation, tax calculation, period closing, or corporate consolidation. Duplicate protection is reference-based only. Nonprofit scenario is a simplified ledger, not GAAP nonprofit reporting; grant tracker is separate from the ledger. Forecast assumes constant weekly cash flows. No real payroll or financial data. Engine tests passed; Streamlit interface was syntax-checked but not executed in the creation environment because Streamlit was unavailable. Run locally and verify before publishing or claiming functionality.

## Learn by modifying
1. Add a vendor rule to `classify` and a corresponding unit test.
2. Add a loan liability account and deposit category; test that revenue stays unchanged.
3. Add date filters to reporting and test period boundaries.
4. Build a CSV import preview with explicit approval and unique bank IDs.
5. Implement nonprofit net asset classes and restriction releases with accounting review.

## GitHub
Create a private empty repository named financial-intelligence-suite. In this folder run `git init`, `git add .`, `git commit -m "Initial AI-assisted financial prototype"`, `git branch -M main`, `git remote add origin YOUR_REPOSITORY_URL`, and `git push -u origin main`. Review all files before making public. Replace the placeholder repository link in index.html. Enable GitHub Pages from main/root after making the demo repository public if desired. The static page does not run Python; run Streamlit locally for the application. No deployment has been performed.

## Financial transformation starter (V3)
AI-assisted scaffold, synthetic data only. Read `case_studies/` for the problem, financial method, recommendation and next development task. `python run_case.py` runs the offline examples without third-party dependencies. `python -m unittest -v` verifies the engine and new workflow. `workflow.py` provides a CSV review queue and explicit approval function; it is not yet connected to the Streamlit UI. `models.py` contains editable financial formulas. See SECURITY.md for implemented versus proposed controls. No measured business savings are claimed.

## Your development roadmap
1. Explain and modify each classification rule; add tests.
2. Connect CSV review and approval to the UI, then implement invoice matching.
3. Add salon service data, corporate aging and nonprofit grant dimensions.
4. Measure processing time and accuracy against labeled synthetic data.
5. Implement and test security controls before considering any real records.

## Research direction

The suite explores transparent, local-first accounting automation combined with programmable financial decision support. Existing platforms already provide many of these capabilities. Planned optimization, risk models, ERP integration and security controls are not implemented or validated. The portfolio uses fictional data.
