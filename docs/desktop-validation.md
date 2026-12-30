# Power BI Desktop acceptance procedure

The automated source reconciliation passed 21/21 metrics (see source-validation.json). No Windows Power BI Desktop execution or PBIX export took place during this update.

For each of finance, hr, marketing, supply-chain:
1. Open its .pbip project in current Power BI Desktop. Keep the Report and SemanticModel directories intact.
2. Refresh, confirm no credentials/errors and check all report pages render.
3. Select 2026 in the report's Year slicer. Validate totals vs the README, then change department/region/channel/supplier filters as applicable. Check totals recombine by summing numerators and denominators, not averaging rates.
4. Paste Validate 2026.dax into DAX Query View, Run and export its one-row result to a UTF-8 comma-delimited CSV with unformatted numeric values and column headers. Name the files finance.csv, hr.csv, marketing.csv and supply-chain.csv in a common folder.
5. Run `python scripts/validate_source.py --desktop-results <folder>`. This compares exported DAX results to independently calculated values. It cannot certify rendering or report selection states; record them separately.
6. If all checks pass, save a local .pbix copy (optional) and record Desktop version, date, validation output, screenshot and any issue. Do not mark the Desktop test as passed until executed.

The source-data script and GitHub workflow can run on Linux, macOS and Windows without third-party dependencies. Decimal tolerance addresses numeric display rounding, not mismatched definitions.
