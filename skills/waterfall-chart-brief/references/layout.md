# Layout from a ready bridge audit

Give the script a Ready JSON report from the companion data check. The brief verifies the running balances and totals against the rows before it prepares geometry, labels and source locators. The `From` and `To` columns describe the two bar endpoints, including down steps and bars that cross zero.

Anchor the opening total, intermediate checkpoints and closing total at zero. Float each change from its prior balance to its new balance, preserving the original row order. Keep the zero baseline visible when values fall on either side of it. Use a distinguishing style and signed labels for increases and decreases, and a separate style for totals.

The title describes the opening and closing amounts in the common unit. The takeaway identifies the largest recorded driver by absolute size and includes its row source. Joint leaders retain their signs and source locators. Use this description to report the bridge arithmetic and review any causal interpretation against the evidence.

In Microsoft Office, select the individual bar for each total and use **Set as Total**. In the actual slide, verify the axis, connectors and source note against the approved brief.

[Microsoft's waterfall chart guide](https://support.microsoft.com/en-us/excel/create-a-waterfall-chart) · [Microsoft's PowerPoint chart guide](https://support.microsoft.com/en-us/powerpoint/training/use-charts-and-graphs-in-your-presentation)
