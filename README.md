# AFE Leaks Plugin for Google Antigravity

Official **AFE Leaks** plugin for Google Antigravity (App, CLI, IDE extensions, and Remote Agents). Connects your AI agent to proprietary US upstream AFE & Actual well costs, real-time D&C + Facilities well cost modeling, partner AFE repricing, oilfield macro & unit-rate cost indices, US & Canadian (Alberta + British Columbia) well/production/EUR databases, lease-level price realization & netbacks, and standardized SEC/XBRL financials.

## What's Bundled

- **Hosted Streamable HTTP MCP Server (`https://mcp.afeleaks.com/mcp`)**:
  - **46 MCP Tools**:
    - *US Well Costs, Modeling & Operations (24 tools)*: `query_well_costs`, `estimate_well_cost` (`mode="estimate"` & `mode="reprice"`), `query_cost_indices`, `compare_costs`, `query_cost_details`, `query_vendor_costs`, `query_well_day_costs`, `search_operators`, `search_wells`, `lookup_well`, `create_well_dossier`, `get_basin_info`, `query_production`, `query_well_eur`, `build_type_curve`, `query_well_tests`, `query_formations`, `query_casing`, `query_surveys`, `query_well_locations`, `query_dataverse_wells`, `query_dataverse_permits`, `query_completion_metrics`, `query_completion_raw`
    - *SEC Financials, Reserves, Hedges, Credit & Vault RAG (15 tools)*: `create_corporate_profile`, `query_financials`, `list_financial_metrics`, `query_financial_reserves`, `query_operational_metrics`, `query_price_realization`, `query_property_metrics`, `query_cost_disclosures`, `query_guidance_metrics`, `query_credit_metrics`, `query_hedges`, `query_executive_comp_incentives`, `query_vault_knowledge`, `search_xbrl_companies`, `query_xbrl_raw`
    - *Canada — Alberta & British Columbia (6 tools)*: `search_canada_wells`, `lookup_canada_well`, `query_canada_production`, `query_canada_well_eur`, `query_canada_technical`, `query_canada_reservoirs`
    - *Account & Metering (1 free utility tool)*: `get_mcp_credit_balance`
  - **11 Read-Only MCP Resources** (free context: routing guide, dataset/schema catalogs, Canada guide, hybrid cost-calculator methodology, and credit usage rules)
  - **5 Analyst Workflow Prompts** (`benchmark_or_estimate_afe`, `well_dossier`, `type_curve_eur_benchmark`, `corporate_profile_memo`, `permit_activity_report`)
- **Domain Skill (`using-afe-leaks-mcp` / `/using-afe-leaks-mcp`)**:
  - Enforces strict denominator, unit, dedupe, attribution, interactive engineering Q&A (`estimate_well_cost`), US-vs-Canada universe separation, and Tier-1 SEC provenance rules so agent answers stay free of silent truncation or unit errors.

## Installation & Setup

### From the Antigravity Marketplace (Once Published)

```bash
agy plugin install afe-leaks@antigravity-plugins-partners
```

Or open `antigravity://customizations/marketplaces/antigravity-plugins-partners/plugins/afe-leaks` in the Antigravity App.

### Direct Install from GitHub

```bash
agy plugin install https://github.com/AFE-Leaks-Org/afeleaks-plugin
```

### Configuring Your API Key

1. Log in at [afeleaks.com](https://afeleaks.com) and create an MCP API key (`afe_...`) at **[afeleaks.com/api-login](https://afeleaks.com/api-login)**.
2. In Antigravity, open **Customizations > Installed > AFE Leaks** (or run `/plugin` in the CLI) and toggle the plugin on.
3. Paste your `afe_...` key into the **AFE Leaks API Key** prompt.

Full API and MCP documentation is available at **[afeleaks.com/api-documentation](https://afeleaks.com/api-documentation)**.

## License

This plugin configuration bundle is licensed under the [MIT License](./LICENSE). Access to the hosted AFE Leaks MCP API (`https://mcp.afeleaks.com`) and underlying proprietary datasets requires an active AFE Leaks subscription and is governed by the [AFE Leaks Terms of Service](https://afeleaks.com).
