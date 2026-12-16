# AFE Leaks Plugin for Codex, Claude Code and Google Antigravity

Official **AFE Leaks** plugin for Codex, Claude Code and Google Antigravity. Connects your AI agent to proprietary US upstream AFE & Actual well costs, real-time D&C + Facilities well cost modeling, partner AFE repricing, oilfield macro & unit-rate cost indices, US & Canadian (Alberta + British Columbia) well/production/EUR databases, lease-level price realization & netbacks, and standardized SEC/XBRL financials.

## What's Bundled

- **Hosted Streamable HTTP MCP Server (`https://mcp.afeleaks.com/mcp`)**:
  - **46 MCP Tools**:
    - *US Well Costs, Modeling & Operations (24 tools)*: `query_well_costs`, `estimate_well_cost` (`mode="estimate"` & `mode="reprice"`), `query_cost_indices`, `compare_costs`, `query_cost_details`, `query_vendor_costs`, `query_well_day_costs`, `search_operators`, `search_wells`, `lookup_well`, `create_well_dossier`, `get_basin_info`, `query_production`, `query_well_eur`, `build_type_curve`, `query_well_tests`, `query_formations`, `query_casing`, `query_surveys`, `query_well_locations`, `query_dataverse_wells`, `query_dataverse_permits`, `query_completion_metrics`, `query_completion_raw`
    - *SEC Financials, Reserves, Hedges, Credit & Vault RAG (15 tools)*: `create_corporate_profile`, `query_financials`, `list_financial_metrics`, `query_financial_reserves`, `query_operational_metrics`, `query_price_realization`, `query_property_metrics`, `query_cost_disclosures`, `query_guidance_metrics`, `query_credit_metrics`, `query_hedges`, `query_executive_comp_incentives`, `query_vault_knowledge`, `search_xbrl_companies`, `query_xbrl_raw`
    - *Canada — Alberta & British Columbia (6 tools)*: `search_canada_wells`, `lookup_canada_well`, `query_canada_production`, `query_canada_well_eur`, `query_canada_technical`, `query_canada_reservoirs`
    - *Account & Metering (1 free utility tool)*: `get_mcp_credit_balance`
  - **11 Read-Only MCP Resources** (free context: routing guide, dataset/schema catalogs, Canada guide, hybrid cost-calculator methodology, and credit usage rules)
  - **6 Analyst Workflow Prompts** (`benchmark_or_estimate_afe`, `well_dossier`, `type_curve_eur_benchmark`, `corporate_profile_memo`, `permit_activity_report`, `audit_reserves_database`)
- **Domain Skill (`using-afe-leaks-mcp`)**:
  - Enforces strict denominator, unit, dedupe, attribution, interactive engineering Q&A (`estimate_well_cost`), US-vs-Canada universe separation, and Tier-1 SEC provenance rules so agent answers stay free of silent truncation or unit errors.

## Reserves diligence without uploading a database

`audit_reserves_database` is a workflow prompt, not a hosted audit tool or
file reader. The inventory above describes the coordinated release; check
what your server actually lists. In Antigravity, Codex, Claude or another
MCP client, select the prompt if available. Otherwise use the
[skill instructions](skills/using-afe-leaks-mcp/SKILL.md#reserves-audit)
in ordinary chat.

- **Summary-only:** “Review a late-life PDP case with flat LOE/BOE. What
  might be missing? No external queries.” Use only approved, de-identified
  context. A useful finding is “Requires review: fixed monthly costs may
  persist as volumes decline. Request a fixed/variable breakdown.” That's
  not proof of understatement or a quantified PV-10 change.
- **Optional local review:** On your own trusted machine, from a separate
  `econ_modeler` checkout containing the companion, follow its Python setup
  and run `python -m reserves_audit --help`. The plugin does not install or
  run it. For normalized JSON, an example local command is
  `python -m reserves_audit INPUT.json --output NEW.json --scenario BASE`.
  Use an exact scenario and a fresh private output path. Native ARIES,
  PHDWin, spreadsheets and statements require separate validated preparation;
  don't pass them to this CLI. If unavailable, stay summary-only.
- **Follow-up:** “For finding ID F-01, which period and denominator support
  that comparison? What would resolve it?” Use a reviewed, redacted excerpt
  with the same case and ID. Don't assume the server remembers a report.

Never upload files or paste raw assumptions, identifiers, paths or deal
names. Keep inputs and reports outside chat, logs, sync and Git. A remote
agent is not your workstation. The AI provider may see chat, tool arguments
and results; MCP receives prompt arguments and any tool requests. Use only
generic prompt arguments. For no network use, work offline without MCP or
hosted chat.

Benchmarking is **opt-in**. Review the exact minimal public filters and
approve the proposed calls first. Check `get_mcp_credit_balance` (free)
before paid calls. Existing tools, subscription restrictions and credit
rules apply; more pages or retries may cost more. Compare results locally.
Corporate disclosures aren't property actuals; missing evidence isn't zero.
No vendor parity or independent valuation is implied.

## Installation & Setup

Choose one client below. Each plugin bundles the hosted MCP connection and the same
[research skill](skills/using-afe-leaks-mcp/SKILL.md). If you already have AFE Leaks
configured separately, use the standalone skill option below or disable duplicate
connections and skills before using the plugin.

### Codex and Claude Code credentials

Make your [AFE Leaks MCP API key](https://afeleaks.com/api-login) available as
`AFELEAKS_API_KEY` in the environment that launches the client. Use the raw key
without a Bearer prefix. Keep it out of chat, shell history and repository files.
Restart the client after changing its environment.

### Codex

```sh
codex plugin marketplace add AFE-Leaks-Org/afeleaks-plugin
codex plugin add afe-leaks@afe-leaks-org
codex mcp list
```

Check that `afe-leaks` is enabled. Start a new session and select the AFE Leaks
skill from the skills menu.

### Claude Code

```sh
claude plugin marketplace add AFE-Leaks-Org/afeleaks-plugin
claude plugin install afe-leaks@afe-leaks-org
claude plugin list
```

Start a new session, check the server in `/mcp` and invoke `/afe-leaks:using-afe-leaks-mcp`.
These instructions target Claude Code. Adding a connector in Claude.ai is a separate setup.

For either CLI, ask “Check my AFE Leaks credit balance” to verify authentication for free.

### Google Antigravity

#### From the Antigravity Marketplace (Once Published)

```bash
agy plugin install afe-leaks@antigravity-plugins-partners
```

Or open `antigravity://customizations/marketplaces/antigravity-plugins-partners/plugins/afe-leaks` in the Antigravity App.

#### Direct Install from GitHub

```bash
agy plugin install https://github.com/AFE-Leaks-Org/afeleaks-plugin
```

#### Configuring Your API Key

1. Log in at [afeleaks.com](https://afeleaks.com) and create an MCP API key (`afe_...`) at **[afeleaks.com/api-login](https://afeleaks.com/api-login)**.
2. In Antigravity, open **Customizations > Installed > AFE Leaks** (or run `/plugin` in the CLI) and toggle the plugin on.
3. Paste your `afe_...` key into the **AFE Leaks API Key** prompt.

Full API and MCP documentation is available at **[afeleaks.com/api-documentation](https://afeleaks.com/api-documentation)**.

### Codex skill only (existing MCP connection)

With the [AFE Leaks MCP connection](https://afeleaks.com/api-documentation/) already configured, copy
[`skills/using-afe-leaks-mcp/`](skills/using-afe-leaks-mcp/) into `~/.agents/skills/` for personal use
or `.agents/skills/` in one project. Start a new session and select `$using-afe-leaks-mcp`.
The skill provides instructions only. It does not configure credentials or connect to the server.

If you already installed the [website companion](https://afeleaks.com/skills/afeleaks-mcp.md)
as `afe-leaks-mcp`, choose one copy to avoid overlapping instructions.
This bundle retains the Antigravity command name and additional reserves audit guidance.

## License

This plugin configuration bundle is licensed under the [MIT License](./LICENSE). Access to the hosted AFE Leaks MCP API (`https://mcp.afeleaks.com`) and underlying proprietary datasets requires an active AFE Leaks subscription and is governed by the [AFE Leaks Terms of Service](https://afeleaks.com).
