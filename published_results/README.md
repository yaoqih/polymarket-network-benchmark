# Polymarket BTC Network Benchmark Results

These artifacts contain the completed read-only AWS region tests from 2026-12-04 UTC.
They compare network paths and public market data. They do not demonstrate that a
production order was accepted.

## Reports

- [Cross-region Coinbase, Kraken, Binance, and Polymarket matrix](20261204T232300Z-venues/REPORT.md)
- [Coinbase and Kraken per-node latency table](20261204T232300Z-venues/reference.csv)
- [Other venue and Polymarket per-node table](20261204T232300Z-venues/venues.csv)
- [Coinbase same-trade cross-region arrivals](20261204T232300Z-venues/matched_trades.csv)
- [Tokyo-to-Zurich relay, Chainlink, and CLOB details](20261204T230000Z-extended/REPORT.md)
- [VPC peering same-trade comparison](20261204T230000Z-extended/matched_relay.csv)
- [Dublin, Madrid, Stockholm, and Zurich 30-minute test](20261204T211500Z/REPORT.md)
- [Five-region initial test](20261204T190216Z/REPORT.md)

Each node directory includes its structured summary, run configuration, and
single-node Markdown report. Large per-message captures and secrets are excluded.
Matched-trade CSVs are included for detailed latency comparisons.

## Method

Instances used Amazon Linux 2023 ARM64 `t4g.small`. Node comparisons were
time-aligned where noted. WebSocket Ping/Pong RTT, event-to-application arrival,
warm CLOB book GET, and same-trade arrival are separate measurements.

The extended capture received no usable 60-second Chainlink TWAP frames from the
legacy public RTDS topic. Chainlink TWAP over PolyBolt requires Chainlink
credentials. AWS Local Zone availability did not include Amsterdam, so there is
no Amsterdam node sample.

Published reports show the exit IP geoblock response. `allowed` is not a
production order admission result. The local account read-only check returned
HTTP 401. No production order or cancellation was sent. The current workspace
does not contain the V3 strategy replay, so shadow-decision measurements are
standalone workloads, not V3 end-to-end timings.

AWS instance, EBS, network, IAM, and temporary S3 cleanup checks passed. Account,
instance, VPC, security group, public IP, and temporary bucket identifiers were
removed from the public run summaries.
