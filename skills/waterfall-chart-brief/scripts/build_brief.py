#!/usr/bin/env python3
"""Build a sourced slide brief from a reconciled bridge report."""

import argparse
import json
from pathlib import Path
import re
import sys


MONEY = re.compile(r"[+-]?[0-9]{1,22}\.[0-9]{2}")


def field(record, key):
    value = record.get(key)
    if not isinstance(value, str) or len(value.strip().splitlines()) != 1:
        raise ValueError(f"Missing or invalid {key} in Ready audit.")
    return value.strip()


def cell(value):
    return value.replace("\\", "\\\\").replace("|", "\\|").replace("<", "&lt;").replace(">", "&gt;")


def reject_constant(value):
    raise ValueError(f"Invalid JSON number {value}.")


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"Duplicate JSON key {key!r}.")
        fields[key] = value
    return fields


def hundredths(record, key):
    value = record.get(key)
    if not isinstance(value, str) or not MONEY.fullmatch(value):
        raise ValueError(f"Invalid {key} amount in Ready audit.")
    return int(value.replace(".", ""))


def amount_text(amount, signed=False):
    whole, cents = divmod(abs(amount), 100)
    prefix = "-" if amount < 0 else "+" if signed and amount > 0 else ""
    return f"{prefix}{whole}.{cents:02d}"


def verified_steps(report):
    steps = report.get("steps")
    if not isinstance(steps, list) or len(steps) < 3:
        raise ValueError("Provide a verified opening-to-closing audit with at least one change.")

    running = 0
    labels = set()
    valid = []
    for index, step in enumerate(steps):
        if not isinstance(step, dict):
            raise ValueError("Each audited step must be an object.")
        kind = step.get("kind")
        allowed = ("open",) if index == 0 else ("close",) if index == len(steps) - 1 else ("change", "checkpoint")
        if kind not in allowed:
            raise ValueError(f"Unexpected step order at row {index + 1}.")
        label = field(step, "label")
        if label.casefold() in labels:
            raise ValueError(f"Duplicate audited label {label!r}.")
        labels.add(label.casefold())
        source = field(step, "source")
        value = hundredths(step, "amount")
        if hundredths(step, "before") != running:
            raise ValueError(f"Contradicted starting balance on {label}.")
        base = 0
        if kind == "open":
            running = value
        elif kind == "change":
            base = running
            running += value
        elif value != running:
            raise ValueError(f"The declared total does not reconcile on {label}.")
        if hundredths(step, "after") != running:
            raise ValueError(f"Contradicted ending balance on {label}.")
        valid.append((kind, label, value, base, running, source))
    if not any(kind == "change" for kind, *_ in valid):
        raise ValueError("At least one signed change is required.")

    opening = valid[0][4]
    summary = {"opening_total": opening, "computed_close": running, "declared_close": running, "net_change": running - opening}
    for key, amount in summary.items():
        if hundredths(report, key) != amount:
            raise ValueError(f"The {key} summary does not match the steps.")
    return valid


def build_brief(report):
    if not isinstance(report, dict) or report.get("status") != "Ready" or report.get("issues") != []:
        raise ValueError("Reconcile all bridge issues and pass a Ready audit JSON.")
    metric, unit, period, source = (cell(field(report, key)) for key in ("metric", "unit", "period", "source"))
    steps = verified_steps(report)
    opening, closing = steps[0][4], steps[-1][4]
    movement = "rose" if closing > opening else "fell" if closing < opening else "held"
    title = f"{metric} {movement} from {amount_text(opening)} to {amount_text(closing)} {unit}"
    lines = [
        "# Waterfall chart brief", "",
        f"**Title** · {title}", "",
        f"**Period** · {period}", f"**Axis** · {unit}",
        f"**Net change** · {amount_text(closing - opening, signed=True)} {unit}", "",
        "| Step | Style | From | To | Label | Source |",
        "| --- | --- | ---: | ---: | ---: | --- |",
    ]
    styles = {"open": "Opening total", "checkpoint": "Checkpoint", "close": "Closing total"}
    for kind, label, value, base, end, locator in steps:
        if kind == "change":
            style = "Increase" if value > 0 else "Decrease" if value < 0 else "Zero change"
        else:
            style = styles[kind]
        lines.append(
            f"| {cell(label)} | {style} | {amount_text(base)} | {amount_text(end)} | "
            f"{amount_text(value, signed=kind == 'change')} | {cell(locator)} |"
        )
    changes = [step for step in steps if step[0] == "change" and step[2]]
    if changes:
        largest = max(abs(step[2]) for step in changes)
        leaders = [f"{cell(step[1])} ({amount_text(step[2], signed=True)} {unit}, {cell(step[5])})"
                   for step in changes if abs(step[2]) == largest]
        takeaway = ("Largest recorded change" if len(leaders) == 1 else "Joint largest recorded changes")
        lines.extend(["", f"**Takeaway** · {takeaway} by magnitude · " + "; ".join(leaders) + "."])
    else:
        lines.extend(["", "**Takeaway** · Every recorded change is zero."])
    lines.extend(["", f"**Bridge source** · {source}", "",
                  "Anchor the opening, checkpoints and closing at zero. Draw each change from its prior to "
                  "its resulting balance. Keep a visible zero baseline if the bridge crosses zero."])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        report = json.loads(
            args.input.read_text(encoding="utf-8-sig"),
            parse_constant=reject_constant,
            object_pairs_hook=unique_fields,
        )
        brief = build_brief(report)
    except (OSError, ValueError, UnicodeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    print(brief)
    return 0


if __name__ == "__main__":
    sys.exit(main())
