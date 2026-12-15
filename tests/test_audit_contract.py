"""Offline distribution checks, not a simulation of an MCP client."""
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / 'README.md').read_text(encoding='utf-8')
SKILL = (ROOT / 'skills/using-afe-leaks-mcp/SKILL.md').read_text(encoding='utf-8')
PROMPT = 'audit_reserves_database'


class AuditContract(unittest.TestCase):
    def test_hosted_inventory(self):
        tools, rest = README.split('11 Read-Only MCP Resources')
        self.assertIn('46 MCP Tools', tools)
        names = re.findall(r'`([a-z_]+)`', tools)
        self.assertEqual(len(names), 46)
        self.assertEqual(len(set(names)), 46)
        self.assertNotIn(PROMPT, names)
        prompts = rest.split('6 Analyst Workflow Prompts')[1].splitlines()[0]
        self.assertCountEqual(re.findall(r'`([a-z_]+)`', prompts), [
            'benchmark_or_estimate_afe', 'well_dossier', 'type_curve_eur_benchmark',
            'corporate_profile_memo', 'permit_activity_report', PROMPT])
        server = json.loads((ROOT / 'mcp_config.json').read_text())['mcpServers']
        self.assertEqual(list(server), ['mcp'])
        self.assertTrue(server['mcp']['url'] == 'https://mcp.afeleaks.com/mcp')
        self.assertNotIn('command', list(server['mcp']))

    def test_entry_points(self):
        manifest = json.loads((ROOT / 'plugin.json').read_text())
        starters = [s for s in manifest['suggestedPrompts'] if PROMPT in s]
        self.assertEqual(len(starters), 1)
        self.assertIn('summary-only', starters[0].lower())
        self.assertIn('reserves', SKILL.split('---')[1])
        for text in (README, SKILL):
            for term in (PROMPT, 'summary-only', 'econ_modeler',
                         'python -m reserves_audit --help', 'finding ID',
                         'Never upload', 'AI provider', 'get_mcp_credit_balance'):
                with self.subTest(term=term, document=text.splitlines()[0]):
                    self.assertTrue(term in ' '.join(text.split()), term)

    def test_audit_precedes_general_tool_routing(self):
        before = SKILL.split('## Start a research workflow')[0]
        audit = ' '.join(before.partition('## Reserves audit')[2].split())
        for term in ('No tool calls', 'explicit approval', 'insufficient evidence',
                     'PV-10', 'Never upload', 'get_mcp_credit_balance',
                     'query_price_realization', 'query_operational_metrics',
                     'query_well_costs', 'query_production', '_usage'):
            with self.subTest(term=term):
                self.assertIn(term, audit)
        routes = SKILL.split('## Tool-routing quick reference')[1].split('## Well-data')[0]
        self.assertIn(f'`{PROMPT}` prompt', routes)
