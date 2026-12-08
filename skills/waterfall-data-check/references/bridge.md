# Bridge input

Supply one JSON object with `metric`, `unit`, `period`, `source`, and an ordered `rows` list. Use one unit and one measure throughout. Name the opening and closing periods and provide the ledger or other source location.

Each row requires a unique `label`, a `kind`, an `amount`, and the row's `source` locator. A row can include `unit` when you need an explicit check against the bridge unit. The order is one `open`, interleaved `change` and `checkpoint` rows, then one `close`. Include at least one signed change. Positive changes add to the balance, negative changes subtract from it, and zero means a measured zero. A checkpoint reports the balance at that point and leaves it unchanged.

Prefer decimal strings. The checker accepts finite decimal amounts with up to 16 whole and two fractional digits and uses integer hundredths for the calculation. Missing, null, and overprecision amounts are invalid. Convert all rows to a common unit and supply an explicit zero only if the underlying source reports zero.

A structurally valid but inconsistent bridge reports Hold and lists each declared total that disagrees with the computed balance. The computed balance carries forward through a mismatched checkpoint so the later closing comparison remains independent. CLI success means the report was generated. The report's `status` tells you whether the data reconciles.

Check that the ledger actually supports the metric, date range and row definitions. The script validates values and source locators supplied in the JSON.

[Microsoft's waterfall chart guide](https://support.microsoft.com/en-us/excel/create-a-waterfall-chart)
