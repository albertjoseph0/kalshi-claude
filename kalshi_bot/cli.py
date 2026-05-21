import argparse
import asyncio
import json
import sys

from kalshi_bot.config import Settings
from kalshi_bot.engine import BotEngine


def _json_dumps(obj: object) -> str:
    return json.dumps(obj, indent=2, sort_keys=True, default=str)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="kalshi-bot")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("print-config", help="Print parsed config (redacted).")

    run = sub.add_parser("run", help="Run bot (WebSocket + REST).")
    run.add_argument("--tickers", nargs="+", required=True, help="Market tickers to trade.")

    args = parser.parse_args(argv)

    if args.cmd == "print-config":
        settings = Settings.load(validate=False)
        print(_json_dumps(settings.redacted().to_dict()))
        return 0

    if args.cmd == "run":
        settings = Settings.load(validate=True)
        engine = BotEngine(settings=settings, tickers=args.tickers)
        asyncio.run(engine.run())
        return 0

    print(f"Unknown command: {args.cmd}", file=sys.stderr)
    return 2
