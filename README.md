# parrot-ops-exploration-20260613

This repo is a learning experiment by Steven Li based on [SumrainChan/parrot-ops](https://github.com/SumrainChan/parrot-ops).

It is not affiliated with the original project. It records one day's experiment with the codebase.

## What's different from upstream

- Added a `setup` subcommand to `parrot-mcp` that prints a valid `mcp.json` configuration to stdout. The user can copy-paste it into their Claude configuration file. (`parrot-mcp/src/parrot_mcp/cli.py`)
- Added a unit test (`parrot-mcp/tests/test_cli_setup.py`) that calls `_generate_setup` and validates the JSON output contains the expected keys (`mcpServers`, `parrot-mcp`, correct command and args).
- Modified one existing file and added one test file. Delta: roughly +50 lines of Python.

## Status

This repo is not maintained. Issues filed here will not be addressed. If you want the maintained version of the project, use [the upstream repo](https://github.com/SumrainChan/parrot-ops).

If something here is useful, port it upstream yourself or open an issue on the upstream repo with a link to this work.



## License

No upstream license file was detected.

## Upstream attribution

Original project: SumrainChan/parrot-ops
Upstream commit at fork time: 1dac208150389967dcac059122bb72025cb2f87f
