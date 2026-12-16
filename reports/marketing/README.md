# Marketing Performance

## Project overview

A marketing manager can use this report to compare channel scale and efficiency, review campaign performance, and identify where to investigate spend. The project demonstrates a consistent campaign grain and DAX ratios that recalculate under channel, campaign, and region filters.

## Dashboard walkthrough

![Campaign Performance dashboard](../../assets/marketing.png)

**Campaign Performance** shows revenue, spend, ROAS, conversions, and CPC alongside channel mix and monthly revenue. Use **Year**, **Channel**, **Region**, and **Campaign** to compare like-for-like selections. For example, set **Year = 2026**, compare Video with Paid Search, then narrow to a shared region or campaign to see whether the efficiency gap persists. The screenshot shows the all-years view.

## Findings and lessons learned

- **2026, all channels, regions, and campaigns.** The simulated campaigns generated **$1,567,848** in attributed revenue on **$519,869** of spend, for **3.02× ROAS**. Review the monthly trend for periods when spend and revenue moved in different directions.
- **2026, all regions and campaigns, comparing channels.** Video led attributed revenue at **$282,082** with **2.63× ROAS**. Paid Search generated **$265,643** at **4.63× ROAS**. Compare their conversion volume and campaign mix before drawing conclusions about budget allocation.

**Technical lesson.** Computing ROAS as total attributed revenue divided by total spend weights each slice by its spend. An average of per-row ROAS values can overstate the importance of small campaigns.

## Data and source

A seeded generator simulated impressions, clicks, spend, conversions, and attributed revenue for January 2024 through December 2026. There are **3,240 rows**, one per month, channel, region, and campaign. The simulated revenue is assigned to each aggregate row. The dataset has no customer-level attribution paths.

| Field | Meaning |
|---|---|
| `Year`, `Month` | Reporting year and `YYYY-MM` month. |
| `Channel`, `Region`, `Campaign` | Dimensions that define the performance slice. |
| `Impressions`, `Clicks`, `Conversions` | Counts of simulated exposures, interactions, and conversion events. |
| `Spend`, `Revenue` | Simulated ad spend and attributed revenue in USD. |

The semantic model uses one flat `Data` table with no relationships. Power Query decompresses the embedded CSV in the table definition, promotes headers, and applies types. Refresh is local and requires no ad-platform connection, API, or credentials.

## KPI definitions and validation

Attributed revenue, ad spend, and conversions are sums. **ROAS** divides attributed revenue by spend. **CPC** divides spend by clicks. **CTR** divides clicks by impressions. Each ratio uses totals in the current selection and returns blank when its denominator is zero or blank.

[Validate 2026.dax](Validate%202026.dax) checks the all-channel totals, ROAS, and CPC. Both the benchmark and the channel comparisons were calculated from the embedded data. DAX execution in Power BI Desktop has not been independently verified.

## How to open and use it

Open [Marketing Performance.pbip](Marketing%20Performance.pbip) and select **Home → Refresh**. Set **Year = 2026** and clear the other slicers for the portfolio totals. To reproduce the channel comparison, select Video and Paid Search separately, leaving Region and Campaign clear. Run the validation query in **DAX Query View** to check the full-year totals.
