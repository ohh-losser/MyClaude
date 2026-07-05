from __future__ import annotations

import argparse
import sys

from cat_claude.cli.commands.ping import cmd_ping
from cat_claude.core.config import get_config


# CLI 主入口：解析命令行参数并分发到对应子命令
def main() -> None:
    parser = argparse.ArgumentParser(prog="cat", description="CatClaude CLI")
    parser.add_argument("--version", action="store_true", help="Print version and exit")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("ping", help="Ping the core daemon")

    args = parser.parse_args()

    if args.version:
        from cat_claude import __version__
        print(f"cat {__version__}")
        return

    config = get_config()

    if args.command == "ping":
        cmd_ping(config)
    else:
        parser.print_help()
        sys.exit(1)
