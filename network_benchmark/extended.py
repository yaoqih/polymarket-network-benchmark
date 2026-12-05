"""Sample public reference feeds and measure a paired Tokyo relay."""

import argparse
import asyncio
import json
import subprocess
import time
import urllib.request
from pathlib import Path

import websockets

from .benchmark import BINANCE_TRADE_WS, POLYMARKET_GEOBLOCK_URL, _get_http, _json_response, _timestamp_ms
from .probes import ClobProbe


PORT = 38095
FEEDS = {
    "binance": (BINANCE_TRADE_WS, None),
    "coinbase": ("wss://ws-feed.exchange.coinbase.com",
                 {"type": "subscribe", "product_ids": ["BTC-USD"], "channels": ["matches"]}),
    "kraken": ("wss://ws.kraken.com/v2",
               {"method": "subscribe", "params": {"channel": "trade", "symbol": ["BTC/USD"], "snapshot": False}}),
    "bitstamp": ("wss://ws.bitstamp.net",
                 {"event": "bts:subscribe", "data": {"channel": "live_trades_btcusd"}}),
    "deribit": ("wss://www.deribit.com/ws/api/v2",
                {"jsonrpc": "2.0", "id": 1, "method": "public/subscribe",
                 "params": {"channels": ["trades.BTC-PERPETUAL.100ms"]}}),
    "chainlink_rtds": ("wss://ws-live-data.polymarket.com",
                       {"action": "subscribe", "subscriptions": [
                           {"topic": "crypto_prices_twap_sixty", "type": "update",
                            "filters": '{"symbol":"btc/usd"}'},
                       ]}),
}


def trade_records(name, message):
    if not isinstance(message, dict):
        return
    if name == "binance" and message.get("e") == "trade":
        yield message["t"], message["T"], message["E"]
    elif name == "coinbase" and message.get("type") == "match":
        yield message["trade_id"], message["time"], None
    elif name == "kraken" and message.get("channel") == "trade" and message.get("type") == "update":
        for event in message["data"]:
            yield event["trade_id"], event["timestamp"], None
    elif name == "bitstamp" and message.get("event") == "trade":
        event = message["data"]
        yield event["id"], event["microtimestamp"], None
    elif name == "deribit" and message.get("method") == "subscription":
        for event in message["params"]["data"]:
            yield event["trade_id"], event["timestamp"], None
    elif name == "chainlink_rtds" and message.get("topic") == "crypto_prices_twap_sixty":
        event = message["payload"]
        if isinstance(event, dict) and event.get("symbol") == "btc/usd":
            yield event["timestamp"], event["timestamp"], message.get("timestamp")


async def text_ping(websocket):
    while True:
        await asyncio.sleep(5)
        await websocket.send("PING")


async def measure_ping(websocket, name, write):
    while True:
        try:
            pong = await websocket.ping()
            rtt = await asyncio.wait_for(pong, timeout=5)
        except TimeoutError:
            write("ping_timeout", feed=name)
        except websockets.ConnectionClosed:
            return
        else:
            write("ping_rtt", feed=name, rtt_ms=rtt * 1000)
        await asyncio.sleep(5)


async def feed(name, write, forward=None):
    url, subscription = FEEDS[name]
    delay = 1
    while True:
        try:
            connecting = time.perf_counter_ns()
            async with websockets.connect(url, open_timeout=10, close_timeout=1) as websocket:
                delay = 1
                write("connection", feed=name, state="connected",
                      connect_ms=(time.perf_counter_ns() - connecting) / 1e6)
                if subscription:
                    await websocket.send(json.dumps(subscription, separators=(",", ":")))
                keepalive = text_ping(websocket) if name == "chainlink_rtds" else measure_ping(websocket, name, write)
                ping = asyncio.create_task(keepalive)
                try:
                    async for frame in websocket:
                        received = time.time_ns()
                        try:
                            message = json.loads(frame)
                        except (UnicodeDecodeError, json.JSONDecodeError):
                            continue
                        try:
                            for trade_id, trade_time, event_time in trade_records(name, message):
                                stamp = _timestamp_ms(trade_time)
                                if stamp is None:
                                    continue
                                write("trade", feed=name, id=trade_id, trade_ms=stamp, receive_ns=received,
                                      event_ms=_timestamp_ms(event_time))
                                if forward and int(trade_id) % 4 == 0:
                                    forward((trade_id, stamp, received))
                        except (KeyError, TypeError, ValueError) as error:
                            write("parse_error", feed=name, error=type(error).__name__)
                        if isinstance(message, dict) and (message.get("error") or message.get("success") is False
                                                          or message.get("type") == "error"):
                            write("subscription_error", feed=name, detail=str(message)[:250])
                finally:
                    ping.cancel()
                    await asyncio.gather(ping, return_exceptions=True)
        except Exception as error:
            write("connection", feed=name, state="error", detail=str(error)[:250])
        await asyncio.sleep(delay)
        delay = min(delay * 2, 15)


class Relay:
    def __init__(self, targets, write):
        self.targets = targets
        self.write = write
        self.connections = {}

    async def connect(self, name, address):
        while True:
            try:
                reader, writer = await asyncio.wait_for(asyncio.open_connection(address, PORT), timeout=5)
                try:
                    writer.write(name.encode() + b"\n")
                    await writer.drain()
                    self.connections[name] = writer
                    self.write("relay_socket", path=name, state="connected")
                    await reader.read()
                finally:
                    self.connections.pop(name, None)
                    writer.close()
            except Exception as error:
                self.write("relay_socket", path=name, state="error", detail=type(error).__name__)
            await asyncio.sleep(1)

    def send(self, trade):
        sent = time.time_ns()
        frame = (json.dumps((*trade, sent), separators=(",", ":")) + "\n").encode()
        for name, writer in self.connections.items():
            if writer.transport.get_write_buffer_size() < 65_536:
                writer.write(frame)
            else:
                self.write("relay_drop", path=name, id=trade[0])


async def accept_relay(reader, writer, write):
    try:
        label = (await asyncio.wait_for(reader.readline(), timeout=5)).strip().decode()
        if label not in {"public", "peering"}:
            return
        while frame := await reader.readline():
            received = time.time_ns()
            trade_id, exchange_ms, tokyo_ns, sent_ns = json.loads(frame)
            write("relayed_trade", path=label, id=trade_id, trade_ms=exchange_ms, tokyo_ns=tokyo_ns,
                  send_ns=sent_ns, receive_ns=received)
    except (OSError, ValueError, TimeoutError):
        pass
    finally:
        writer.close()


def get_json(url):
    with urllib.request.urlopen(url, timeout=5) as response:
        return json.load(response)


async def region_probe(write, duration):
    probe = ClobProbe(5)
    next_geo = 0
    token = None
    end = time.monotonic() + duration
    try:
        while time.monotonic() < end:
            if time.monotonic() >= next_geo:
                next_geo = time.monotonic() + 60
                try:
                    result = await asyncio.to_thread(_get_http, POLYMARKET_GEOBLOCK_URL, 5)
                    if result["status"] == 200:
                        geo = _json_response(result)
                        if not isinstance(geo, dict) or not isinstance(geo.get("blocked"), bool):
                            raise ValueError("Invalid geoblock response")
                        write("geoblock", **{key: geo.get(key) for key in ("blocked", "country", "region")})
                    else:
                        write("geo_error", http_status=result["status"])
                except Exception as error:
                    write("geo_error", detail=type(error).__name__)
                try:
                    start = int(time.time()) // 300 * 300
                    market = await asyncio.to_thread(
                        get_json, f"https://gamma-api.polymarket.com/markets/slug/btc-updown-5m-{start}",
                    )
                    token_ids = market["clobTokenIds"]
                    token = (json.loads(token_ids) if isinstance(token_ids, str) else token_ids)[0]
                except Exception as error:
                    write("market_error", detail=type(error).__name__)
            if token:
                try:
                    value = await asyncio.to_thread(probe.book, token)
                    write("clob_book", **{key: value[key] for key in ("status", "reused", "headers_ms", "body_ms")})
                except Exception as error:
                    write("book_error", detail=type(error).__name__)
            await asyncio.sleep(2)
    finally:
        probe.close()


def clock_sample(write):
    try:
        result = subprocess.run(["chronyc", "-c", "tracking"], capture_output=True, text=True, timeout=3)
        if result.returncode == 0:
            row = result.stdout.strip().split(",")
            write("clock", system_offset_ms=float(row[4]) * 1000, root_dispersion_ms=float(row[11]) * 1000,
                  leap_status=row[-1])
    except (OSError, ValueError, IndexError, subprocess.TimeoutExpired):
        write("clock_unavailable")


async def run(args):
    with args.output.open("w", encoding="utf-8") as handle:
        def write(kind, **row):
            handle.write(json.dumps({"kind": kind, "logged_ns": time.time_ns(), **row},
                                    separators=(",", ":")) + "\n")

        sleep_seconds = args.start - time.time()
        if sleep_seconds > 0:
            await asyncio.sleep(sleep_seconds)
        clock_sample(write)
        write("start", role=args.role, seconds=args.seconds)
        tasks = []
        if args.role in {"reference", "venues"}:
            names = ("coinbase", "kraken") if args.role == "reference" else ("bitstamp", "deribit")
            tasks.extend(asyncio.create_task(feed(name, write)) for name in names)
        else:
            tasks.append(asyncio.create_task(region_probe(write, args.seconds)))
        server = None
        if args.role == "zurich":
            server = await asyncio.start_server(lambda r, w: accept_relay(r, w, write), "0.0.0.0", PORT)
            tasks.extend(asyncio.create_task(feed(name, write)) for name in FEEDS)
        elif args.role == "tokyo":
            relay = Relay({"public": args.peer_public, "peering": args.peer_private}, write)
            tasks.extend(asyncio.create_task(relay.connect(name, host)) for name, host in relay.targets.items())
            tasks.append(asyncio.create_task(feed("binance", write, relay.send)))
        try:
            await asyncio.sleep(args.seconds)
        finally:
            if server:
                server.close()
                await server.wait_closed()
            for task in tasks:
                task.cancel()
            for outcome in await asyncio.gather(*tasks, return_exceptions=True):
                if isinstance(outcome, Exception):
                    write("task_error", detail=repr(outcome)[:250])
            clock_sample(write)
            write("end")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--role", choices=["zurich", "tokyo", "region", "reference", "venues"], required=True)
    parser.add_argument("--seconds", type=int, default=300)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--peer-public")
    parser.add_argument("--peer-private")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.role == "tokyo" and not (args.peer_public and args.peer_private):
        parser.error("Tokyo requires both Zurich addresses")
    asyncio.run(run(args))


if __name__ == "__main__":
    main()
