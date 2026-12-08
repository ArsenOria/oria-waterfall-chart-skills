# Waterfall chart example

The [synthetic ledger](contribution-ledger.md) supplies a June to September bridge in USD thousands. Opening contribution is 100.00, closing contribution is 120.00, and the 112.75 checkpoint agrees with the running total. The largest recorded change is Volume at +25.25.

Run these from the cloned repository.

```sh
python3 skills/waterfall-data-check/scripts/check_bridge.py examples/june-september-bridge.json
python3 skills/waterfall-data-check/scripts/check_bridge.py examples/june-september-bridge.json --format json > checked-bridge.json
python3 skills/waterfall-chart-brief/scripts/build_brief.py checked-bridge.json
```

[Input](june-september-bridge.json) · [Data check](data-check.md) · [Ready audit JSON](checked-bridge.json) · [Chart brief](chart-brief.md)

The [recorded data check](real-run-waterfall-data-check.md) and [recorded brief](real-run-waterfall-chart-brief.md) show raw local Claude Code output. The workflow graphic is a synthetic slide illustration.
