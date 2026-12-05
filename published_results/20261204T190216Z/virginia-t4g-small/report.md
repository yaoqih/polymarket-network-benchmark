# Polymarket 网络 Benchmark 报告

节点：virginia-t4g-small
开始：2026-12-04T19:04:11.859+00:00
结束：2026-12-04T19:09:15.299+00:00
计划时长：0.08333333 小时
Polymarket 地区资格：受限（US / VA）

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | event_age_estimate_ms | 32649 | 76.196 ms | 103.619 ms | 126.950 ms | 220.755 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 279 | 77.309 ms | 124.097 ms | 134.775 ms | 192.883 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 279 | 82.461 messages/s | 291.207 messages/s | 479.606 messages/s | 670.701 messages/s | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 1195.087 ms | 1195.087 ms | 1195.087 ms | 1195.087 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1283.373 ms | 1283.373 ms | 1283.373 ms | 1283.373 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 5.997 ms | 59.732 ms | 69.944 ms | 72.497 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 162.531 ms | 419.110 ms | 470.260 ms | 483.047 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 315.504 ms | 444.648 ms | 470.277 ms | 476.685 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 481.936 ms | 922.869 ms | 1010.509 ms | 1032.419 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 4.882 ms | 61.026 ms | 69.914 ms | 72.135 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 156.664 ms | 487.273 ms | 551.354 ms | 567.374 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 167.985 ms | 229.933 ms | 241.208 ms | 244.027 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 332.367 ms | 773.572 ms | 861.733 ms | 883.773 ms | 0 | 0 |
| binance_spot_bookticker | ws_disconnect | 14 | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 0 | 0 |
| binance_spot_bookticker | ws_error | 0 | — | — | — | — | 14 | 0 |
| binance_spot_clock | dns_ms | 5 | 10.151 ms | 11.365 ms | 11.438 ms | 11.456 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 2.882 ms | 4.302 ms | 4.510 ms | 4.562 ms | 0 | 0 |
| binance_spot_clock | http_status | 0 | — | — | — | — | 5 | 0 |
| binance_spot_clock | http_total_ms | 5 | 49.048 ms | 139.745 ms | 157.352 ms | 161.754 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 1.239 ms | 51.715 ms | 61.781 ms | 64.297 ms | 0 | 0 |
| binance_spot_clock | time_parse_error | 0 | — | — | — | — | 5 | 0 |
| binance_spot_clock | tls_ms | 5 | 19.092 ms | 31.473 ms | 33.311 ms | 33.770 ms | 0 | 0 |
| binance_spot_trade | ws_disconnect | 14 | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 0 | 0 |
| binance_spot_trade | ws_error | 0 | — | — | — | — | 14 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 4.300 ms | 57.964 ms | 68.210 ms | 70.772 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 152.425 ms | 298.765 ms | 326.880 ms | 333.909 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 163.558 ms | 417.726 ms | 467.287 ms | 479.678 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 320.568 ms | 774.178 ms | 862.500 ms | 884.580 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.426 ms | 5.742 ms | 29.878 ms | 81.102 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 56.501 ms | 80.360 ms | 89.286 ms | 149.334 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 94.678 ms | 236.458 ms | 238.840 ms | 482.669 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 7.197 ms | 7.740 ms | 58.280 ms | 67.687 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 20.335 ms | 77.617 ms | 137.945 ms | 159.591 ms | 0 | 0 |
| polymarket_clob | dns_ms | 120 | 1.807 ms | 5.350 ms | 8.652 ms | 33.315 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 133.598 ms | 178.878 ms | 287.289 ms | 321.622 ms | 0 | 0 |
| polymarket_clob | http_status | 120 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 120 | 165.468 ms | 312.450 ms | 559.599 ms | 715.540 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -468.774 ms | -419.191 ms | -396.347 ms | -387.528 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 1.754 ms | 3.391 ms | 33.072 ms | 69.718 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 16.009 ms | 84.699 ms | 230.332 ms | 480.119 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 6 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 12 | 5.205 ms | 12.487 ms | 12.691 ms | 12.742 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 12 | 6.419 ms | 75.592 ms | 79.064 ms | 79.932 ms | 0 | 0 |
| polymarket_gamma | http_status | 12 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 12 | 48.774 ms | 439.225 ms | 471.345 ms | 479.375 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 12 | 1.394 ms | 38.427 ms | 65.661 ms | 72.470 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 12 | 22.627 ms | 196.505 ms | 231.022 ms | 239.652 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 7.300 ms | 7.300 ms | 7.300 ms | 7.300 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 75.222 ms | 75.222 ms | 75.222 ms | 75.222 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 226.929 ms | 226.929 ms | 226.929 ms | 226.929 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 1.683 ms | 1.683 ms | 1.683 ms | 1.683 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 74.293 ms | 74.293 ms | 74.293 ms | 74.293 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 158543 | 72.296 ms | 3410.470 ms | 4557.097 ms | 4843.511 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 290 | 100.842 ms | 3212.398 ms | 4514.612 ms | 4793.599 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 291 | 486.403 messages/s | 1109.139 messages/s | 1445.482 messages/s | 1591.780 messages/s | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 1038.472 ms | 1038.472 ms | 1038.472 ms | 1038.472 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 1197.144 ms | 1197.144 ms | 1197.144 ms | 1197.144 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 16.791 ms | 62.996 ms | 72.090 ms | 74.364 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 1.281 ms | 125.666 ms | 150.494 ms | 156.701 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 12.834 ms | 402.054 ms | 474.650 ms | 492.799 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 30.966 ms | 590.003 ms | 697.254 ms | 724.067 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |

## 口径

- event_age_estimate_ms uses the local clock for Polymarket and a midpoint clock-offset estimate for Binance when available. Polymarket /time has one-second resolution and is recorded separately. Keep the system clock synchronized.
- CLOB measurements use read-only GET requests. They do not measure order acceptance or cancel latency.
- Polygon measurements use eth_blockNumber, eth_getBlockByNumber, and read-only eth_call. No transaction is broadcast.
- Chainlink feed age is an on-chain updatedAt freshness proxy and does not reproduce the market settlement TWAP.
- Polymarket geoblock status reports location eligibility from the public endpoint. It does not verify account permissions or order acceptance.
- Quantiles use a bounded random reservoir after 100000 observations per metric. Check quantile_sample_size for each result.

原始探测记录保存在 `samples.jsonl`，完整结构化结果保存在 `summary.json`。
