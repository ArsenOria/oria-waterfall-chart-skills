# Tests

Run the offline unit tests and exact-output evals from the repository root.

```sh
python3 -m unittest discover -s tests -v
python3 .github/scripts/validate_repo.py
```

The unit tests cover exact decimal arithmetic, mismatched totals, checkpoints, signs, source requirements, zero crossing, malformed inputs and corrupted handoffs. Each skill ships trigger examples, synthetic eval fixtures and a recorded isolated Claude Code run.

- [Waterfall data check run](waterfall-data-check/runs.md)
- [Waterfall chart brief run](waterfall-chart-brief/runs.md)
