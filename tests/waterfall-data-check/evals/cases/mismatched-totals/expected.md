# Waterfall data check for Operating contribution

**Hold** · June to September 2026 · USD thousands

Opening 100.00 · Net change +20.00 · Computed closing 120.00 · Declared closing 121.00

| Step | Kind | Input amount | Running total | Source |
| --- | --- | ---: | ---: | --- |
| June opening | open | 100.00 | 100.00 | Ledger row 2 |
| Volume | change | +25.25 | 125.25 | Ledger row 3 |
| Mix | change | -12.50 | 112.75 | Ledger row 4 |
| Midpoint | checkpoint | 111.75 | 112.75 | Ledger row 5 |
| Efficiency | change | +9.25 | 122.00 | Ledger row 6 |
| Rework | change | -2.00 | 120.00 | Ledger row 7 |
| September close | close | 121.00 | 120.00 | Ledger row 8 |

Bridge source · Synthetic contribution ledger, bridge rows 2–8

## Issues

- Midpoint is declared as 111.75 but the running total is 112.75 in USD thousands.
- September close is declared as 121.00 but the running total is 120.00 in USD thousands.
