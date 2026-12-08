#!/usr/bin/env python3
"""Check an opening-to-closing bridge using exact hundredths."""

import argparse
from decimal import Decimal
import json
from pathlib import Path
import re
import sys


AMOUNT = re.compile(r"[+-]?[0-9]{1,16}(?:\.[0-9]{1,2})?")


def read_text(value, field):
    if not isinstance(value, str) or len(value.strip().splitlines()) != 1:
        raise ValueError(f"{field} must be a nonempty single line.")
    return value.strip()


def read_amount(value, field):
    if type(value) not in (str, int, Decimal) or not AMOUNT.fullmatch(str(value)):
        raise ValueError(f"{field} must be a finite decimal with up to 16 whole and two fractional digits.")
    return int(Decimal(value) * 100)


def reject_constant(value):
    raise ValueError(f"Invalid JSON number {value}.")


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"Duplicate JSON key {key!r}.")
        fields[key] = value
    return fields


def amount_text(value, signed=False):
    whole, fraction = divmod(abs(value), 100)
    sign = "-" if value < 0 else "+" if signed and value > 0 else ""
    return f"{sign}{whole}.{fraction:02d}"


def audit(data):
    if not isinstance(data, dict):
        raise ValueError("Bridge input must be an object.")
    report = {key: read_text(data.get(key), key) for key in ("metric", "unit", "period", "source")}
    rows = data.get("rows")
    if not isinstance(rows, list) or len(rows) < 3:
        raise ValueError("Provide at least an opening total, one change, and a closing total.")

    issues = []
    steps = []
    labels = set()
    balance = 0
    net = 0
    for index, row in enumerate(rows):
        context = f"Row {index + 1}"
        if not isinstance(row, dict):
            raise ValueError(f"{context} must be an object.")
        kind = row.get("kind")
        valid_kinds = ("open",) if index == 0 else ("close",) if index == len(rows) - 1 else ("change", "checkpoint")
        if kind not in valid_kinds:
            raise ValueError(f"{context} must be {' or '.join(valid_kinds)}.")
        label = read_text(row.get("label"), f"{context} label")
        if label.casefold() in labels:
            raise ValueError(f"Duplicate row label {label!r}.")
        labels.add(label.casefold())
        source = read_text(row.get("source"), f"{context} source")
        if "unit" in row and row["unit"] != report["unit"]:
            raise ValueError(f"{context} unit differs from the bridge unit.")
        declared = read_amount(row.get("amount"), f"{context} amount")
        before = balance
        if kind == "open":
            balance = declared
        elif kind == "change":
            balance += declared
            net += declared
        elif declared != balance:
            issues.append(
                f"{label} is declared as {amount_text(declared)} but the running total is "
                f"{amount_text(balance)} in {report['unit']}."
            )
        steps.append({
            "kind": kind, "label": label, "source": source, "amount": amount_text(declared),
            "before": amount_text(before), "after": amount_text(balance),
        })
    if not any(step["kind"] == "change" for step in steps):
        raise ValueError("Provide at least one signed change row.")
    report.update({
        "status": "Hold" if issues else "Ready", "issues": issues, "steps": steps,
        "opening_total": steps[0]["after"], "computed_close": amount_text(balance),
        "declared_close": steps[-1]["amount"], "net_change": amount_text(net, signed=True),
    })
    return report


def cell(value):
    return value.replace("\\", "\\\\").replace("|", "\\|").replace("<", "&lt;").replace(">", "&gt;")


def markdown(report):
    rows = [
        f"# Waterfall data check for {cell(report['metric'])}", "",
        f"**{report['status']}** · {cell(report['period'])} · {cell(report['unit'])}", "",
        f"Opening {report['opening_total']} · Net change {report['net_change']} · "
        f"Computed closing {report['computed_close']} · Declared closing {report['declared_close']}", "",
        "| Step | Kind | Input amount | Running total | Source |",
        "| --- | --- | ---: | ---: | --- |",
    ]
    for step in report["steps"]:
        amount = step["amount"]
        if step["kind"] == "change" and not amount.startswith("-") and amount != "0.00":
            amount = "+" + amount
        rows.append(f"| {cell(step['label'])} | {step['kind']} | {amount} | {step['after']} | {cell(step['source'])} |")
    rows.extend(["", f"Bridge source · {cell(report['source'])}"])
    if report["issues"]:
        rows.extend(["", "## Issues", ""])
        rows.extend("- " + cell(issue) for issue in report["issues"])
    return "\n".join(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()
    try:
        data = json.loads(
            args.input.read_text(encoding="utf-8-sig"),
            parse_float=Decimal,
            parse_constant=reject_constant,
            object_pairs_hook=unique_fields,
        )
        report = audit(data)
    except (OSError, ValueError, UnicodeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.format == "json" else markdown(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
