from __future__ import annotations

import argparse
import asyncio
import json
import os
import re
import signal
import socket
import sys
from datetime import datetime, timezone
from pathlib import Path

from .benchmark import (
    DEFAULT_CHAINLINK_BTC_USD_FEED,
    DEFAULT_POLYGON_RPC,
    RunConfig,
    parse_rpc_endpoint,
    run_benchmark,
    safe_config_dict,
    write_result_files,
)


def _safe_name(value: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_.-]+", "-", value).strip("-._")
    return cleaned or "node"


def _load_dotenv() -> None:
    project_env = Path(__file__).resolve().parents[1] / ".env"
    current_env = Path.cwd() / ".env"
    env_path = current_env if current_env.is_file() else project_env
    if not env_path.is_file():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[7:].strip()
        if "=" not in line:
            continue
        name, value = line.split("=", 1)
        name = name.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
            value = value[1:-1]
        if name:
            os.environ.setdefault(name, value)


def _environment_rpc_endpoints() -> list[tuple[str, str]]:
    value = os.environ.get("POLYGON_RPC_URLS", "").strip()
    if not value:
        return []
    endpoints = []
    for item in value.split(","):
        endpoints.append(parse_rpc_endpoint(item.strip()))
    return endpoints


def _environment_tokens() -> list[str]:
    return [item.strip() for item in os.environ.get("POLYMARKET_TOKEN_IDS", "").split(",") if item.strip()]


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m network_benchmark",
        description="Read-only latency benchmark for Polymarket, Binance, and Polygon.",
    )
    parser.add_argument("--hours", type=float, default=24, help="Run length in hours. Default: 24.")
    parser.add_argument("--interval", type=float, default=5, help="REST and RPC probe interval in seconds. Default: 5.")
    parser.add_argument("--timeout", type=float, default=5, help="HTTP and WebSocket connect timeout in seconds.")
    parser.add_argument("--output", type=Path, default=Path("benchmark_results"), help="Results root directory.")
    parser.add_argument("--node-label", default=socket.gethostname(), help="Name used when comparing VPS runs.")
    parser.add_argument("--public", action="store_true", help="Run without account authentication.")
    parser.add_argument(
        "--account-address", default=os.environ.get("POLYMARKET_SIGNER_ADDRESS"),
        help="Signer address for the read-only CLOB close-only check.",
    )
    parser.add_argument(
        "--rpc-url",
        action="append",
        default=[],
        metavar="NAME=HTTPS_URL",
        help="Polygon RPC endpoint. Repeat to compare providers.",
    )
    parser.add_argument(
        "--chainlink-feed-address",
        default=os.environ.get("CHAINLINK_BTC_USD_FEED", DEFAULT_CHAINLINK_BTC_USD_FEED),
        help="Polygon Chainlink BTC/USD aggregator address.",
    )
    parser.add_argument(
        "--token-id",
        action="append",
        default=[],
        help="Optional CLOB asset token ID. Repeat to add IDs when Gamma discovery is unavailable.",
    )
    return parser


def _credentials_from_environment() -> tuple[str, str, str] | None:
    values = (
        os.environ.get("POLYMARKET_API_KEY", "").strip(),
        os.environ.get("POLYMARKET_API_SECRET", "").strip(),
        os.environ.get("POLYMARKET_API_PASSPHRASE", "").strip(),
    )
    if all(values):
        return values
    return None


def run_main(argv: list[str] | None = None) -> None:
    _load_dotenv()
    parser = _build_parser()
    args = parser.parse_args(argv)
    if args.hours <= 0:
        parser.error("--hours must be greater than zero")
    if args.interval < 1:
        parser.error("--interval must be at least 1 second")
    if args.timeout <= 0:
        parser.error("--timeout must be greater than zero")
    if args.account_address and not re.fullmatch(r"0x[0-9a-fA-F]{40}", args.account_address):
        parser.error("--account-address must be a 20-byte signer address")

    try:
        endpoints = _environment_rpc_endpoints() + [parse_rpc_endpoint(value) for value in args.rpc_url]
    except ValueError as error:
        parser.error(str(error))
    if not endpoints:
        endpoints = [("polygon_public", DEFAULT_POLYGON_RPC)]
    labels = [label for label, _ in endpoints]
    if len(labels) != len(set(labels)):
        parser.error("Polygon RPC labels must be unique")

    node_label = args.node_label.strip() or socket.gethostname()
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output = args.output / f"{timestamp}-{_safe_name(node_label)}"
    tokens = list(dict.fromkeys(_environment_tokens() + args.token_id))
    config = RunConfig(
        hours=args.hours,
        interval=args.interval,
        timeout=args.timeout,
        output=output,
        node_label=node_label,
        rpc_endpoints=endpoints,
        chainlink_feed=args.chainlink_feed_address,
        token_overrides=tokens,
        account_address=args.account_address,
    )
    credentials = None if args.public else _credentials_from_environment()
    safe_config = safe_config_dict(config)
    safe_config["user_websocket_enabled"] = credentials is not None

    print(f"Benchmark node: {node_label}")
    print(f"Requested duration: {args.hours:g} hours")
    print(f"Results directory: {output.resolve()}")
    print("No order submission, cancellation, or transaction broadcast will be performed.", flush=True)

    async def run_until_duration_or_signal():
        stop_event = asyncio.Event()
        loop = asyncio.get_running_loop()
        installed_signals = []
        for signal_name in ("SIGINT", "SIGTERM"):
            signal_value = getattr(signal, signal_name, None)
            if signal_value is None:
                continue
            try:
                loop.add_signal_handler(signal_value, stop_event.set)
                installed_signals.append(signal_value)
            except (NotImplementedError, RuntimeError):
                continue
        try:
            return await run_benchmark(config, credentials, stop_event)
        finally:
            for signal_value in installed_signals:
                loop.remove_signal_handler(signal_value)

    summary = asyncio.run(run_until_duration_or_signal())
    if summary["duration_hours_requested"] > 0:
        expected_seconds = summary["duration_hours_requested"] * 3600
        actual_start = datetime.fromisoformat(summary["started_at_utc"])
        actual_end = datetime.fromisoformat(summary["finished_at_utc"])
        if (actual_end - actual_start).total_seconds() + 1 < expected_seconds:
            print("Benchmark stopped before the requested duration. Saving collected results.", flush=True)
    write_result_files(output, summary, safe_config)
    print(f"Summary: {(output / 'report.md').resolve()}")
    print(f"Raw samples: {(output / 'samples.jsonl').resolve()}")


def main() -> None:
    arguments = sys.argv[1:]
    if arguments and arguments[0] == "compare":
        from .compare import compare_main

        compare_main(arguments[1:])
        return
    run_main(arguments)
