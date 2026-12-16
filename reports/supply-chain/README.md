# Supply Chain Performance

## Project overview

A logistics or procurement lead can use this report to monitor delivery reliability, compare suppliers and modes, and prioritize investigations into late or short shipments. The project demonstrates shipment-level KPI flags and a report that connects an executive summary to a supplier scorecard.

## Dashboard walkthrough

![Supply Chain Executive Summary dashboard](../../assets/supply-chain.png)

- **Executive Summary** tracks landed cost, on-time delivery, in-full delivery, and OTIF. Use Year, Quarter, Supplier Region, and Priority to investigate changes over time.
- **[Supplier Scorecard](../../assets/supply-chain-scorecard.png)** compares delivery rates, short units, transit time, shipment volume, and landed cost. Use Year, Supplier, Supplier Tier, and Transport Mode. For example, select **2026** and a transport mode with a low on-time rate, then compare delivery rates and short units by supplier.

The screenshots show the all-years view.

## Findings and lessons learned

- **2026, all suppliers, regions, priorities, and modes.** The report covers **1,260 shipments** and **$11,917,827** in landed cost. Use the region and category views to see where cost is concentrated, then compare shipment volumes before interpreting spend differences.
- **Same selection.** **49.29%** of shipments were on time and in full. Separately, **55.32%** were on time and **89.05%** were in full. Timeliness was the weaker of the two conditions. Compare on-time results by transport mode and supplier to investigate where delays clustered.

**Technical lesson.** OTIF requires both conditions to be true on the same shipment. Averaging the combined shipment flag preserves that rule. A shipment-count denominator gives each shipment equal weight regardless of unit count or cost.

## Data and source

A seeded generator simulated transport conditions, delivery commitments, order quantities, short deliveries, and shipment costs from January 2024 through December 2026. The model contains **3,780 rows**, one per simulated shipment. Each row has one promise and one delivery outcome. Landed cost is simulated in USD.

| Field | Meaning |
|---|---|
| `Year`, `Month`, `Quarter` | Reporting periods for the shipment. |
| `Supplier Region`, `Supplier`, `Supplier Tier` | Supplier classification and geography. |
| `Transport Mode`, `Priority`, `Category` | Shipment operating attributes and product category. |
| `Promised Days`, `Transit Days` | Delivery promise and simulated elapsed transit days. |
| `Ordered Units`, `Delivered Units`, `Landed Cost` | Quantities and shipment-level cost. |
| `On Time`, `In Full`, `OTIF` | Binary flags for meeting the promise, meeting ordered quantity, and meeting both. |

The semantic model uses one flat `Data` table with no relationships. Power Query decompresses the embedded CSV in the table definition, promotes headers, and applies types. Refresh is local and requires no external source, API, or credentials.

## KPI definitions and validation

On-time means transit days are at or below promised days. In-full means delivered units meet or exceed ordered units. OTIF requires both on the same row. The corresponding DAX measures average the binary flags across the selected shipments. Shipment count counts rows, landed cost sums the shipment amounts, average transit time averages days, and short units subtracts delivered units from ordered units.

[Validate 2026.dax](Validate%202026.dax) checks volume, cost, and service rates. The expected values were calculated from the embedded data. DAX execution in Power BI Desktop has not been independently verified.

## How to open and use it

Open [Supply Chain Performance.pbip](Supply%20Chain%20Performance.pbip) and select **Home → Refresh**. Set **Year = 2026** on the page you are viewing and clear the other slicers for the headline results. Run the validation query in **DAX Query View** for the annual checks.
