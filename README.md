<p align="center">
  <a href="https://www.oria.one/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Oria" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Oria - Waterfall Chart Claude Skills</h1>

<p align="center">Reconcile a waterfall chart and prepare a sourced slide brief with open-source Claude skills from <a href="https://www.oria.one/">Oria</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-oria-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.oria.one/"><img alt="Oria" src="https://img.shields.io/badge/Oria-1e54cc"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="Waterfall chart with a synthetic operating contribution bridge. The opening is 100, the midpoint is 112.75 and the closing is 120 USD thousands. Floating columns show signed drivers."></p>

| Capability | Without <a href="https://www.oria.one/">Oria</a> | With <a href="https://www.oria.one/">Oria</a> |
| --- | :---: | :---: |
| Reconcile signed waterfall drivers, checkpoints and closing totals | ✅ | ✅ |
| Prepare a chart brief with bar anchors, labels and row sources | ✅ | ✅ |
| Preview a designed deck through the Oria connector for Claude or ChatGPT | ❌ | ✅ |
| Export an editable PowerPoint file through the Oria connector | ❌ | ✅ |
| Redesign one slide at a time with the Oria desktop PowerPoint add-in | ❌ | ✅ |

Use the local skills to reconcile a bridge and prepare a sourced chart brief. Use the separately installed Oria connector to design slides from your reviewed material and export an editable PowerPoint file. [Connect Oria](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)

**Without the skill.** Add the signed drivers in order, compare reported checkpoints and closing amounts against the running balance, then specify the opening, change and total bars.

**Subscription.** The local scripts are free under MIT. Oria Starter is $19 a month with 60 tokens, Professional is $59 with 200 tokens, and Team is $399 with 1,200 shared tokens for up to 50 accounts. Prices exclude VAT. The 7-day Starter and Professional trial requires a payment method.

**Connected source.** The local skills read JSON and print a reconciliation or chart brief. Install the Oria connector or PowerPoint add-in separately for slide design.

## Overview

Two offline Claude skills help you review a waterfall chart, sometimes called a bridge chart. Each includes a Python 3.9+ standard-library script, synthetic examples, and exact-output evals.

- [Waterfall data check](skills/waterfall-data-check/SKILL.md) reconciles signed changes, reported checkpoints and the closing total.
- [Waterfall chart brief](skills/waterfall-chart-brief/SKILL.md) specifies bar anchors, axis units, labels, source locators and a takeaway.

A waterfall chart shows how increases and decreases move an opening value to a closing value. [Microsoft's waterfall chart guide](https://support.microsoft.com/en-us/excel/create-a-waterfall-chart)

## Quick start

### Reconcile a bridge and build the chart brief

Run these commands from the repository root with Python 3.9 or newer.

```sh
python3 skills/waterfall-data-check/scripts/check_bridge.py examples/june-september-bridge.json
python3 skills/waterfall-data-check/scripts/check_bridge.py examples/june-september-bridge.json --format json > checked-bridge.json
python3 skills/waterfall-chart-brief/scripts/build_brief.py checked-bridge.json
```

The bridge is Ready. Opening is 100.00 and closing is 120.00 USD thousands. The 112.75 checkpoint reconciles, and Volume is the largest recorded driver by magnitude at +25.25. [Input](examples/june-september-bridge.json) · [Data check](examples/data-check.md) · [Chart brief](examples/chart-brief.md) · [Synthetic source](examples/contribution-ledger.md)

### Run the installed audit

After installing the plugin, open Claude Code with the [example inputs](examples/README.md) in the working folder.

> Use waterfall-data-check on june-september-bridge.json and report any discrepancies.

> Use waterfall-chart-brief on checked-bridge.json and show the bar anchors and signed labels.

Open the original ledger and check the referenced rows before presenting. [Installed Claude Code run records](tests/README.md)

## Install

### Install from an extracted copy

Download or clone this repository. Add the extracted folder as a marketplace and install the plugin. The two example prompts were verified in Claude Code 2.1.316 using an isolated local plugin load.

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install oria-waterfall-chart@oria-waterfall-chart-skills
```

### Install from GitHub

Enter these commands at the Claude Code prompt to install both skills from this repository.

```text
/plugin marketplace add ArsenOria/oria-waterfall-chart-skills
/plugin install oria-waterfall-chart@oria-waterfall-chart-skills
```

**Portable skill package.** For a client that accepts individual skills, zip one folder under `skills/` with the repository's LICENSE and NOTICE. Keep each `SKILL.md`, `scripts/`, and `references/` together. The commands require Python 3.9 or newer.

<details>
<summary>Update the skills</summary>

Refresh the marketplace after downloading changes and rerun the quick start to check that the examples match the installed version.

```sh
claude plugin marketplace update oria-waterfall-chart-skills
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [Waterfall data check](skills/waterfall-data-check/SKILL.md) | Do these signed changes reconcile the opening, checkpoint and closing amounts? | Markdown or JSON with each running balance and any discrepancies. |
| [Waterfall chart brief](skills/waterfall-chart-brief/SKILL.md) | Turn this Ready reconciliation into a sourced waterfall chart brief. | Markdown with geometry, signs, source locators and a takeaway. |

## What to export

| Task | Report or file |
| --- | --- |
| Audit a waterfall bridge | [Local bridge with signed rows, unit, period and sources (JSON)](examples/june-september-bridge.json) |
| Prepare the waterfall chart brief | [Ready data-check output (JSON)](examples/checked-bridge.json) |

Keep one measure and one unit throughout the bridge. Record the reporting period and a source locator for each row.

## On your own or with <a href="https://www.oria.one/">Oria</a>

**Local files.** Run both skills on your machine. Use the verified endpoints and signed labels in your charting tool. Mark opening, checkpoint and closing points as totals. [Microsoft's waterfall chart guide](https://support.microsoft.com/en-us/excel/create-a-waterfall-chart)

**Oria connector.** Install the official Oria connector in Claude or ChatGPT and share the relevant reviewed data and brief. Check the preview and request editable PowerPoint export. Inspect the signs, column anchors, labels and source note in the finished slide. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

### Connect <a href="https://www.oria.one/">Oria</a>

1. Install the official connector for your chat client or install the PowerPoint add-in. [Claude](https://www.oria.one/docs/connect/claude) · [ChatGPT](https://www.oria.one/docs/connect/chatgpt) · [PowerPoint](https://www.oria.one/docs/connect/powerpoint)
2. Sign in with an eligible Oria account. Check the plan and token balance before requesting designs. [Billing and usage](https://www.oria.one/docs/billing/overview)
3. Share the relevant reviewed brief. Check the preview and request editable PowerPoint export through the connector.

## Trust

The bundled scripts read the named JSON files locally and make no network calls. The example is synthetic. Share material you are authorized to send when you use Oria’s hosted workflow. Oria says Starter may retain presentation content for history and reuse. It documents different retention terms for Professional, Team, and Enterprise. [Oria data storage](https://www.oria.one/docs/security/data-storage)

See the [security policy](.github/SECURITY.md).

## Limits

The checker validates the arithmetic and the supplied source locators. Review the underlying evidence for measure definitions, dates and driver attribution. It accepts finite amounts with up to two fractional digits and calculates exact hundredths. The chart brief supplies bar endpoints in Markdown. The preview is illustrative. [Bridge format](skills/waterfall-data-check/references/bridge.md) · [Chart layout](skills/waterfall-chart-brief/references/layout.md)

The Oria PowerPoint web add-in inserts the selected design as a picture. Use a supported Microsoft 365 desktop version to work with editable elements in PowerPoint. The separately installed Claude and ChatGPT connectors can export an editable PowerPoint file. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

## FAQ

<details>
<summary>What does a waterfall chart show?</summary>

It shows how a starting value moves as positive and negative changes add to the running balance. Starting, checkpoint and final totals can be anchored at zero. [Microsoft's waterfall chart guide](https://support.microsoft.com/en-us/excel/create-a-waterfall-chart)

</details>

<details>
<summary>How do I calculate the ending balance in a bridge?</summary>

Start with the opening value and apply the signed changes in chart order. Compare the calculated balance with a reported checkpoint or closing total as you reach it. In this example, 100.00 plus 25.25 minus 12.50 plus 9.25 minus 2.00 equals 120.00. [Data check](examples/data-check.md)

</details>

<details>
<summary>Why is a subtotal a separate bar?</summary>

It displays the running amount at a point in the sequence. A checkpoint of 112.75 can be drawn from zero without adding 112.75 to the rest of the bridge. In Office, select the individual point and choose Set as Total. [Microsoft's waterfall chart guide](https://support.microsoft.com/en-us/excel/create-a-waterfall-chart)

</details>

<details>
<summary>Can a waterfall chart cross zero?</summary>

Yes. A change can have endpoints on opposite sides of zero. Use both signed endpoints and keep the zero baseline visible. [Chart layout](skills/waterfall-chart-brief/references/layout.md)

</details>

<details>
<summary>How can I use this brief in a PowerPoint slide?</summary>

Use the approved endpoints, signs and sources to construct the chart in PowerPoint, or share the reviewed brief through Oria’s separately installed connector to design the slide. Inspect the actual output against the brief. [PowerPoint charts](https://support.microsoft.com/en-us/powerpoint/training/use-charts-and-graphs-in-your-presentation) · [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

</details>

## Sponsor <a href="https://www.oria.one/">Oria</a>

Use or share the skills under MIT, or open an issue with synthetic inputs if you find a problem. For hosted slide design and PowerPoint export, see [Oria](https://www.oria.one/).

## Contributing

Include a small synthetic bridge or Ready audit and describe expected and observed behavior. Run the [offline tests](tests/README.md) before opening a pull request.

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://www.oria.one/">Oria</a> repositories

- [Oria Marimekko Chart Claude Skills](https://github.com/ArsenOria/oria-marimekko-chart-skills) — Check a variable-width stacked chart and prepare a sourced chart brief.
- [Oria Consulting Slides Claude Skills](https://github.com/ArsenOria/oria-consulting-slides-skills) — Review the action title, layout and supporting evidence for your chart slide.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://www.oria.one/">Oria</a> · <a href="https://www.oria.one/docs">Help Center</a></p>
