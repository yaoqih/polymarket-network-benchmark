"""Read-only account, HTTP, and local workload probes."""

import base64
import hashlib
import hmac
import http.client
import json
import math
import time
from urllib.parse import quote


HOST = "clob.polymarket.com"
ACCOUNT_PATH = "/auth/ban-status/closed-only"


class ClobProbe:
    def __init__(self, timeout):
        self.connection = http.client.HTTPSConnection(HOST, timeout=timeout)

    def close(self):
        self.connection.close()

    def get(self, path, headers=None):
        # A dropped keep-alive socket is closed so the next probe can reconnect.
        started = time.perf_counter_ns()
        reused = self.connection.sock is not None
        try:
            self.connection.request("GET", path, headers=headers or {})
            response = self.connection.getresponse()
            headers_at = time.perf_counter_ns()
            body = response.read()
        except Exception:
            self.close()
            raise
        return {
            "status": response.status,
            "body": body,
            "reused": reused,
            "headers_ms": (headers_at - started) / 1e6,
            "body_ms": (time.perf_counter_ns() - started) / 1e6,
        }

    def book(self, token):
        return self.get(f"/book?token_id={quote(token, safe='')}")


def account_status(timeout, address, credentials):
    api_key, secret, passphrase = credentials
    timestamp = str(int(time.time()))
    message = (timestamp + "GET" + ACCOUNT_PATH).encode()
    signature = hmac.new(base64.urlsafe_b64decode(secret), message, hashlib.sha256)
    headers = {
        "POLY_ADDRESS": address,
        "POLY_SIGNATURE": base64.urlsafe_b64encode(signature.digest()).decode(),
        "POLY_TIMESTAMP": timestamp,
        "POLY_API_KEY": api_key,
        "POLY_PASSPHRASE": passphrase,
    }
    probe = ClobProbe(timeout)
    try:
        result = probe.get(ACCOUNT_PATH, headers)
    finally:
        probe.close()
    status = result["status"]
    closed_only = None
    if status == 200:
        value = json.loads(result["body"]).get("closed_only")
        if isinstance(value, bool):
            closed_only = value
    return {"http_status": status, "closed_only": closed_only, "response_ms": result["body_ms"]}


class MakerWorkload:
    """Local timing workload driven by live books and reference trades."""

    def __init__(self):
        self.books = {}
        self.previous_pulse_price = None
        self.last_pulse = 0
        self.last_shock = 0
        self.last_quotes = {}
        self.impulses = []

    def update_books(self, event, received_ns):
        for token, bid, ask in book_changes(event):
            self.books[token] = (bid, ask, received_ns)

    def decision(self, price, received_ns, markets):
        if self.previous_pulse_price is not None and received_ns - self.last_pulse < 250_000_000:
            if received_ns - self.last_pulse < 50_000_000 or abs(price - self.previous_pulse_price) < 0.50:
                return None
        self.last_pulse = received_ns
        if self.previous_pulse_price is not None:
            impulse = (price - self.previous_pulse_price) / self.previous_pulse_price
            self.impulses.append((received_ns, impulse))
            self.impulses = [(stamp, move) for stamp, move in self.impulses if received_ns - stamp <= 300_000_000]
            if abs(sum(move for _, move in self.impulses)) >= 0.00005:
                self.last_shock = received_ns
        self.previous_pulse_price = price
        self.last_quotes = {key: value for key, value in self.last_quotes.items() if key in markets}
        actions = []
        evaluated = 0
        for market, (tokens, end_ms) in markets.items():
            quotes = self.last_quotes.get(market, ())
            elapsed_ms = time.time_ns() / 1e6
            allowed = end_ms - elapsed_ms > 60_000 and all(
                token in self.books and 0 <= received_ns - self.books[token][2] <= 2_000_000_000
                for token in tokens
            )
            target = ()
            phase = "opening"
            if allowed:
                evaluated += 1
                up, down = (self.books[token] for token in tokens)
                fair = ((up[0] + up[1]) / 2 + 1 - (down[0] + down[1]) / 2) / 2
                target = tuple(
                    round(math.ceil(max(ask, probability + .002, .60) * 100 - 1e-8) / 100, 2)
                    for (_, ask, _), probability in zip((up, down), (fair, 1 - fair))
                )
                if any(quote >= 1 for quote in target):
                    target = ()
                if received_ns - self.last_shock < 500_000_000 and not quotes:
                    target = ()
                    phase = "cooldown"
            else:
                phase = "stale_or_last_minute"
            if target != quotes:
                actions.append((market, phase, target))
                self.last_quotes[market] = target
        if actions:
            json.dumps(actions, separators=(",", ":"))
        return evaluated, len(actions)


def book_changes(event):
    kind = event.get("event_type")
    try:
        if kind == "book":
            bids, asks = event.get("bids", ()), event.get("asks", ())
            if bids and asks:
                yield str(event["asset_id"]), max(float(row["price"]) for row in bids), min(
                    float(row["price"]) for row in asks
                )
        elif kind in {"price_change", "best_bid_ask"}:
            for row in event.get("price_changes", [event]):
                yield str(row["asset_id"]), float(row["best_bid"]), float(row["best_ask"])
    except (TypeError, KeyError, ValueError):
        return
