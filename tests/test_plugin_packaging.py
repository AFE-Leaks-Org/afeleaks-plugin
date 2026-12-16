"""Offline checks for the shared plugin package."""
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class PluginPackaging(unittest.TestCase):
    def test_marketplaces_install_the_same_root(self):
        base = load("plugin.json")
        for client, catalog in [
            ("codex", ".agents/plugins/marketplace.json"),
            ("claude", ".claude-plugin/marketplace.json"),
        ]:
            with self.subTest(client=client):
                manifest = load(f".{client}-plugin/plugin.json")
                marketplace = load(catalog)
                self.assertEqual(marketplace["name"], "afe-leaks-org")
                entry, = marketplace["plugins"]
                self.assertEqual(entry["name"], base["name"])
                for key in ("name", "version"):
                    self.assertEqual(manifest[key], base[key])
                source = entry["source"]
                if client == "codex":
                    self.assertEqual(source["source"], "local")
                    source = source["path"]
                self.assertEqual(source, "./")
                skills = ROOT / manifest.get("skills", "skills")
                self.assertTrue((skills / "using-afe-leaks-mcp/SKILL.md").is_file())

    def test_remote_authentication(self):
        config = load(".codex-plugin/plugin.json")["mcpServers"]
        codex = load(config)["mcpServers"]["afe-leaks"]
        claude = load(".claude-plugin/plugin.json")["mcpServers"]["afe-leaks"]
        google = load("mcp_config.json")["mcpServers"]["mcp"]
        self.assertEqual(codex["url"], google["url"])
        self.assertEqual(claude["url"], google["url"])
        self.assertEqual(claude["type"], "http")
        self.assertEqual(codex["bearer_token_env_var"], "AFELEAKS_API_KEY")
        for server in (google, claude):
            self.assertEqual(server["headers"]["Authorization"], "Bearer ${AFELEAKS_API_KEY}")
