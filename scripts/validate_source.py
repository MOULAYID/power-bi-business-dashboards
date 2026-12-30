"""Reconcile 2026 benchmark measures directly against embedded synthetic data.

This is an independent source-data check, not a DAX engine.
"""
from __future__ import annotations

import argparse
import base64
import csv
import gzip
import io
import json
import re
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def table(report, name):
    paths = list((ROOT/"reports"/report).glob(f"*.SemanticModel/definition/tables/{name}.tmdl"))
    if len(paths) != 1:
        raise ValueError(f"{report}/{name}: expected one semantic-model table")
    match = re.search(r'Binary\.FromText\("([A-Za-z0-9+/=]+)"', paths[0].read_text())
    if not match:
        raise ValueError(f"{report}/{name}: missing embedded data")
    payload = gzip.decompress(base64.b64decode(match[1])).decode("utf-8-sig")
    return list(csv.DictReader(io.StringIO(payload)))


def total(rows, key):
    return sum((Decimal(row[key]) for row in rows), Decimal(0))


def average(rows, key):
    return total(rows, key)/len(rows)


def measures():
    account = {r["AccountKey"]: r["AccountGroup"] for r in table("finance","Account")}
    fin = [r for r in table("finance","Finance") if r["PostingMonth"].startswith("2026")]
    rev = [r for r in fin if account[r["AccountKey"]]=="Revenue"]
    exp = [r for r in fin if account[r["AccountKey"]]=="Expense"]
    revenue, expense = total(rev,"ActualUSD"), total(exp,"ActualUSD")
    profit = revenue-expense
    budget = total(rev,"BudgetUSD")-total(exp,"BudgetUSD")
    hr = [r for r in table("hr","Data") if r["Year"]=="2026"]
    latest = max(r["Month"] for r in hr)
    active = [r for r in hr if r["Month"]==latest and r["Status"]=="Active"]
    marketing = [r for r in table("marketing","Data") if r["Year"]=="2026"]
    rev_m, spend = total(marketing,"Revenue"), total(marketing,"Spend")
    supply = [r for r in table("supply-chain","Data") if r["Year"]=="2026"]
    # Confirm the stored OTIF flag agrees with the conjunction for every row.
    for r in supply:
        if int(r["OTIF"]) != (int(r["On Time"]) and int(r["In Full"])):
            raise AssertionError("OTIF row is inconsistent")
    return {
        "finance":{"Revenue": revenue,"Operating Expenses": expense,
                   "Operating Profit": profit,"Operating Margin %": profit/revenue,
                   "Operating Profit Budget Variance": profit-budget},
        "hr":{"Headcount":Decimal(len(active)),"Average Salary":average(active,"Salary"),
              "Average Tenure (Years)":average(active,"Tenure")/12,
              "Average Overtime (Hours)":average(active,"Overtime"),
              "Hires":total(hr,"Hired"),"Exits":total(hr,"Exited")},
        "marketing":{"Attributed Revenue":rev_m,"Ad Spend":spend,
                     "Total Conversions":total(marketing,"Conversions"),"ROAS":rev_m/spend,
                     "Cost per Click":spend/total(marketing,"Clicks")},
        "supply-chain":{"Shipment Count":Decimal(len(supply)),
                        "Total Landed Cost":total(supply,"Landed Cost"),
                        "OTIF Rate":average(supply,"OTIF"),"On-Time Rate":average(supply,"On Time"),
                        "In-Full Rate":average(supply,"In Full")},
    }


def expected(report):
    text = (ROOT/"reports"/report/"Validate 2026.dax").read_text()
    return {match[0]:Decimal(match[1]) for match in
            re.findall(r"^// (.+?) = (-?[0-9.]+)$",text,re.M)}


def desktop_result(path):
    with path.open(encoding="utf-8-sig",newline="") as stream:
        rows=list(csv.DictReader(stream))
    if len(rows)!=1:
        raise ValueError(f"{path}: expected exactly one result row")
    return {k.strip("[]"):Decimal(v.strip()) for k,v in rows[0].items()}


def check(calculated, expected_values, label):
    if calculated.keys()!=expected_values.keys():
        raise AssertionError(f"{label}: different measure names")
    for key,value in calculated.items():
        tolerance=Decimal("0.00000001") if abs(value)<100 else Decimal("0.00001")
        if abs(value-expected_values[key])>tolerance:
            raise AssertionError(f"{label}/{key}: {value} vs {expected_values[key]}")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    parser.add_argument("--desktop-results",type=Path,
                        help="Directory holding finance.csv, hr.csv, marketing.csv, supply-chain.csv")
    args=parser.parse_args()
    actual=measures()
    for report, values in actual.items():
        check(values,expected(report),report)
        if args.desktop_results:
            check(values, desktop_result(args.desktop_results/f"{report}.csv"),report+" desktop")
    evidence={"source":"embedded synthetic TMDL partitions","checks":sum(map(len,actual.values())),
              "status":"passed","desktop_results_compared":bool(args.desktop_results),
              "measures":{r:{k:str(v) for k,v in m.items()} for r,m in actual.items()}}
    result=json.dumps(evidence,indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(result+"\n",encoding="utf-8")
    print(result)


if __name__=="__main__":
    main()
