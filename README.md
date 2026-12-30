# Power BI Dashboard Portfolio

## What the projects demonstrate

- **Finance** models actuals and budget at the same grain and uses a star schema for period and department filtering.
- **HR** distinguishes month-end headcount from hires and exits counted over a period.
- **Marketing** calculates efficiency metrics from aggregate spend, revenue, and click counts.
- **Supply Chain** defines on-time in-full delivery as both conditions met on the same shipment.

Four interactive Power BI reports built with synthetic business data. Each project includes its report pages, semantic model, Power Query data import, and DAX measures. The datasets cover 2024–2026. Currency values are in USD.

| Report | What it helps you explore | 2026 source-data benchmark |
|---|---|---|
| [Finance Performance](reports/finance/README.md) | Revenue, operating profit, and budget variance across departments and regions. Three pages cover the main dashboard, the executive overview, and cost drivers. | $44.49M revenue and $10.06M operating profit |
| [HR Analytics](reports/hr/README.md) | Year-end headcount, salary, tenure, overtime, hiring, and exits by department and location. | 626 active employees at year-end and 245 hires |
| [Marketing Performance](reports/marketing/README.md) | Campaign revenue, ad spend, conversions, ROAS, and cost per click by channel and region. | $1.57M attributed revenue and 3.02× ROAS |
| [Supply Chain Performance](reports/supply-chain/README.md) | Delivery reliability and landed cost by supplier, region, and transport mode. Includes an executive summary and a supplier scorecard. | 1,260 shipments and 49.29% on-time in-full delivery |

## Dashboard previews

These Power BI Desktop captures show the all-years view. The benchmarks above use the 2026 filter.

### Finance Performance

![Finance dashboard with revenue, operating expenses, profit margin, and department performance](assets/finance.png)

[Executive Overview](assets/finance-executive-overview.png) · [Budget and Cost Drivers](assets/finance-budget.png)

### HR Analytics

![HR dashboard with headcount, pay, tenure, overtime, hiring, and exits](assets/hr.png)

### Marketing Performance

![Marketing dashboard with campaign revenue, ad spend, conversions, and channel performance](assets/marketing.png)

### Supply Chain Performance

![Supply chain dashboard with landed cost, delivery rates, supplier tiers, and transport modes](assets/supply-chain.png)

[Supplier Scorecard](assets/supply-chain-scorecard.png)

## Open a report

1. Clone or download the repository. Keep each project folder intact.
2. Open that project's `.pbip` file in a current Windows version of Power BI Desktop.
3. Select **Home → Refresh** to load the embedded synthetic data. The reports use local project files and require no data source credentials.
4. Choose **2026** in the Year slicer to explore a single year. Scroll down to see the lower charts on the wider report pages.

## Check the measures

Open **DAX Query View**, paste the contents of the project's `Validate 2026.dax` file, and select **Run**. The query comments list the expected results calculated from the source data. The file structure, visual field bindings, and visual positions were checked in the revised projects. Those checks do not confirm live rendering or DAX execution in Power BI Desktop.

## Project files

- The `.pbip` file opens the project.
- The `.Report` folder contains page layouts, visuals, and report settings.
- The `.SemanticModel` folder contains tables, Power Query imports, and DAX measures.

Use **File → Save As → Power BI Desktop file (.pbix)** if you need a single-file copy. The repository excludes local caches and `.pbix` exports.

## Reproducible validation

```bash
python scripts/validate_source.py --out docs/source-validation.json
```

All **21 source-derived benchmark checks** across the four embedded synthetic semantic models passed, including the OTIF row-level conjunction. The independent Python verifier decompresses TMDL partitions and recalculates financial measures, headcount, ratios and shipment KPIs. [Exact evidence](docs/source-validation.json).

This is not a DAX engine. Live Power BI Desktop refresh, visual rendering and execution of DAX still require a Windows Desktop session. See the [Desktop validation checklist](docs/desktop-validation.md) for a repeatable comparison and evidence collection procedure.
