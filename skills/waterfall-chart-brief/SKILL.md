---
name: waterfall-chart-brief
description: Turn a Ready waterfall chart or bridge reconciliation into a slide brief with bar anchors, signed labels, source locators, and a defensible takeaway.
---

# Waterfall chart brief

Use this skill when someone wants a chart specification from a Ready waterfall audit.

1. Locate a Ready audit JSON file and review the underlying evidence. If unavailable, request the reconciliation report. Follow [the brief format](references/layout.md).
2. Run `python3 <skill-directory>/scripts/build_brief.py <audit.json>`. Resolve the script relative to this skill directory. If the user asks for exact stdout, return it without wrapping.
3. Keep the order, unit, axis baseline, driver signs and checkable source locators. Frame the takeaway as a change in the supplied bridge. Review the rendered slide against the source before sharing.
