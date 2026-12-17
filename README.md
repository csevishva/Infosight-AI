# Infosight AI

![Python](https://img.shields.io/badge/Python-3.13-3776AB) ![FastAPI](https://img.shields.io/badge/API-FastAPI-009688) ![scikit-learn](https://img.shields.io/badge/ML-scikit--learn-F7931E) ![JavaScript](https://img.shields.io/badge/JavaScript-ES6%2B-F7DF1E) ![Excel](https://img.shields.io/badge/Excel-XlsxWriter-217346) ![PostgreSQL](https://img.shields.io/badge/SQL-PostgreSQL-4169E1)

**Should a fall in operating margin trigger broad cost reductions?** Infosight AI combines five years of public Infosys results, an offline dashboard and a business analyst decision memo to investigate that question.

Independent portfolio case study by [Vishva S](#author) using publicly available data. No affiliation with or endorsement by Infosys. The analysis covers periods ending through **31 March 2026**. FY27 is a historical forecasting exercise.

[Dashboard file](Infosight.html) · [Excel workbook](Infosight.xlsx) · [Decision memo and UAT](BA-case.md) · [Source register](quarters.csv)

## Business problem and objectives

Revenue grew faster than operating profit in FY26. Finance needs to separate exceptional charges from recurring costs. Delivery needs to understand whether lower utilization signals spare capacity. Sales needs to decide whether a higher European revenue share warrants investment.

The review connects each question to a measurable indicator, a filing and a proposed follow-up. Start by downloading the repository and opening **Infosight.html** in Edge or Chrome. The dashboard runs offline. Filing links require internet access.

## Dashboard walkthrough

| Module | What to investigate |
| --- | --- |
| Overview | Choose a quarter and review headline performance. |
| Financials | Compare revenue, profit and margin across periods. |
| Industries | Identify the largest contributors to revenue mix. |
| Geography | Compare regional shares with the previous year. |
| Workforce | Review headcount, attrition and utilization together. |
| Clients | Compare active clients and top-ten concentration. |
| Peer comparison | Compare FY26 revenue with TCS, HCLTech and Wipro. |
| Forecast | Compare two FY27 scenarios and inspect historical errors. |
| Ask Infosight | Try “net profit” or “top sector” for a fixed-period lookup. |
| Action plan | Review the margin reconciliation and proposed decisions. |
| Scenario lab | Change growth, cost and workforce assumptions. |
| Reports & data | Check annual totals, export CSV, print the action plan or open filings. |

**Try a sensitivity test.** Set revenue growth to 5% in Scenario lab and leave cost growth at zero. FY26 operating profit moves from ₹36,254 crore to ₹45,186.5 crore before rounding. Holding costs fixed isolates the revenue effect. Workforce sliders change the displayed rates independently.

## System architecture

```mermaid
flowchart LR
  Q[quarters.csv] --> B[Python build]
  P[peers.json] --> B
  T[template.html] --> B
  B --> H[Offline HTML dashboard]
  B --> X[Excel workbook]
  Q --> A[Optional FastAPI service]
  P --> A
  H --> A
  Q --> S[Optional PostgreSQL analysis]
  Q --> D[Manual Power BI import]
```

The build uses pandas and NumPy for calculations, scikit-learn for regression and text scoring, and XlsxWriter for Excel. HTML, CSS and JavaScript render the embedded snapshot locally. FastAPI and Uvicorn serve the same HTML and expose read-only JSON endpoints.

## Application workflow

```mermaid
flowchart TD
  A[Open dashboard] --> B[Select a quarter]
  B --> C[Review financial and operating indicators]
  C --> D[Check the source filing]
  D --> E[Compare forecast errors]
  D --> F[Stress test assumptions]
  E --> G[Review recommendations]
  F --> G
  G --> H[Print memo or export quarterly data]
```

## Data and official sources

[quarters.csv](quarters.csv) contains 20 consecutive quarters from FY22 Q1 through FY26 Q4. Each row links to its [Infosys quarterly fact sheet](https://www.infosys.com/investors/reports-filings/quarterly-results.html). Use the current three-month column in each filing. The [FY26 Q4 fact sheet](https://www.infosys.com/investors/reports-filings/quarterly-results/2025-2026/q4/documents/fact-sheet.pdf) includes the labour provision reconciliation on page 6. [peers.json](peers.json) records four companies’ FY26 revenue and source URLs. Differences in reporting scope limit the comparison to scale.

| KPI | Definition |
| --- | --- |
| Revenue, operating profit and net profit | Quarterly ₹ crore. Net profit is after minority interests. Sum four quarters for annual values. |
| Operating margin | 100 × operating profit / revenue. Use annual sums for annual margin. |
| Operating costs | Revenue less operating profit. |
| Year-over-year growth | 100 × (current / prior-year value − 1). Compare rates in percentage points. |
| Employees and active clients | Period snapshots. Use the closing count. |
| Attrition and utilization | Trailing 12-month voluntary IT services attrition and utilization excluding trainees. |
| Revenue mix | Top-ten client share, eight industries and four regions. Industry and regional shares use USD revenue and may round away from 100%. |

Quarterly rounding can produce small annual differences. FY22 quarterly net profit totals ₹22,111 crore versus ₹22,110 crore in the annual disclosure. Use annual filings for statutory reporting.

## Machine learning and revenue forecasting

**Ask Infosight** uses TF-IDF and cosine similarity across 12 topic descriptions. The build embeds word scores. Browser logic combines them with phrase rules to select predefined answers about FY26 Q4 or direct the reader to another module. It cannot answer arbitrary dates or establish causality.

**Revenue forecast.** A linear regression fits quarterly revenue against the quarter index. Starting with eight observations, the backtest adds one actual quarter after each prediction. Across 12 one-quarter tests, the previous-quarter baseline had lower mean absolute error (MAE).

| Method | MAE (₹ crore) | FY27 Q1 | Q2 | Q3 | Q4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Last observed revenue | 1,065 | 46,402 | 46,402 | 46,402 | 46,402 |
| Linear trend | 1,631 | 46,766 | 47,583 | 48,400 | 49,217 |

Use the baseline for planning and the trend for sensitivity analysis. The 90th percentile absolute trend error of ₹2,569 crore describes past one-step errors. It provides no coverage guarantee for future quarters.

## Recommendations and BA documentation

- **Finance** — Adding the disclosed ₹1,289 crore provision back to FY26 operating profit gives ₹37,543 crore. Margin rises from 20.3% reported to 21.0% adjusted. Reconcile the remaining gap before cutting costs.
- **Delivery** — Q4 utilization fell from 84.9% to 83.0% year over year. Review bench duration, skills and project starts before piloting redeployment in one team.
- **Sales** — Europe’s Q4 share rose 1.4 percentage points. Check conversion rates and acquisition costs before increasing spend.

[BA-case.md](BA-case.md) includes stakeholder responsibilities, business and functional requirements, gap analysis, user stories, acceptance tests and SWOT. [PowerBI.md](PowerBI.md) provides a manual build guide and DAX measures.

## Repository structure

```text
Infosight-AI/
├── Infosight.html       Offline dashboard
├── Infosight.xlsx       Quarterly formulas and annual chart
├── quarters.csv         Financial and operating observations
├── peers.json           Peer revenue and sources
├── template.html        Dashboard source
├── build.py             Validation and artifact generation
├── requirements.txt     Python dependencies
├── api.py               FastAPI routes
├── analysis.sql         PostgreSQL table, view and comparisons
├── test_logic.cjs       Node.js checks
├── test_ui.py           Playwright browser checks
├── BA-case.md           Business analysis and UAT
├── PowerBI.md           Power BI instructions
├── .gitignore
└── README.md
```

## Installation and local execution on Windows

For development, use Git, Python 3.13 and PowerShell. Run all project commands from the repository root.

```powershell
git clone https://github.com/csevishva/Infosight-AI.git
cd Infosight-AI
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn api:app --host 127.0.0.1 --port 8010
```

Open the [dashboard](http://127.0.0.1:8010/) or [interactive API docs](http://127.0.0.1:8010/docs). Stop the server with Ctrl+C.

## Read-only API

| GET path | Response |
| --- | --- |
| `/` | Dashboard HTML |
| `/quarters` | All observations. Append `?fy=2026` for four quarters. |
| `/annual/2026` | Fiscal year, revenue, operating profit, net profit and margin percentage |
| `/peers` | Company, revenue in crore and source URL |

Use four-digit fiscal years from 2022 through 2026. Unsupported years return 404 and malformed integer inputs return 422.

## Testing and rebuilding

Use Node.js 20+ for the mock DOM suite. Install Playwright and Chromium for browser navigation, mobile layout, period selection, scenario controls and CSV download checks.

```powershell
node test_logic.cjs
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pip install playwright
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe test_ui.py
```

To regenerate both outputs after editing the template or data, close Excel and run `.\.venv\Scripts\python.exe build.py`. This overwrites the HTML and workbook. The build checks period order, missing values, mix totals and FY26 financial totals. Rerun both test suites after rebuilding.

For optional SQL analysis, run `psql -v ON_ERROR_STOP=1 -d YOUR_EMPTY_DATABASE -f analysis.sql` once against an empty PostgreSQL database from the project root.

## Limitations and future improvements

The build assumes exactly 20 quarters. Commentary, model horizons and tests depend on this snapshot. Public disclosures cannot explain project staffing decisions. Power BI users must construct the report manually.

Future work could parameterize the reporting window, automate filing reconciliation and evaluate multiple forecast horizons when more observations become available.

## Author

**Vishva S** · [GitHub](https://github.com/csevishva) · [LinkedIn](https://www.linkedin.com/in/vishva-s-2b2666264) · [Portfolio](https://developer-os-portfolio.vercel.app/)
