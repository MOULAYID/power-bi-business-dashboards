# Finance Performance

## Project overview

A finance lead can use this report to review operating performance, explain budget variances, and decide which costs to investigate. The project demonstrates a star schema, filter-aware DAX, and a report that connects company-wide results to department and account detail.

## Dashboard walkthrough

![Finance Performance dashboard](../../assets/finance.png)

- **Finance Performance** shows revenue, expenses, profit, margin, and year-over-year movement. Use Year, Quarter, Department, and Region to narrow the results.
- **[Executive Overview](../../assets/finance-executive-overview.png)** adds a Month slicer and puts the revenue and profit trend alongside department and quarter comparisons.
- **[Budget and Cost Drivers](../../assets/finance-budget.png)** shows actuals and budget by department, expense variance by account, and regional profit versus budget. For example, select **2026** and a department to investigate which expense accounts contributed to the variance.

The screenshots show the all-years view.

## Findings and lessons learned

- **2026, all departments, regions, and months.** Revenue was **$44,486,396.44** and operating profit was **$10,061,642.62**, a **22.62%** operating margin. Compare department margins and revenue mix to see which areas account for the overall result.
- **Same selection.** Profit was **$106,237.21 above budget**. A **$522,902.81** revenue beat offset a **$416,665.60** expense overrun. Use the budget matrix and expense-account chart to see where spending exceeded plan.

**Technical lesson.** Pairing actual and budget amounts at the same grain makes variance comparisons consistent under filtering. With expenses stored as positive costs, using budget minus actual for expense variance gives all variance cards the same meaning for a positive value.

## Data and source

The source is a seeded synthetic finance dataset for January 2024 through December 2026. **Finance** has **3,600 rows**, one per posting month, department, region, and account. December 2026 is a full simulated month. Amounts are in USD.

| Table | Key fields and meaning |
|---|---|
| Finance | `PostingMonth` is the first day of the month. `DepartmentKey`, `RegionKey`, and `AccountKey` identify the other dimensions. `ActualUSD` and `BudgetUSD` hold fixed-decimal amounts. |
| Calendar | `Date` is the daily key. Year, quarter, month, year-month, and month index support filtering, sorting, and prior-year comparisons. |
| Department, Region, Account | Each supplies a key and label. `AccountGroup` classifies amounts as revenue or expense. |

Calendar, Department, Region, and Account each filter Finance through an active one-to-many relationship. The source CSVs are embedded as compressed payloads in the semantic model's table definitions. On refresh, Power Query decompresses them, promotes headers, and applies types. Refresh is local and requires no API or credentials.

## KPI definitions and validation

Revenue and expenses sum actual amounts by account group. Operating profit subtracts expenses from revenue, and operating margin divides profit by revenue. Budget measures use the same logic on budget amounts. Revenue and profit variance use actual minus budget. Expense variance uses budget minus actual. Variance percentages divide by the absolute budget, returning blank when the denominator is zero or blank.

Prior-year measures shift the selected months back 12 months. A selection without full prior-year calendar coverage returns blank. Year-over-year percentage uses the absolute prior-year value as its denominator.

Run [Validate 2026.dax](Validate%202026.dax) for the all-2026 checks, or [Validate Finance.dax](Validate%20Finance.dax) for annual and sliced checks. The findings and query comments were reconciled to the embedded data. DAX execution in Power BI Desktop has not been independently verified.

## How to open and use it

Open [Finance Performance.pbip](Finance%20Performance.pbip) in Power BI Desktop and select **Home → Refresh**. Set **Year = 2026** on the page you are viewing and clear the other slicers to reproduce the headline findings. Open **DAX Query View** to run either validation query.
