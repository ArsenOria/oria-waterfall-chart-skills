# Runs

| Date | Client | Result |
| --- | --- | --- |
| 2026-12-08 | Claude Code 2.1.316, plugin loaded with `--plugin-dir` | Pass. Claude activated `oria-waterfall-chart:waterfall-data-check` and ran its bundled Python script against the synthetic `june-september-bridge.json` fixture. The raw answer matches the expected output except for the final newline. [Expected](expected.md) · [Raw answer](../../examples/real-run-waterfall-data-check.md) |
