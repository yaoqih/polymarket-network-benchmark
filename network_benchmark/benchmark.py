from __future__ import annotations

import asyncio
import http.client
import json
import math
import platform
import random
import socket
import ssl
import subprocess
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

import websockets

from .probes import ClobProbe, MakerWorkload, account_status


CLOB_BASE = "https://clob.polymarket.com"
GAMMA_BASE = "https://gamma-api.polymarket.com"
POLYMARKET_MARKET_WS = "wss://ws-subscriptions-clob.polymarket.com/ws/market"
POLYMARKET_USER_WS = "wss://ws-subscriptions-clob.polymarket.com/ws/user"
BINANCE_TRADE_WS = "wss://stream.binance.com:9443/ws/btcusdt@trade"
BINANCE_TRADE_443_WS = "wss://stream.binance.com:443/ws/btcusdt@trade"
BINANCE_BACKUP_TRADE_WS = "wss://data-stream.binance.vision/ws/btcusdt@trade"
BINANCE_BOOKTICKER_WS = "wss://stream.binance.com:9443/ws/btcusdt@bookTicker"
DEFAULT_POLYGON_RPC = "https://polygon-rpc.com"
POLYMARKET_GEOBLOCK_URL = "https://polymarket.com/api/geoblock"
DEFAULT_CHAINLINK_BTC_USD_FEED = "0xc907E116054Ad103354f2D350FD2514433D57F6f"
LATEST_ROUND_DATA_SELECTOR = "0xfeaf968c"
DECIMALS_SELECTOR = "0x313ce567"


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def host_label(url: str) -> str:
    parsed = urlsplit(url)
    return parsed.hostname or "unknown-host"


def _get_http(url: str, timeout: float, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    """Make a direct HTTPS request and time DNS, TCP, TLS, and response stages."""
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname:
        raise ValueError("Only HTTPS endpoints are supported")

    hostname = parsed.hostname
    port = parsed.port or 443
    request_path = parsed.path or "/"
    if parsed.query:
        request_path = f"{request_path}?{parsed.query}"
    method = "POST" if payload is not None else "GET"
    body = json.dumps(payload, separators=(",", ":")).encode() if payload is not None else None
    headers = {"User-Agent": "polymarket-network-benchmark/0.1", "Accept": "application/json"}
    if body is not None:
        headers["Content-Type"] = "application/json"

    total_start = time.perf_counter()
    timings: dict[str, float] = {}
    sock: socket.socket | None = None
    connection: http.client.HTTPSConnection | None = None
    try:
        stage_start = time.perf_counter()
        addresses = socket.getaddrinfo(hostname, port, type=socket.SOCK_STREAM)
        timings["dns_ms"] = (time.perf_counter() - stage_start) * 1000
        last_error: OSError | None = None
        for family, socktype, proto, _, sockaddr in addresses:
            candidate = socket.socket(family, socktype, proto)
            candidate.settimeout(timeout)
            stage_start = time.perf_counter()
            try:
                candidate.connect(sockaddr)
                sock = candidate
                timings["tcp_ms"] = (time.perf_counter() - stage_start) * 1000
                break
            except OSError as error:
                candidate.close()
                last_error = error
        if sock is None:
            raise last_error or OSError("No reachable address")

        stage_start = time.perf_counter()
        tls_sock = ssl.create_default_context().wrap_socket(sock, server_hostname=hostname)
        timings["tls_ms"] = (time.perf_counter() - stage_start) * 1000
        sock = None

        connection = http.client.HTTPSConnection(hostname, port, timeout=timeout)
        connection.sock = tls_sock
        stage_start = time.perf_counter()
        connection.request(method, request_path, body=body, headers=headers)
        response = connection.getresponse()
        response_body = response.read(8_000_000)
        timings["http_response_ms"] = (time.perf_counter() - stage_start) * 1000
        timings["http_total_ms"] = (time.perf_counter() - total_start) * 1000
        decoded = response_body.decode("utf-8", errors="replace")
        return {
            "status": response.status,
            "headers": {key.lower(): value for key, value in response.getheaders()},
            "body": decoded,
            "timings": timings,
        }
    except Exception:
        timings["http_total_ms"] = (time.perf_counter() - total_start) * 1000
        raise
    finally:
        if connection is not None:
            connection.close()
        if sock is not None:
            sock.close()


def _json_response(result: dict[str, Any]) -> Any:
    if result["status"] < 200 or result["status"] >= 300:
        raise RuntimeError(f"HTTP {result['status']}")
    try:
        return json.loads(result["body"])
    except json.JSONDecodeError as error:
        raise RuntimeError("Response was not valid JSON") from error


def _parse_token_ids(market: dict[str, Any]) -> list[str]:
    values = market.get("clobTokenIds") or market.get("clob_token_ids") or []
    if isinstance(values, str):
        try:
            values = json.loads(values)
        except json.JSONDecodeError:
            values = []
    if not isinstance(values, list):
        values = []
    if not values and isinstance(market.get("tokens"), list):
        values = [token.get("token_id") or token.get("tokenId") for token in market["tokens"]]
    return [str(value) for value in values if value]


def _parse_market_ids(market: dict[str, Any]) -> list[str]:
    token_ids = _parse_token_ids(market)
    condition_id = market.get("conditionId") or market.get("condition_id")
    return [str(condition_id)] if condition_id and token_ids else []


def _discover_markets(data: Any) -> tuple[list[str], list[str]]:
    if not isinstance(data, list):
        return [], []
    tokens: list[str] = []
    markets: list[str] = []
    for market in data:
        if not isinstance(market, dict):
            continue
        slug = str(market.get("slug", "")).lower()
        question = str(market.get("question", "")).lower()
        is_btc = slug.startswith("btc-updown-5m-") or slug.startswith("btc-updown-15m-")
        is_btc = is_btc or (("bitcoin" in question or "btc" in question) and "up" in question and "down" in question)
        if not is_btc:
            continue
        tokens.extend(_parse_token_ids(market))
        markets.extend(_parse_market_ids(market))
    return list(dict.fromkeys(tokens)), list(dict.fromkeys(markets))


def _timestamp_ms(value: Any) -> float | None:
    if isinstance(value, (int, float)):
        numeric = float(value)
        if numeric > 1e17:
            return numeric / 1_000_000
        if numeric > 1e14:
            return numeric / 1_000
        if numeric > 1e11:
            return numeric
        if numeric > 1e8:
            return numeric * 1000
        return None
    if isinstance(value, str):
        try:
            numeric = float(value)
        except ValueError:
            try:
                parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
                return parsed.timestamp() * 1000
            except ValueError:
                return None
        return _timestamp_ms(numeric)
    return None


def _find_timestamp(payload: Any) -> float | None:
    candidates = ("T", "E", "timestamp", "ts", "event_time", "time")
    if isinstance(payload, dict):
        for key in candidates:
            if key in payload:
                parsed = _timestamp_ms(payload[key])
                if parsed is not None:
                    return parsed
        for value in payload.values():
            if isinstance(value, (dict, list)):
                parsed = _find_timestamp(value)
                if parsed is not None:
                    return parsed
    if isinstance(payload, list):
        for value in payload:
            parsed = _find_timestamp(value)
            if parsed is not None:
                return parsed
    return None


def _rpc_quantity(value: str) -> int:
    return int(value, 16)


def _signed_256(value: str) -> int:
    number = int(value, 16)
    if number >= 1 << 255:
        number -= 1 << 256
    return number


@dataclass
class MetricStats:
    unit: str
    capacity: int = 100_000
    count: int = 0
    failures: int = 0
    timeouts: int = 0
    values: list[float] = field(default_factory=list)
    minimum: float | None = None
    maximum: float | None = None
    total: float = 0.0
    over_100_ms: int = 0
    over_250_ms: int = 0
    rng: random.Random = field(default_factory=random.Random)

    def add(self, value: float | None, ok: bool, timeout: bool = False) -> None:
        if not ok or value is None or not math.isfinite(value):
            self.failures += 1
            self.timeouts += int(timeout)
            return
        self.count += 1
        self.total += value
        if self.unit == "ms":
            self.over_100_ms += value > 100
            self.over_250_ms += value > 250
        self.minimum = value if self.minimum is None else min(self.minimum, value)
        self.maximum = value if self.maximum is None else max(self.maximum, value)
        if len(self.values) < self.capacity:
            self.values.append(value)
        else:
            selected = self.rng.randrange(self.count)
            if selected < self.capacity:
                self.values[selected] = value

    def summary(self) -> dict[str, Any]:
        if not self.values:
            return {
                "unit": self.unit,
                "samples": 0,
                "failures": self.failures,
                "timeouts": self.timeouts,
            }
        ordered = sorted(self.values)

        def percentile(fraction: float) -> float:
            if len(ordered) == 1:
                return ordered[0]
            position = (len(ordered) - 1) * fraction
            lower = int(position)
            upper = min(lower + 1, len(ordered) - 1)
            weight = position - lower
            return ordered[lower] * (1 - weight) + ordered[upper] * weight

        return {
            "unit": self.unit,
            "samples": self.count,
            "quantile_sample_size": len(ordered),
            "failures": self.failures,
            "timeouts": self.timeouts,
            "min": self.minimum,
            "mean": self.total / self.count,
            "p50": percentile(0.50),
            "p90": percentile(0.90),
            "p95": percentile(0.95),
            "p99": percentile(0.99),
            "over_100_ms": self.over_100_ms,
            "over_250_ms": self.over_250_ms,
            "max": self.maximum,
        }


@dataclass
class RunConfig:
    hours: float
    interval: float
    timeout: float
    output: Path
    node_label: str
    rpc_endpoints: list[tuple[str, str]]
    chainlink_feed: str
    token_overrides: list[str]
    account_address: str | None = None


class Benchmark:
    def __init__(self, config: RunConfig):
        self.config = config
        self.started_at = utc_now()
        self.stats: dict[tuple[str, str], MetricStats] = {}
        self.samples_path = config.output / "samples.jsonl"
        self.write_queue: asyncio.Queue[dict[str, Any] | None] = asyncio.Queue(maxsize=20_000)
        self.market_tokens: list[str] = list(config.token_overrides)
        self.condition_ids: list[str] = []
        self.chainlink_decimals: dict[str, int] = {}
        self.server_clock_offsets_ms: dict[str, float] = {}
        self.clob_book_skip_recorded = False
        self.clob = ClobProbe(config.timeout)
        self.account_preflight = {"status": "not_configured"}
        self.active_markets: dict[str, tuple[list[str], float]] = {}
        self.market_discovery: dict[str, int] = {}
        self.market_ready: set[str] = set()
        self.workload = MakerWorkload()
        self.geoblock_latest: dict[str, Any] = {
            "status": "unknown",
            "checked_at_utc": None,
            "reason": "Check has not completed",
        }

    def record(
        self,
        service: str,
        metric: str,
        value: float | None,
        unit: str = "ms",
        ok: bool = True,
        error: str | None = None,
        details: dict[str, Any] | None = None,
        persist: bool = True,
    ) -> None:
        key = (service, metric)
        stats = self.stats.get(key)
        if stats is None:
            stats = self.stats[key] = MetricStats(unit=unit)
        stats.add(value, ok=ok, timeout=bool(error and "timeout" in error.lower()))
        if persist:
            row = {
                "timestamp_utc": utc_now(),
                "service": service,
                "metric": metric,
                "value": value,
                "unit": unit,
                "ok": ok,
            }
            if error:
                row["error"] = error[:240]
            if details:
                row["details"] = details
            try:
                self.write_queue.put_nowait(row)
            except asyncio.QueueFull:
                stats.failures += 1

    async def write_samples(self) -> None:
        with self.samples_path.open("w", encoding="utf-8") as handle:
            while True:
                row = await self.write_queue.get()
                if row is None:
                    break
                handle.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
                self.write_queue.task_done()
            handle.flush()

    async def _http_probe(self, service: str, url: str, payload: dict[str, Any] | None = None) -> dict[str, Any] | None:
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(_get_http, url, self.config.timeout, payload),
                timeout=self.config.timeout * 3,
            )
            for metric, value in result["timings"].items():
                self.record(service, metric, value, details={"host": host_label(url)})
            self.record(
                service,
                "http_status",
                float(result["status"]),
                unit="status",
                ok=200 <= result["status"] < 300,
                error=None if 200 <= result["status"] < 300 else f"HTTP {result['status']}",
                details={"host": host_label(url)},
            )
            return result
        except Exception as error:
            error_text = f"{type(error).__name__}: {error}"
            self.record(
                service,
                "http_total_ms",
                None,
                ok=False,
                error=error_text,
                details={"host": host_label(url)},
            )
            return None

    async def _probe_clob_time(self) -> None:
        request_started_ms = time.time() * 1000
        result = await self._http_probe("polymarket_clob", f"{CLOB_BASE}/time")
        if result is None:
            return
        request_finished_ms = time.time() * 1000
        try:
            data = _json_response(result)
            server_time = _timestamp_ms(data)
            if server_time is None:
                server_time = _timestamp_ms(data.get("time") if isinstance(data, dict) else None)
            if server_time is not None:
                offset = server_time - (request_started_ms + request_finished_ms) / 2
                self.record(
                    "polymarket_clob",
                    "server_clock_offset_estimate_ms",
                    offset,
                    details={"host": host_label(CLOB_BASE)},
                )
        except Exception as error:
            self.record("polymarket_clob", "time_parse_error", None, ok=False, error=str(error))

    async def _probe_binance_time(self) -> None:
        url = "https://api.binance.com/api/v3/time"
        request_started_ms = time.time() * 1000
        result = await self._http_probe("binance_spot_clock", url)
        if result is None:
            return
        request_finished_ms = time.time() * 1000
        try:
            data = _json_response(result)
            server_time = _timestamp_ms(data.get("serverTime") if isinstance(data, dict) else None)
            if server_time is not None:
                offset = server_time - (request_started_ms + request_finished_ms) / 2
                self.server_clock_offsets_ms["binance"] = offset
                self.record(
                    "binance_spot_clock",
                    "server_clock_offset_estimate_ms",
                    offset,
                    details={"host": host_label(url)},
                )
        except Exception as error:
            self.record("binance_spot_clock", "time_parse_error", None, ok=False, error=str(error))

    async def _probe_geoblock(self) -> None:
        checked_at = utc_now()
        result = await self._http_probe("polymarket_geoblock", POLYMARKET_GEOBLOCK_URL)
        if result is None:
            self.geoblock_latest = {
                "status": "unknown",
                "checked_at_utc": checked_at,
                "reason": "Geoblock endpoint request failed",
            }
            return
        try:
            data = _json_response(result)
            blocked = data.get("blocked") if isinstance(data, dict) else None
            if not isinstance(blocked, bool):
                raise ValueError("Geoblock response does not contain a boolean blocked field")
            country = data.get("country")
            region = data.get("region")
            self.geoblock_latest = {
                "status": "blocked" if blocked else "allowed",
                "checked_at_utc": checked_at,
                "country": country if isinstance(country, str) else None,
                "region": region if isinstance(region, str) else None,
                "reason": None,
            }
            self.record(
                "polymarket_geoblock",
                "region_allowed",
                0.0 if blocked else 1.0,
                unit="boolean",
                details={
                    "status": self.geoblock_latest["status"],
                    "country": self.geoblock_latest["country"],
                    "region": self.geoblock_latest["region"],
                    "checked_at_utc": checked_at,
                },
            )
        except Exception as error:
            self.geoblock_latest = {
                "status": "unknown",
                "checked_at_utc": checked_at,
                "reason": f"Could not interpret geoblock response: {type(error).__name__}",
            }
            self.record(
                "polymarket_geoblock",
                "region_check_error",
                None,
                unit="events",
                ok=False,
                error=f"{type(error).__name__}: {error}",
                details={"host": host_label(POLYMARKET_GEOBLOCK_URL)},
            )

    async def _probe_clob_book(self) -> None:
        if not self.market_tokens:
            if not self.clob_book_skip_recorded:
                self.record(
                    "polymarket_clob",
                    "book_probe_skipped",
                    None,
                    unit="events",
                    ok=False,
                    error="Waiting for Gamma BTC token discovery or POLYMARKET_TOKEN_IDS",
                )
                self.clob_book_skip_recorded = True
            return
        token_id = self.market_tokens[0]
        url = f"{CLOB_BASE}/book?token_id={token_id}"
        result = await self._http_probe("polymarket_clob", url)
        if result is not None:
            try:
                _json_response(result)
            except Exception as error:
                self.record("polymarket_clob", "book_response_error", None, ok=False, error=str(error))

    async def _probe_book_keepalive(self) -> None:
        if not self.market_tokens:
            return
        token = self.market_tokens[0]
        try:
            sample = await asyncio.to_thread(self.clob.book, token)
        except (OSError, http.client.HTTPException) as error:
            self.record("polymarket_book", "request_error", None, ok=False, error=type(error).__name__)
            return
        service = "polymarket_book_warm" if sample["reused"] else "polymarket_book_cold"
        status = sample["status"]
        details = {"http_status": status, "token": token}
        self.record(service, "headers_ms", sample["headers_ms"], ok=status == 200, details=details)
        self.record(service, "body_ms", sample["body_ms"], ok=status == 200, details=details)

    async def _probe_account(self, credentials) -> None:
        try:
            row = await asyncio.to_thread(
                account_status, self.config.timeout, self.config.account_address, credentials,
            )
            status = "unknown"
            if row["closed_only"] is not None:
                status = "close_only" if row["closed_only"] else "not_close_only"
            self.account_preflight = {**row, "status": status, "checked_at_utc": utc_now()}
        except Exception as error:
            self.account_preflight = {"status": "unknown", "error": type(error).__name__}

    async def _probe_clock(self) -> None:
        try:
            result = await asyncio.to_thread(
                subprocess.run, ["chronyc", "-c", "tracking"], capture_output=True, text=True, timeout=3,
            )
            row = result.stdout.strip().split(",")
            if result.returncode == 0 and len(row) == 14:
                self.record("system_clock", "system_offset_ms", float(row[4]) * 1000)
                self.record("system_clock", "root_dispersion_ms", float(row[11]) * 1000)
                return
        except (OSError, ValueError, subprocess.TimeoutExpired):
            pass
        self.record("system_clock", "chrony_unavailable", None, ok=False)

    async def _probe_gamma(self) -> None:
        now = int(time.time())
        urls = [
            f"{GAMMA_BASE}/markets/slug/btc-updown-{minutes}m-{now // (60 * minutes) * (60 * minutes)}"
            for minutes in (5, 15)
        ]
        try:
            results = await asyncio.gather(*(self._http_probe("polymarket_gamma", url) for url in urls))
            data = [_json_response(result) for result in results if result and 200 <= result["status"] < 300]
            tokens, markets = _discover_markets(data)
            if self.config.token_overrides:
                tokens = list(dict.fromkeys(self.config.token_overrides + tokens))
            self.market_tokens = tokens
            self.condition_ids = markets
            active = {}
            for market in data:
                end_ms = _timestamp_ms(market.get("endDate"))
                assets = _parse_token_ids(market)
                slug = market.get("slug")
                if slug and end_ms and len(assets) == 2 and market.get("acceptingOrders") is True:
                    active[slug] = (assets, end_ms)
                    self.market_discovery.setdefault(slug, time.time_ns())
            self.active_markets = active
            self.market_discovery = {slug: self.market_discovery[slug] for slug in active}
            self.market_ready.intersection_update(active)
            self.workload.books = {key: value for key, value in self.workload.books.items() if key in tokens}
            self.record(
                "polymarket_gamma",
                "active_btc_markets",
                float(len(markets)),
                unit="markets",
                details={"token_count": len(tokens)},
            )
        except Exception as error:
            self.record("polymarket_gamma", "market_discovery_error", None, ok=False, error=str(error))

    async def _probe_rpc(self, label: str, url: str, method: str, params: list[Any]) -> Any:
        result = await self._http_probe(
            f"polygon_rpc:{label}",
            url,
            {"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
        )
        if result is None:
            return None
        try:
            response = _json_response(result)
            if isinstance(response, dict) and response.get("error"):
                raise RuntimeError(str(response["error"])[:220])
            return response.get("result") if isinstance(response, dict) else None
        except Exception as error:
            self.record(
                f"polygon_rpc:{label}",
                f"{method}_error",
                None,
                ok=False,
                error=str(error),
                details={"host": host_label(url)},
            )
            return None

    async def _probe_rpc_endpoint(self, label: str, url: str) -> None:
        result = await self._probe_rpc(label, url, "eth_blockNumber", [])
        if result is not None:
            try:
                self.record(
                    f"polygon_rpc:{label}",
                    "eth_block_number",
                    float(_rpc_quantity(result)),
                    unit="block",
                    details={"host": host_label(url)},
                )
            except Exception as error:
                self.record(f"polygon_rpc:{label}", "eth_block_number_error", None, ok=False, error=str(error))

        block = await self._probe_rpc(label, url, "eth_getBlockByNumber", ["latest", False])
        if isinstance(block, dict) and block.get("timestamp"):
            try:
                age_ms = time.time() * 1000 - _rpc_quantity(block["timestamp"]) * 1000
                self.record(
                    f"polygon_rpc:{label}",
                    "latest_block_age_estimate_ms",
                    age_ms,
                    details={"host": host_label(url), "block_number": block.get("number")},
                )
            except Exception as error:
                self.record(f"polygon_rpc:{label}", "block_timestamp_error", None, ok=False, error=str(error))

        feed_data = await self._probe_rpc(
            label,
            url,
            "eth_call",
            [{"to": self.config.chainlink_feed, "data": LATEST_ROUND_DATA_SELECTOR}, "latest"],
        )
        if isinstance(feed_data, str) and feed_data.startswith("0x") and len(feed_data) >= 2 + 64 * 5:
            try:
                words = [feed_data[2 + i * 64 : 2 + (i + 1) * 64] for i in range(5)]
                answer = _signed_256(words[1])
                updated_at = int(words[3], 16)
                decimals = self.chainlink_decimals.get(label)
                self.record(
                    f"polygon_rpc:{label}",
                    "chainlink_btc_usd_answer",
                    float(answer) / (10**decimals) if decimals is not None else float(answer),
                    unit="USD/BTC" if decimals is not None else "raw_feed_units",
                    details={"feed": self.config.chainlink_feed, "decimals": decimals},
                )
                self.record(
                    f"polygon_rpc:{label}",
                    "chainlink_feed_age_estimate_ms",
                    time.time() * 1000 - updated_at * 1000,
                    details={"feed": self.config.chainlink_feed},
                )
            except Exception as error:
                self.record(f"polygon_rpc:{label}", "chainlink_decode_error", None, ok=False, error=str(error))
        else:
            self.record(
                f"polygon_rpc:{label}",
                "chainlink_feed_error",
                None,
                unit="events",
                ok=False,
                error="latestRoundData returned an empty or malformed result",
                details={"feed": self.config.chainlink_feed},
            )

    async def _probe_rpc_decimals(self, label: str, url: str) -> None:
        result = await self._probe_rpc(
            label,
            url,
            "eth_call",
            [{"to": self.config.chainlink_feed, "data": DECIMALS_SELECTOR}, "latest"],
        )
        if isinstance(result, str) and result.startswith("0x"):
            try:
                decimals = _rpc_quantity(result)
                self.chainlink_decimals[label] = decimals
                self.record(
                    f"polygon_rpc:{label}",
                    "chainlink_feed_decimals",
                    float(decimals),
                    unit="decimals",
                    details={"feed": self.config.chainlink_feed},
                )
            except Exception as error:
                self.record(f"polygon_rpc:{label}", "chainlink_decimals_error", None, ok=False, error=str(error))

    async def _periodic(self, operation, interval: float, first_delay: float = 0) -> None:
        end_time = time.monotonic() + self.config.hours * 3600
        if first_delay:
            await asyncio.sleep(first_delay)
        while time.monotonic() < end_time:
            started = time.monotonic()
            await operation()
            remaining = interval - (time.monotonic() - started)
            if remaining > 0:
                await asyncio.sleep(min(remaining, max(0, end_time - time.monotonic())))

    async def _probe_transport(self, service: str, url: str) -> None:
        parsed = urlsplit(url)
        hostname = parsed.hostname
        port = parsed.port or 443
        if not hostname:
            return
        started = time.perf_counter()
        sock: socket.socket | None = None
        writer = None
        try:
            loop = asyncio.get_running_loop()
            stage_started = time.perf_counter()
            addresses = await asyncio.wait_for(
                loop.getaddrinfo(hostname, port, type=socket.SOCK_STREAM),
                timeout=self.config.timeout,
            )
            self.record(service, "dns_ms", (time.perf_counter() - stage_started) * 1000)
            last_error: Exception | None = None
            for family, socktype, proto, _, sockaddr in addresses:
                candidate = socket.socket(family, socktype, proto)
                candidate.setblocking(False)
                stage_started = time.perf_counter()
                try:
                    await asyncio.wait_for(
                        loop.sock_connect(candidate, sockaddr),
                        timeout=self.config.timeout,
                    )
                    sock = candidate
                    self.record(service, "tcp_ms", (time.perf_counter() - stage_started) * 1000)
                    break
                except Exception as error:
                    candidate.close()
                    last_error = error
            if sock is None:
                raise last_error or OSError("No reachable address")

            stage_started = time.perf_counter()
            _, writer = await asyncio.wait_for(
                asyncio.open_connection(
                    sock=sock,
                    ssl=ssl.create_default_context(),
                    server_hostname=hostname,
                ),
                timeout=self.config.timeout,
            )
            sock = None
            self.record(service, "tls_ms", (time.perf_counter() - stage_started) * 1000)
            self.record(service, "transport_total_ms", (time.perf_counter() - started) * 1000)
        except Exception as error:
            error_text = f"{type(error).__name__}: {error}"
            self.record(
                service,
                "transport_total_ms",
                None,
                ok=False,
                error=error_text,
                details={"host": hostname},
            )
        finally:
            if writer is not None:
                writer.close()
                try:
                    await writer.wait_closed()
                except Exception:
                    pass
            if sock is not None:
                sock.close()

    async def _transport_loop(self, service: str, url: str) -> None:
        await self._periodic(lambda: self._probe_transport(service, url), 60, 0)

    async def _gamma_loop(self) -> None:
        await self._periodic(self._probe_gamma, max(5, self.config.interval), 0)

    async def _binance_clock_loop(self) -> None:
        await self._periodic(self._probe_binance_time, 60, 0)

    async def _geoblock_loop(self) -> None:
        await self._periodic(self._probe_geoblock, 300, 300)

    async def _clob_loop(self) -> None:
        async def probe_both() -> None:
            await asyncio.gather(self._probe_clob_time(), self._probe_clob_book())

        await self._periodic(probe_both, self.config.interval, 0)

    def _record_market_event(self, message, received_ns, received_epoch_ns) -> None:
        for event in message if isinstance(message, list) else [message]:
            if not isinstance(event, dict):
                continue
            started = time.perf_counter_ns()
            self.workload.update_books(event, received_ns)
            kind = event.get("event_type")
            if kind in {"book", "price_change", "last_trade_price", "best_bid_ask", "tick_size_change"}:
                timestamp = _timestamp_ms(event.get("timestamp"))
                if timestamp is not None:
                    self.record("polymarket_market_ws", f"{kind}_age_ms",
                                received_epoch_ns / 1e6 - timestamp, persist=False)
                self.record("polymarket_market_ws", f"{kind}_apply_ms",
                            (time.perf_counter_ns() - started) / 1e6, persist=False)
        for market, (tokens, _) in self.active_markets.items():
            if market in self.market_ready or not all(token in self.workload.books for token in tokens):
                continue
            self.market_ready.add(market)
            self.record("market_rollover", "discovery_to_both_books_ms",
                        (received_epoch_ns - self.market_discovery[market]) / 1e6,
                        details={"market": market})

    def _record_trade_event(self, service, event, received_ns, received_epoch_ns):
        if not isinstance(event, dict) or event.get("e") != "trade":
            return
        trade_time, event_time = _timestamp_ms(event.get("T")), _timestamp_ms(event.get("E"))
        if trade_time is None or event_time is None or not isinstance(event.get("t"), int):
            return
        received_ms = received_epoch_ns / 1e6
        trade_id = event["t"]
        trace = trade_id % 64 == 0
        details = {"trade_id": trade_id, "trade_epoch_ms": trade_time,
                   "publish_epoch_ms": event_time, "receive_epoch_ns": received_epoch_ns}
        self.record(service, "trade_to_publish_ms", event_time - trade_time, persist=False)
        self.record(service, "publish_to_receive_ms", received_ms - event_time, details=details, persist=trace)
        self.record(service, "trade_to_receive_ms", received_ms - trade_time, persist=False)
        if service != "binance_spot_trade":
            return
        started = time.perf_counter_ns()
        result = self.workload.decision(float(event["p"]), received_ns, self.active_markets)
        if result is None:
            return
        evaluated, actions = result
        finished = time.perf_counter_ns()
        if evaluated:
            self.record("maker_shadow", "evaluation_ms", (finished - started) / 1e6, persist=False)
        if actions:
            self.record("maker_shadow", "receive_to_intent_ms", (finished - received_ns) / 1e6)
            self.record("maker_shadow", "trade_to_intent_ms",
                        received_ms - trade_time + (finished - received_ns) / 1e6,
                        details={**details, "intents": actions})

    async def _rpc_loop(self, label: str, url: str) -> None:
        chain_id = await self._probe_rpc(label, url, "eth_chainId", [])
        if isinstance(chain_id, str) and chain_id.startswith("0x"):
            try:
                chain_id_number = _rpc_quantity(chain_id)
                self.record(
                    f"polygon_rpc:{label}",
                    "chain_id",
                    float(chain_id_number),
                    unit="chain_id",
                    details={"host": host_label(url)},
                )
                if chain_id_number != 137:
                    self.record(
                        f"polygon_rpc:{label}",
                        "chain_id_mismatch",
                        float(chain_id_number),
                        unit="chain_id",
                        ok=False,
                        error="RPC endpoint is not Polygon mainnet chain ID 137",
                        details={"host": host_label(url)},
                    )
            except Exception as error:
                self.record(f"polygon_rpc:{label}", "chain_id_error", None, ok=False, error=str(error))
        await self._probe_rpc_decimals(label, url)
        await self._periodic(
            lambda: self._probe_rpc_endpoint(label, url),
            self.config.interval,
            0,
        )

    async def _websocket_loop(
        self,
        service: str,
        url: str,
        subscription: dict[str, Any] | None = None,
        auth: dict[str, Any] | None = None,
        refresh_key: str | None = None,
    ) -> None:
        end_time = time.monotonic() + self.config.hours * 3600
        reconnect_delay = 1.0
        last_data_ns = None
        interrupted = False
        while time.monotonic() < end_time:
            connected_at = time.perf_counter()
            established = False
            try:
                async with websockets.connect(
                    url,
                    open_timeout=self.config.timeout,
                    close_timeout=3,
                    ping_interval=20,
                    ping_timeout=20,
                    max_size=4_000_000,
                ) as websocket:
                    established = True
                    self.record(service, "ws_connect_ms", (time.perf_counter() - connected_at) * 1000)
                    reconnect_delay = 1.0
                    if subscription is not None:
                        current_tokens = list(self.market_tokens)
                        current_markets = list(self.condition_ids)
                        message = dict(subscription)
                        if "assets_ids" in message:
                            message["assets_ids"] = current_tokens
                        if "markets" in message:
                            message["markets"] = current_markets
                        if auth is not None:
                            message["auth"] = auth
                        await websocket.send(json.dumps(message, separators=(",", ":")))

                    first_message = True
                    seen_tokens = set(self.market_tokens)
                    seen_markets = set(self.condition_ids)
                    interval_started = time.monotonic()
                    interval_count = 0
                    interval_ages: list[float] = []
                    keepalive_task = asyncio.create_task(self._ping_loop(websocket, service))
                    text_task = None
                    if service.startswith("polymarket_"):
                        text_task = asyncio.create_task(self._text_keepalive(websocket))
                    try:
                        while time.monotonic() < end_time:
                            if refresh_key == "market":
                                removed_tokens = [token for token in seen_tokens if token not in self.market_tokens]
                                if removed_tokens:
                                    await websocket.send(
                                        json.dumps(
                                            {"operation": "unsubscribe", "assets_ids": removed_tokens},
                                            separators=(",", ":"),
                                        )
                                    )
                                    seen_tokens.difference_update(removed_tokens)
                                newly_added = [token for token in self.market_tokens if token not in seen_tokens]
                                if newly_added:
                                    await websocket.send(
                                        json.dumps(
                                            {"operation": "subscribe", "assets_ids": newly_added},
                                            separators=(",", ":"),
                                        )
                                    )
                                    seen_tokens.update(newly_added)
                            if refresh_key == "user":
                                removed_markets = [market for market in seen_markets if market not in self.condition_ids]
                                if removed_markets:
                                    await websocket.send(
                                        json.dumps(
                                            {"operation": "unsubscribe", "markets": removed_markets},
                                            separators=(",", ":"),
                                        )
                                    )
                                    seen_markets.difference_update(removed_markets)
                                newly_added = [market for market in self.condition_ids if market not in seen_markets]
                                if newly_added:
                                    await websocket.send(
                                        json.dumps(
                                            {"operation": "subscribe", "markets": newly_added},
                                            separators=(",", ":"),
                                        )
                                    )
                                    seen_markets.update(newly_added)
                            try:
                                message = await asyncio.wait_for(websocket.recv(), timeout=0.5)
                                received_ns = time.perf_counter_ns()
                                received_epoch_ns = time.time_ns()
                            except asyncio.TimeoutError:
                                message = None
                            if message is not None:
                                interval_count += 1
                                if first_message:
                                    self.record(
                                        service,
                                        "ws_first_message_ms",
                                        (time.perf_counter() - connected_at) * 1000,
                                    )
                                    first_message = False
                                try:
                                    parsed = json.loads(message) if isinstance(message, (str, bytes)) else message
                                except (json.JSONDecodeError, UnicodeDecodeError):
                                    parsed = None
                                else:
                                    self.record(service, "decode_ms", (time.perf_counter_ns() - received_ns) / 1e6,
                                                persist=False)
                                    if last_data_ns is not None:
                                        gap = (received_ns - last_data_ns) / 1e6
                                        self.record(service, "message_gap_ms", gap, persist=gap >= 1000)
                                        if interrupted:
                                            self.record(service, "recovery_gap_ms", gap)
                                    last_data_ns = received_ns
                                    interrupted = False
                                    if refresh_key == "market":
                                        self._record_market_event(parsed, received_ns, received_epoch_ns)
                                    if service in {"binance_spot_trade", "binance_spot_trade_443", "binance_backup_spot_trade"}:
                                        self._record_trade_event(service, parsed, received_ns, received_epoch_ns)
                                server_timestamp = _find_timestamp(parsed)
                                if server_timestamp is not None:
                                    clock_source = "binance" if service.startswith("binance_") else "polymarket"
                                    clock_offset = self.server_clock_offsets_ms.get(clock_source)
                                    age = received_epoch_ns / 1e6 + (clock_offset or 0.0) - server_timestamp
                                    interval_ages.append(age)
                                    self.record(
                                        service,
                                        "event_age_estimate_ms",
                                        age,
                                        persist=False,
                                    )
                            now = time.monotonic()
                            if now - interval_started >= 1:
                                self.record(
                                    service,
                                    "messages_per_second",
                                    float(interval_count) / (now - interval_started),
                                    unit="messages/s",
                                    details={"event_timestamp_samples": len(interval_ages)},
                                )
                                if interval_ages:
                                    sorted_ages = sorted(interval_ages)
                                    p95_index = min(len(sorted_ages) - 1, int((len(sorted_ages) - 1) * 0.95))
                                    self.record(
                                        service,
                                        "event_age_interval_p95_ms",
                                        sorted_ages[p95_index],
                                        details={
                                            "sample_count": len(interval_ages),
                                            "clock_offset_ms": self.server_clock_offsets_ms.get(
                                                "binance" if service.startswith("binance_") else "polymarket"
                                            ),
                                        },
                                    )
                                interval_count = 0
                                interval_ages = []
                                interval_started = now
                    finally:
                        ping_tasks = [task for task in (keepalive_task, text_task) if task is not None]
                        for task in ping_tasks:
                            task.cancel()
                        await asyncio.gather(*ping_tasks, return_exceptions=True)
            except asyncio.CancelledError:
                raise
            except Exception as error:
                error_text = f"{type(error).__name__}: {error}"
                if established:
                    interrupted = True
                    if refresh_key == "market":
                        self.workload.books.clear()
                    self.record(service, "ws_disconnect", 1, unit="disconnects", details={"error": error_text[:180]})
                self.record(service, "ws_error" if established else "ws_connect_error",
                            None, unit="events", ok=False, error=error_text)
                if time.monotonic() + reconnect_delay >= end_time:
                    break
                await asyncio.sleep(reconnect_delay)
                reconnect_delay = min(reconnect_delay * 2, 30.0)

    async def _ping_loop(self, websocket, service):
        while True:
            await asyncio.sleep(10)
            try:
                pong = await websocket.ping()
                latency = await asyncio.wait_for(pong, timeout=self.config.timeout)
                if isinstance(latency, (int, float)):
                    self.record(service, "ping_rtt_ms", latency * 1000)
            except (asyncio.TimeoutError, websockets.exceptions.ConnectionClosed) as error:
                self.record(service, "ping_rtt_ms", None, ok=False, error=type(error).__name__)

    async def _text_keepalive(self, websocket) -> None:
        while True:
            await asyncio.sleep(10)
            await websocket.send("PING")

    async def _binance_stream(self, name: str, url: str) -> None:
        await self._websocket_loop(f"binance_{name}", url)

    async def _market_stream(self) -> None:
        deadline = time.monotonic() + self.config.hours * 3600
        while not self.market_tokens and time.monotonic() < deadline:
            await asyncio.sleep(min(1, max(0, deadline - time.monotonic())))
        if not self.market_tokens:
            self.record("polymarket_market_ws", "subscription_skipped", None, unit="events", ok=False, error="No BTC market token IDs discovered")
            return
        await self._websocket_loop(
            "polymarket_market_ws",
            POLYMARKET_MARKET_WS,
            subscription={"type": "market", "assets_ids": []},
            refresh_key="market",
        )

    async def _user_stream(self, api_key: str, secret: str, passphrase: str) -> None:
        await self._websocket_loop(
            "polymarket_user_ws",
            POLYMARKET_USER_WS,
            subscription={"type": "user", "markets": []},
            auth={"apiKey": api_key, "secret": secret, "passphrase": passphrase},
            refresh_key="user",
        )

    async def run(
        self,
        api_credentials: tuple[str, str, str] | None,
        stop_event: asyncio.Event | None = None,
    ) -> dict[str, Any]:
        self.config.output.mkdir(parents=True, exist_ok=True)
        writer_task = asyncio.create_task(self.write_samples())
        await self._probe_geoblock()
        region = self.geoblock_latest
        location = ", ".join(part for part in (region.get("country"), region.get("region")) if part)
        region_label = {"allowed": "允许", "blocked": "受限"}.get(region["status"], "未知")
        print(
            f"Polymarket 地区资格：{region_label}"
            + (f" ({location})" if location else ""),
            flush=True,
        )
        await self._probe_gamma()

        tasks = [
            asyncio.create_task(self._gamma_loop(), name="gamma"),
            asyncio.create_task(self._binance_clock_loop(), name="binance-clock"),
            asyncio.create_task(self._geoblock_loop(), name="polymarket-geoblock"),
            asyncio.create_task(self._clob_loop(), name="clob"),
            asyncio.create_task(self._periodic(self._probe_book_keepalive, self.config.interval), name="warm-book"),
            asyncio.create_task(self._periodic(self._probe_clock, 60), name="system-clock"),
            asyncio.create_task(self._binance_stream("spot_trade", BINANCE_TRADE_WS), name="binance-trade"),
            asyncio.create_task(self._binance_stream("spot_trade_443", BINANCE_TRADE_443_WS), name="binance-443"),
            asyncio.create_task(self._binance_stream("backup_spot_trade", BINANCE_BACKUP_TRADE_WS), name="binance-backup"),
            asyncio.create_task(self._binance_stream("spot_bookticker", BINANCE_BOOKTICKER_WS), name="binance-bookticker"),
            asyncio.create_task(self._market_stream(), name="market-ws"),
            asyncio.create_task(self._transport_loop("binance_spot_trade_transport", BINANCE_TRADE_WS), name="transport-binance-trade"),
            asyncio.create_task(self._transport_loop("binance_backup_trade_transport", BINANCE_BACKUP_TRADE_WS), name="transport-binance-backup"),
            asyncio.create_task(self._transport_loop("binance_bookticker_transport", BINANCE_BOOKTICKER_WS), name="transport-binance-bookticker"),
            asyncio.create_task(self._transport_loop("polymarket_market_ws_transport", POLYMARKET_MARKET_WS), name="transport-market-ws"),
        ]
        for label, url in self.config.rpc_endpoints:
            tasks.append(asyncio.create_task(self._rpc_loop(label, url), name=f"rpc-{label}"))
        if api_credentials is not None:
            tasks.append(asyncio.create_task(self._user_stream(*api_credentials), name="user-ws"))
            tasks.append(
                asyncio.create_task(
                    self._transport_loop("polymarket_user_ws_transport", POLYMARKET_USER_WS),
                    name="transport-user-ws",
                )
            )
            if self.config.account_address:
                tasks.append(asyncio.create_task(self._probe_account(api_credentials), name="account-preflight"))
        else:
            self.record(
                "polymarket_user_ws",
                "subscription_skipped",
                None,
                unit="events",
                ok=False,
                error="Set POLYMARKET_API_KEY, POLYMARKET_API_SECRET, and POLYMARKET_API_PASSPHRASE to enable",
            )

        duration = self.config.hours * 3600
        run_started = time.monotonic()
        try:
            while time.monotonic() - run_started < duration:
                remaining = duration - (time.monotonic() - run_started)
                wait_seconds = min(60, remaining)
                try:
                    if stop_event is None:
                        await asyncio.sleep(wait_seconds)
                    else:
                        await asyncio.wait_for(stop_event.wait(), timeout=wait_seconds)
                        break
                except asyncio.TimeoutError:
                    elapsed_hours = (time.monotonic() - run_started) / 3600
                    print(f"Benchmark running for {elapsed_hours:.2f}/{self.config.hours:g} hours", flush=True)
        finally:
            for task in tasks:
                task.cancel()
            outcomes = await asyncio.gather(*tasks, return_exceptions=True)
            for task, outcome in zip(tasks, outcomes):
                if isinstance(outcome, Exception):
                    self.record(task.get_name(), "task_error", None, ok=False, error=type(outcome).__name__)
            self.clob.close()
            await self.write_queue.put(None)
            await writer_task
        return self.build_summary()

    def build_summary(self) -> dict[str, Any]:
        metrics: dict[str, Any] = {}
        for (service, metric), stats in sorted(self.stats.items()):
            metrics.setdefault(service, {})[metric] = stats.summary()
        return {
            "schema_version": 2,
            "started_at_utc": self.started_at,
            "finished_at_utc": utc_now(),
            "duration_hours_requested": self.config.hours,
            "node": self.config.node_label,
            "host_platform": platform.platform(),
            "python_version": platform.python_version(),
            "polymarket_region_access": self.geoblock_latest,
            "polymarket_account_preflight": self.account_preflight,
            "production_order_admission": "not_tested",
            "shadow_scope": "standalone local workload with live books and reference trades; no V3 or order execution",
            "metrics": metrics,
            "notes": [
                "event_age_estimate_ms uses the local clock for Polymarket and a midpoint clock-offset estimate for Binance when available. Polymarket /time has one-second resolution and is recorded separately. Keep the system clock synchronized.",
                "Binance trade_to_receive_ms and publish_to_receive_ms use the raw, NTP-synchronized receive clock. A shared trade ID is sampled every 64 trades.",
                "Receive timestamps are taken when the WebSocket reader returns a message. They include buffering above the socket.",
                "maker_shadow measures a standalone local workload up to order intent and serialization. V3 strategy and order execution are outside this timing.",
                "CLOB measurements use read-only GET requests. They do not measure order acceptance or cancel latency.",
                "Polygon measurements use eth_blockNumber, eth_getBlockByNumber, and read-only eth_call. No transaction is broadcast.",
                "Chainlink feed age is an on-chain updatedAt freshness proxy and does not reproduce the market settlement TWAP.",
                "Polymarket geoblock status reports location eligibility from the public endpoint. It does not verify account permissions or order acceptance.",
                "Quantiles use a bounded random reservoir after 100000 observations per metric. Check quantile_sample_size for each result.",
            ],
        }


def render_report(summary: dict[str, Any]) -> str:
    region = summary.get("polymarket_region_access", {})
    region_status = region.get("status", "unknown")
    status_label = {"allowed": "允许", "blocked": "受限"}.get(region_status, "未知")
    region_parts = [part for part in (region.get("country"), region.get("region")) if part]
    region_location = f"（{' / '.join(region_parts)}）" if region_parts else ""
    region_line = f"Polymarket 地区资格：{status_label}{region_location}"
    if region.get("reason"):
        region_line += f"，{region['reason']}"
    preflight = summary.get("polymarket_account_preflight", {})
    rows = [
        "# Polymarket 网络 Benchmark 报告",
        "",
        f"节点：{summary['node']}",
        f"开始：{summary['started_at_utc']}",
        f"结束：{summary['finished_at_utc']}",
        f"计划时长：{summary['duration_hours_requested']} 小时",
        region_line,
        f"账户只读预检：{preflight.get('status', 'not_configured')}",
        "",
        "| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for service, service_metrics in summary["metrics"].items():
        for metric, values in service_metrics.items():
            if values.get("samples", 0) == 0:
                rows.append(
                    f"| {service} | {metric} | 0 | — | — | — | — | {values.get('failures', 0)} | {values.get('timeouts', 0)} |"
                )
                continue
            unit = values["unit"]
            rows.append(
                "| {} | {} | {} | {:.3f} {} | {:.3f} {} | {:.3f} {} | {:.3f} {} | {} | {} |".format(
                    service,
                    metric,
                    values["samples"],
                    values["p50"],
                    unit,
                    values["p95"],
                    unit,
                    values["p99"],
                    unit,
                    values["max"],
                    unit,
                    values["failures"],
                    values["timeouts"],
                )
            )
    rows.extend(["", "## 口径", ""])
    rows.extend(f"- {note}" for note in summary["notes"])
    rows.extend(
        [
            "",
            "原始探测记录保存在 `samples.jsonl`，完整结构化结果保存在 `summary.json`。",
            "",
        ]
    )
    return "\n".join(rows)


def write_result_files(output: Path, summary: dict[str, Any], safe_config: dict[str, Any]) -> None:
    (output / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (output / "config.json").write_text(json.dumps(safe_config, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (output / "report.md").write_text(render_report(summary), encoding="utf-8")


async def run_benchmark(
    config: RunConfig,
    api_credentials: tuple[str, str, str] | None,
    stop_event: asyncio.Event | None = None,
) -> dict[str, Any]:
    benchmark = Benchmark(config)
    return await benchmark.run(api_credentials, stop_event)


def parse_rpc_endpoint(value: str) -> tuple[str, str]:
    if "=" not in value:
        raise ValueError("RPC endpoint must use NAME=URL")
    label, url = value.split("=", 1)
    label = label.strip()
    url = url.strip()
    parsed = urlsplit(url)
    if not label or parsed.scheme != "https" or not parsed.hostname:
        raise ValueError("RPC endpoint must have a label and an HTTPS URL")
    return label, url


def safe_config_dict(config: RunConfig) -> dict[str, Any]:
    return {
        "hours": config.hours,
        "interval_seconds": config.interval,
        "request_timeout_seconds": config.timeout,
        "output_directory": str(config.output),
        "node_label": config.node_label,
        "polygon_rpc_endpoints": [{"label": label, "host": host_label(url)} for label, url in config.rpc_endpoints],
        "chainlink_feed_address": config.chainlink_feed,
        "token_override_count": len(config.token_overrides),
    }
