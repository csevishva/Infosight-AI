# Business analysis case | Quarterly performance review

## Executive decision

Approve a one-quarter staffing diagnostic before any broad cost intervention. FY26 INR revenue grew 9.6% while operating profit increased about 5.3%. The reported margin decline of 0.8 percentage points narrows to 0.1 after the disclosed labour adjustment. Lower utilization merits investigation, but the public data cannot establish why it changed. Finance should validate the bridge and delivery should review skills demand. Do not convert the quarterly utilization change into a financial loss without billing evidence.

## BRD and stakeholder map

This is a simulated internal review. Roles and process assumptions below are hypothetical. No interviews or approvals are claimed.

|Stakeholder|Question|Decision right|Proposed evidence|
|---|---|---|---|
|Finance lead|Is the margin change recurring?|Approve margin bridge|Reported and adjusted accounts|
|Delivery lead|Can staff be reassigned?|Select a pilot team|Bench tenure, skills and demand dates|
|Sales lead|Should Europe receive more budget?|Approve a sales experiment|Currency-neutral growth, pipeline and conversion|
|BA|Can each figure be reproduced?|Reject incomplete inputs|Period, unit, definition and filing|
|Executive sponsor|Should the pilot expand?|Continue or stop|Utilization, delivery quality and costs|

Scope covers 20 consolidated quarters, four peers including Infosys for FY26, one annual sensitivity model and evidence-based recommendations. Exclude individual employee decisions, private client details and investment advice. Success means all quarter sources traceable, FY26 totals reconciled and every modeled figure identified. No production impact is claimed.

## Process and gap analysis

AS-IS assumption: Analyst downloads separate reports → manually aligns rows → prepares slides → reviewer requests sources → analyst rechecks calculations.

TO-BE proposal: Analyst maps named metrics → build validates periods and shares → a failed check returns to extraction → finance reviews totals → decision owner evaluates scenario → BA records decision and next review date.

|Gap|Control|Owner|
|---|---|---|
|Segment order changes|Map by name and check prior-period comparatives|BA|
|Quarter and annual figures mixed|Keep three-month facts and document rounding|Finance|
|Reported and adjusted performance conflated|Display provision bridge separately|Finance|
|No private utilization drivers|Request aggregate project evidence before action|Delivery|

## FRD, user stories, traceability and UAT

Execute each test after opening the HTML. These are expected outcomes for stakeholder review. Sign-off is pending.

|ID|As a stakeholder I need|Functional requirement and test|Expected outcome|
|---|---|---|---|
|R1|Finance needs reliable totals|Reports → read FY26|Revenue 178650, operating 36254, net 29440|
|R2|BA needs provenance|Open FY22 Q1 source|Official Q1 FY22 fact sheet opens online|
|R3|Sales needs comparable shares|Geography → FY26 Q4 → Europe|32.6%, prior 31.2%, +1.4 pp|
|R4|Delivery needs a staffing trend|Workforce → FY26 Q4|83% utilization, 12.6% attrition|
|R5|Sponsor needs what-if testing|Set growth 5%, then reset|Profit rounds to 45187 then 36254|
|R6|Finance needs a benchmark|Forecast → compare MAE|Baseline 1065 vs trend 1631 crore|
|R7|BA needs missing data handled|Overview → FY22 Q1|No prior year displayed|
|R8|BA needs reusable evidence|Export CSV and reopen|20 rows, one per quarter plus headers|
|R9|Sponsor wants quick lookup|Ask “net profit” then “unknown”|8501 then topic guidance|
|R10|Sales needs concentration data|Clients → FY26 Q4|1965 active, 20.2% top ten share|

Nonfunctional acceptance requires offline operation except source links, readable printouts, no credentials, and no personal data. Record actual outcome, tester, date and defect reference for each run. Block sign-off for incorrect units or broken source mapping.

## SWOT and next review

- Strength: FY26 revenue and net profit rose year over year.
- Weakness: Q4 utilization declined despite a higher closing employee count.
- Opportunity: Europe gained revenue share. Test pipeline conversion before reallocating budget.
- Threat: North America still accounts for 55.7% of quarterly revenue, exposing results to regional demand changes.

Proposed pilot: choose one delivery team and a comparable control, capture four weeks of baseline utilization and on-time delivery, then track both for one quarter. Review utilization uplift relative to control and stop if delivery quality worsens. Staffing and seasonality can confound the result. Seek sponsor approval before expanding.
