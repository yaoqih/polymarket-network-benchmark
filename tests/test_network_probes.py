import csv
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from network_benchmark.benchmark import MetricStats
from network_benchmark.extended import trade_records
from network_benchmark.probes import ACCOUNT_PATH, ClobProbe, MakerWorkload, account_status
from network_benchmark.report import matched_trades


class ProbeTests(unittest.TestCase):
    def test_reference_trade_formats_keep_provider_timestamps(self):
        examples = {
            "binance": ({"e": "trade", "t": 5, "T": 10, "E": 12}, (5, 10, 12)),
            "coinbase": ({"type": "match", "trade_id": 5, "time": "stamp"}, (5, "stamp", None)),
            "kraken": ({"channel": "trade", "type": "update", "data": [
                {"trade_id": 5, "timestamp": "stamp"},
            ]}, (5, "stamp", None)),
            "bitstamp": ({"event": "trade", "data": {"id": 5, "microtimestamp": "stamp"}}, (5, "stamp", None)),
            "deribit": ({"method": "subscription", "params": {"data": [
                {"trade_id": "5", "timestamp": 10},
            ]}}, ("5", 10, None)),
        }
        for venue, (message, expected) in examples.items():
            with self.subTest(venue=venue):
                self.assertEqual(list(trade_records(venue, message)), [expected])

    def test_book_reuse_excludes_first_connection(self):
        with patch("network_benchmark.probes.http.client.HTTPSConnection") as https:
            connection = https.return_value
            connection.sock = None
            response = connection.getresponse.return_value
            response.status = 200
            response.read.return_value = b"{}"
            probe = ClobProbe(1)
            self.assertFalse(probe.book("123")["reused"])
            connection.sock = object()
            self.assertTrue(probe.book("123")["reused"])
            connection.request.assert_called_with("GET", "/book?token_id=123", headers={})

    def test_account_probe_signs_only_read_only_path(self):
        with (
            patch("network_benchmark.probes.time.time", return_value=42),
            patch("network_benchmark.probes.ClobProbe") as cls,
        ):
            probe = cls.return_value
            probe.get.return_value = {"status": 200, "body": b'{"closed_only":false}', "body_ms": 3.0}
            status = account_status(1, "0x" + "0" * 40, ("key", "c2VjcmV0", "passphrase"))
            path, headers = probe.get.call_args.args
            self.assertEqual(path, ACCOUNT_PATH)
            self.assertEqual(headers["POLY_TIMESTAMP"], "42")
            self.assertEqual(len(headers["POLY_SIGNATURE"]), 44)
            self.assertEqual(status, {"http_status": 200, "closed_only": False, "response_ms": 3.0})
            probe.close.assert_called_once()

    def test_threshold_counts_cover_every_sample(self):
        stat = MetricStats("ms", capacity=1)
        for value in (80, 110, 251):
            stat.add(value, True)
        self.assertEqual(stat.summary()["over_100_ms"], 2)
        self.assertEqual(stat.summary()["over_250_ms"], 1)

    def test_shadow_times_pair_and_withdraws_at_last_minute(self):
        workload = MakerWorkload()
        received_ns = 10_000_000_000
        workload.books = {"up": (0.50, 0.53, received_ns), "down": (0.47, 0.50, received_ns)}
        market = {"market": (["up", "down"], 800_000)}
        with patch("network_benchmark.probes.time.time_ns", return_value=0):
            self.assertEqual(workload.decision(100, received_ns, market), (1, 1))
            self.assertIsNone(workload.decision(100, received_ns + 10_000_000, market))
        with patch("network_benchmark.probes.time.time_ns", return_value=760_000_000_000):
            self.assertEqual(workload.decision(100, received_ns + 500_000_000, market), (0, 1))

    def test_matched_trades_use_id_and_timestamp(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            nodes = {"a": {}, "b": {}}
            for index, node in enumerate(nodes):
                (root / node).mkdir()
                common = {
                    "service": "binance_spot_trade",
                    "metric": "publish_to_receive_ms",
                    "details": {"trade_id": 64, "publish_epoch_ms": 20, "receive_epoch_ns": index * 1_000_000},
                }
                different = {**common, "details": {
                    **common["details"], "trade_id": 128, "publish_epoch_ms": 30 + index,
                }}
                (root / node / "samples.jsonl").write_text(
                    "".join(json.dumps(row) + "\n" for row in (common, different)),
                    encoding="utf-8",
                )
            samples = matched_trades(root, nodes, root)
            self.assertEqual(samples, {("a", "binance_spot_trade"): [0.0], ("b", "binance_spot_trade"): [1.0]})
            with (root / "matched_binance_trades.csv").open() as handle:
                self.assertEqual(len(list(csv.DictReader(handle))), 1)


if __name__ == "__main__":
    unittest.main()
