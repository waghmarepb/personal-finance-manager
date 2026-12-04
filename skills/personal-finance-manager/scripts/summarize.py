"""Summarise a ledger CSV: date,description,amount,category,type."""
import argparse
import csv
import json
import sys
from decimal import Decimal, InvalidOperation

TYPES = ("expense", "income", "saving", "refund")


def summarize(rows, month=None, budgets=None):
    totals = {"income": Decimal(0), "expense": Decimal(0), "saving": Decimal(0)}
    spent = {}
    problems = []
    for line, row in enumerate(rows, start=2):
        date = (row.get("date") or "").strip()
        if month and not date.startswith(month):
            continue
        kind = (row.get("type") or "expense").strip().lower()
        try:
            amount = Decimal((row.get("amount") or "").strip())
        except InvalidOperation:
            amount = None
        if kind not in TYPES or amount is None or not amount.is_finite() or amount < 0:
            problems.append(f"line {line}: skipped, bad amount or type")
            continue
        if kind in ("expense", "refund"):
            category = (row.get("category") or "").strip() or "Other"
            signed = -amount if kind == "refund" else amount
            spent[category] = spent.get(category, Decimal(0)) + signed
            totals["expense"] += signed
        else:
            totals[kind] += amount

    budgets = {k: Decimal(str(v)) for k, v in (budgets or {}).items()}
    categories = []
    for name in sorted(set(spent) | set(budgets), key=lambda n: (-spent.get(n, 0), n)):
        item = {"category": name, "spent": spent.get(name, Decimal(0))}
        if name in budgets:
            item["budget"] = budgets[name]
            item["left"] = budgets[name] - item["spent"]
        categories.append(item)

    return {
        **totals,
        "net": totals["income"] - totals["expense"] - totals["saving"],
        "categories": categories,
        "problems": problems,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger")
    parser.add_argument("--month", help="YYYY-MM")
    parser.add_argument("--budgets", help="JSON file of monthly limits")
    args = parser.parse_args()

    budgets = None
    if args.budgets:
        if not args.month:
            parser.error("--budgets needs --month, because budgets are monthly")
        with open(args.budgets, encoding="utf-8-sig") as f:
            budgets = json.load(f)
    with open(args.ledger, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = {"date", "amount", "category", "type"} - set(reader.fieldnames or [])
        if missing:
            sys.exit(f"Ledger is missing columns: {', '.join(sorted(missing))}")
        result = summarize(reader, args.month, budgets)
    print(json.dumps(result, indent=2, default=float))


if __name__ == "__main__":
    main()
