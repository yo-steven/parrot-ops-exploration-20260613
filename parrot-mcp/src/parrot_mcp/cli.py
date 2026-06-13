import argparse
import json
import sys

from .server import MCPServer


def main():
    parser = argparse.ArgumentParser(
        description="Parrot MCP — MCP server for Parrot Ops Skill execution",
        prog="parrot-mcp",
    )
    parser.add_argument("--agent", "-a", default="http://127.0.0.1:9090",
                        help="parrot-agent base URL (default: http://127.0.0.1:9090)")
    parser.add_argument("--skill-dir", "-s", default="",
                        help="Local skill directory (fallback if agent has no skills API)")
    parser.add_argument("--sse", action="store_true",
                        help="Use SSE transport instead of stdio")
    parser.add_argument("--port", "-p", type=int, default=9091,
                        help="SSE listen port (default: 9091)")

    subparsers = parser.add_subparsers(dest="command", help="Sub-commands")
    setup_parser = subparsers.add_parser("setup", help="Generate mcp.json configuration for Claude")
    setup_parser.add_argument("--agent-url", default="http://127.0.0.1:9090",
                              help="parrot-agent URL for the MCP server")
    setup_parser.add_argument("--mcp-command", default="parrot-mcp",
                              help="Command to start parrot-mcp (default: parrot-mcp)")

    args = parser.parse_args()

    if args.command == "setup":
        _generate_setup(args)
        return

    if args.sse:
        print(f"[parrot-mcp] SSE mode not yet implemented.", file=sys.stderr)
        sys.exit(1)

    server = MCPServer(agent_url=args.agent, skill_dir=args.skill_dir)
    server.run()


def _generate_setup(args):
    """Print mcp.json configuration for Claude."""
    config = {
        "mcpServers": {
            "parrot-mcp": {
                "command": args.mcp_command,
                "args": ["--agent", args.agent_url],
                "env": {}
            }
        }
    }
    print(json.dumps(config, indent=2))
    print("\nCopy the above JSON into your Claude mcp.json file.", file=sys.stderr)


if __name__ == "__main__":
    main()
