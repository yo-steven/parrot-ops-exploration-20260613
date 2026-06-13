import json
import sys
import unittest
from io import StringIO

from parrot_mcp.cli import _generate_setup


class TestSetupCommand(unittest.TestCase):
    def test_setup_output(self):
        """Test that setup command prints valid mcp.json configuration."""
        # Capture stdout and stderr
        from argparse import Namespace
        args = Namespace(agent_url="http://test:9090", mcp_command="parrot-mcp")
        out = StringIO()
        err = StringIO()
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        sys.stdout = out
        sys.stderr = err
        try:
            _generate_setup(args)
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr

        output = out.getvalue().strip()
        # Parse JSON
        config = json.loads(output)
        self.assertIn("mcpServers", config)
        self.assertIn("parrot-mcp", config["mcpServers"])
        server_config = config["mcpServers"]["parrot-mcp"]
        self.assertEqual(server_config["command"], "parrot-mcp")
        self.assertIn("--agent", server_config["args"])
        self.assertIn("http://test:9090", server_config["args"])


if __name__ == "__main__":
    unittest.main()
