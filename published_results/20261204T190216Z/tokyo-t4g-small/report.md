# Polymarket 网络 Benchmark 报告

节点：tokyo-t4g-small
开始：2026-12-04T19:04:23.556+00:00
结束：2026-12-04T19:09:27.498+00:00
计划时长：0.08333333 小时
Polymarket 地区资格：受限（JP / 13）

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | event_age_estimate_ms | 32480 | 15.977 ms | 21.425 ms | 29.763 ms | 46.170 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 278 | 17.353 ms | 23.259 ms | 31.858 ms | 43.633 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 278 | 81.513 messages/s | 289.198 messages/s | 486.222 messages/s | 672.595 messages/s | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 804.773 ms | 804.773 ms | 804.773 ms | 804.773 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 868.380 ms | 868.380 ms | 868.380 ms | 868.380 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 12.690 ms | 57.832 ms | 66.736 ms | 68.961 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 11.668 ms | 392.102 ms | 467.879 ms | 486.823 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 17.448 ms | 195.293 ms | 228.916 ms | 237.322 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 41.608 ms | 643.396 ms | 763.318 ms | 793.299 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 3.397 ms | 57.295 ms | 66.318 ms | 68.574 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 10.708 ms | 268.759 ms | 319.204 ms | 331.815 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 22.701 ms | 314.992 ms | 373.088 ms | 387.612 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 37.535 ms | 639.373 ms | 758.455 ms | 788.226 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 295 | 516.642 messages/s | 850.194 messages/s | 1087.048 messages/s | 1580.694 messages/s | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 798.371 ms | 798.371 ms | 798.371 ms | 798.371 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 869.982 ms | 869.982 ms | 869.982 ms | 869.982 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 5 | 4.405 ms | 48.248 ms | 56.962 ms | 59.141 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 7.659 ms | 8.053 ms | 8.100 ms | 8.112 ms | 0 | 0 |
| binance_spot_clock | http_status | 5 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 5 | 33.917 ms | 189.621 ms | 220.337 ms | 228.017 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 5 | 12.395 ms | 13.807 ms | 14.051 ms | 14.113 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 1.809 ms | 2.129 ms | 2.162 ms | 2.171 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 5 | 13.272 ms | 67.530 ms | 78.331 ms | 81.031 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 32482 | 15.416 ms | 19.750 ms | 27.200 ms | 42.316 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 278 | 16.486 ms | 21.473 ms | 30.359 ms | 40.721 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 278 | 82.153 messages/s | 289.484 messages/s | 485.739 messages/s | 670.550 messages/s | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 865.493 ms | 865.493 ms | 865.493 ms | 865.493 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 866.621 ms | 866.621 ms | 866.621 ms | 866.621 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 2.098 ms | 55.695 ms | 66.239 ms | 68.875 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 0.686 ms | 329.372 ms | 395.082 ms | 411.510 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 23.166 ms | 251.459 ms | 296.641 ms | 307.937 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 25.731 ms | 636.517 ms | 758.090 ms | 788.483 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.356 ms | 3.763 ms | 7.569 ms | 33.952 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 131.447 ms | 148.047 ms | 252.725 ms | 464.626 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 292.800 ms | 318.554 ms | 506.425 ms | 717.729 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 69.754 ms | 74.621 ms | 77.476 ms | 81.072 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 81.268 ms | 84.146 ms | 86.055 ms | 247.010 ms | 0 | 0 |
| polymarket_clob | dns_ms | 120 | 1.558 ms | 8.121 ms | 36.738 ms | 57.596 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 277.088 ms | 323.049 ms | 762.448 ms | 768.963 ms | 0 | 0 |
| polymarket_clob | http_status | 120 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 120 | 307.144 ms | 639.118 ms | 790.227 ms | 796.839 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -769.024 ms | 1.237 ms | 26.691 ms | 47.595 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 2.266 ms | 3.181 ms | 49.752 ms | 69.361 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 15.048 ms | 81.447 ms | 209.445 ms | 241.755 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 6 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 12 | 3.863 ms | 6.548 ms | 6.581 ms | 6.590 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 12 | 167.418 ms | 168.319 ms | 168.714 ms | 168.813 ms | 0 | 0 |
| polymarket_gamma | http_status | 12 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 12 | 372.983 ms | 679.387 ms | 720.343 ms | 730.582 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 12 | 87.967 ms | 153.926 ms | 156.620 ms | 157.294 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 12 | 106.869 ms | 278.431 ms | 315.304 ms | 324.522 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 7.169 ms | 7.169 ms | 7.169 ms | 7.169 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 234.321 ms | 234.321 ms | 234.321 ms | 234.321 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 396.809 ms | 396.809 ms | 396.809 ms | 396.809 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 63.602 ms | 63.602 ms | 63.602 ms | 63.602 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 81.501 ms | 81.501 ms | 81.501 ms | 81.501 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 148943 | 1565.543 ms | 16311.911 ms | 18613.469 ms | 18932.259 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 282 | 522.023 ms | 15977.837 ms | 18131.988 ms | 18904.121 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 285 | 462.966 messages/s | 936.226 messages/s | 1461.553 messages/s | 1674.908 messages/s | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 2 | 1157.174 ms | 1471.412 ms | 1499.345 ms | 1506.328 ms | 0 | 0 |
| polymarket_market_ws | ws_disconnect | 1 | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 0 | 0 |
| polymarket_market_ws | ws_error | 0 | — | — | — | — | 1 | 0 |
| polymarket_market_ws | ws_first_message_ms | 2 | 1393.294 ms | 1711.699 ms | 1740.002 ms | 1747.077 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 2.576 ms | 2.885 ms | 2.925 ms | 2.935 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 87.016 ms | 528.279 ms | 616.523 ms | 638.584 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 98.751 ms | 156.221 ms | 167.643 ms | 170.499 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 188.396 ms | 687.462 ms | 787.257 ms | 812.206 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |

## 口径

- event_age_estimate_ms uses the local clock for Polymarket and a midpoint clock-offset estimate for Binance when available. Polymarket /time has one-second resolution and is recorded separately. Keep the system clock synchronized.
- CLOB measurements use read-only GET requests. They do not measure order acceptance or cancel latency.
- Polygon measurements use eth_blockNumber, eth_getBlockByNumber, and read-only eth_call. No transaction is broadcast.
- Chainlink feed age is an on-chain updatedAt freshness proxy and does not reproduce the market settlement TWAP.
- Polymarket geoblock status reports location eligibility from the public endpoint. It does not verify account permissions or order acceptance.
- Quantiles use a bounded random reservoir after 100000 observations per metric. Check quantile_sample_size for each result.

原始探测记录保存在 `samples.jsonl`，完整结构化结果保存在 `summary.json`。
