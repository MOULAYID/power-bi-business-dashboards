# HR Analytics

## Project overview

An HR analyst can use this report to review workforce size, hiring, exits, compensation, and overtime by team or location. The project demonstrates how to report month-end workforce metrics and period activity together while respecting their different time contexts.

## Dashboard walkthrough

![Workforce Overview dashboard](../../assets/hr.png)

**Workforce Overview** contains snapshot cards for headcount, average salary, tenure, and overtime, plus hiring trends, exit reasons, and breakdowns by department, location, and gender. Use **Year**, **Department**, **Location**, and **Gender** to focus the report. For example, set **Year = 2026**, select a department, and compare its hiring and exits by month before reviewing the exit-reason breakdown. The screenshot shows the all-years view.

## Findings and lessons learned

- **December 2026 snapshot, all departments, locations, and genders.** There were **626 active employees** with an average recorded salary of **$81,546.08**. Compare headcount and salary by department to see whether differences in workforce mix warrant a closer look.
- **January–December 2026, same organization-wide filters.** The data recorded **245 hires** and **76 exits**. Compare their monthly timing and department breakdowns to see where the events were concentrated.

**Technical lesson.** Headcount is a point-in-time count and would be overstated by summing monthly snapshots. Hires and exits are event flags that can be summed across months.

## Data and source

A seeded generator simulated employee start and exit months, department, location, demographics, pay, and overtime. The dataset covers January 2024 through December 2026 and contains **12,753 employee-month rows**. Each simulated employee contributes one row per month from hire through the exit month or the end of the simulation. The published table does not include an employee identifier.

| Field | Meaning |
|---|---|
| `Year`, `Month` | Reporting year and month. Month uses `YYYY-MM`. |
| `Department`, `Location`, `Gender` | Synthetic workforce categories used for filtering. |
| `Status`, `Exit Reason` | Active or exited snapshot status. Exit reason is populated on exit rows. |
| `Salary`, `Overtime`, `Tenure` | Recorded pay in USD, overtime hours, and completed months since hire. |
| `Hired`, `Exited` | Binary flags for the hire and exit months. |

The semantic model uses one flat `Data` table with no relationships. Power Query decompresses the embedded CSV in the table definition, promotes headers, and applies types. Local refresh requires no external source, API, or credentials.

## KPI definitions and validation

Headcount counts active rows in the latest month in the current filter context. Average salary and overtime average that same active population. Average tenure uses its mean tenure in months divided by 12. Hires and exits sum their flags across the selected period. Narrow filters can shift the latest available month, so use a consistent month context when comparing subgroup snapshots.

[Validate 2026.dax](Validate%202026.dax) checks the snapshot and event measures for the full year. The expected values were calculated from the embedded data. DAX execution in Power BI Desktop has not been independently verified.

## How to open and use it

Open [HR Analytics.pbip](HR%20Analytics.pbip) and select **Home → Refresh**. Set **Year = 2026** and clear Department, Location, and Gender. The snapshot cards refer to December, while the hires and exits cover the full year. Run the validation query in **DAX Query View** to check both.
