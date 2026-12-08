---
name: waterfall-data-check
description: Reconcile a waterfall chart or bridge chart from signed drivers, opening and closing totals, and intermediate checkpoints with checkable evidence.
---

# Waterfall data check

Use this skill when someone wants to verify that increases and decreases reconcile an opening amount to checkpoints and a closing amount.

1. Match the measure, unit and reporting periods in the user's source. Keep every step in chart order and record its source locator. Ask for any missing amount or locator.
2. Follow the [input format](references/bridge.md). Run `python3 <skill-directory>/scripts/check_bridge.py <input.json>` for Markdown or add `--format json` for a handoff file. Resolve the script relative to this skill directory. If the user asks for exact stdout, return it without wrapping.
3. Inspect any Hold issues and compare them with the evidence. Report discrepancies with the declared and computed amounts. Use a Ready JSON report as input for the companion chart brief.
