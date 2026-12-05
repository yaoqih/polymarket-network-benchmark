# Polymarket 网络 Benchmark 报告

节点：ohio-t4g-small
开始：2026-12-04T19:04:36.242+00:00
结束：2026-12-04T19:09:39.757+00:00
计划时长：0.08333333 小时
Polymarket 地区资格：受限（US / OH）

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | event_age_estimate_ms | 31905 | 72.107 ms | 102.356 ms | 124.051 ms | 159.519 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 277 | 73.063 ms | 121.071 ms | 132.822 ms | 158.232 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 277 | 81.624 messages/s | 287.062 messages/s | 486.963 messages/s | 670.807 messages/s | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 1354.148 ms | 1354.148 ms | 1354.148 ms | 1354.148 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1440.181 ms | 1440.181 ms | 1440.181 ms | 1440.181 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 3.843 ms | 3.979 ms | 3.987 ms | 3.989 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 142.500 ms | 601.703 ms | 692.172 ms | 714.790 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 287.615 ms | 437.134 ms | 466.331 ms | 473.630 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 437.783 ms | 1042.281 ms | 1162.533 ms | 1192.596 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 3.099 ms | 3.917 ms | 4.068 ms | 4.106 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 141.023 ms | 531.972 ms | 608.217 ms | 627.278 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 149.591 ms | 357.137 ms | 397.865 ms | 408.046 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 297.675 ms | 892.423 ms | 1010.172 ms | 1039.610 ms | 0 | 0 |
| binance_spot_bookticker | ws_disconnect | 14 | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 0 | 0 |
| binance_spot_bookticker | ws_error | 0 | — | — | — | — | 14 | 0 |
| binance_spot_clock | dns_ms | 5 | 10.876 ms | 60.234 ms | 69.865 ms | 72.272 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 2.218 ms | 3.124 ms | 3.269 ms | 3.305 ms | 0 | 0 |
| binance_spot_clock | http_status | 0 | — | — | — | — | 5 | 0 |
| binance_spot_clock | http_total_ms | 5 | 46.718 ms | 201.888 ms | 231.967 ms | 239.487 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 0.921 ms | 1.249 ms | 1.254 ms | 1.255 ms | 0 | 0 |
| binance_spot_clock | time_parse_error | 0 | — | — | — | — | 5 | 0 |
| binance_spot_clock | tls_ms | 5 | 24.039 ms | 76.982 ms | 87.501 ms | 90.131 ms | 0 | 0 |
| binance_spot_trade | ws_disconnect | 14 | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 0 | 0 |
| binance_spot_trade | ws_error | 0 | — | — | — | — | 14 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 3.532 ms | 3.839 ms | 3.888 ms | 3.900 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 149.259 ms | 344.312 ms | 382.816 ms | 392.442 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 153.822 ms | 545.508 ms | 623.641 ms | 643.174 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 300.279 ms | 892.956 ms | 1010.352 ms | 1039.701 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.355 ms | 5.036 ms | 29.291 ms | 69.545 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 24.634 ms | 70.104 ms | 92.320 ms | 101.725 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 79.685 ms | 235.374 ms | 300.300 ms | 645.624 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 14.949 ms | 56.287 ms | 72.933 ms | 79.506 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 28.794 ms | 82.112 ms | 139.965 ms | 141.163 ms | 0 | 0 |
| polymarket_clob | book_response_error | 0 | — | — | — | — | 2 | 0 |
| polymarket_clob | dns_ms | 120 | 1.570 ms | 2.993 ms | 8.461 ms | 9.134 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 146.558 ms | 223.976 ms | 308.915 ms | 331.630 ms | 0 | 0 |
| polymarket_clob | http_status | 118 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 2 | 0 |
| polymarket_clob | http_total_ms | 120 | 174.433 ms | 321.985 ms | 650.862 ms | 881.652 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -111.717 ms | -79.462 ms | -25.139 ms | -1.186 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 1.346 ms | 1.986 ms | 68.570 ms | 87.583 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 15.462 ms | 80.085 ms | 339.411 ms | 561.268 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 6 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 12 | 1.582 ms | 31.904 ms | 60.616 ms | 67.794 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 12 | 4.496 ms | 68.860 ms | 69.879 ms | 70.134 ms | 0 | 0 |
| polymarket_gamma | http_status | 12 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 12 | 35.567 ms | 379.850 ms | 519.308 ms | 554.172 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 12 | 0.727 ms | 30.842 ms | 59.605 ms | 66.796 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 12 | 13.736 ms | 229.948 ms | 370.230 ms | 405.301 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 4.412 ms | 4.412 ms | 4.412 ms | 4.412 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 146.413 ms | 146.413 ms | 146.413 ms | 146.413 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 313.125 ms | 313.125 ms | 313.125 ms | 313.125 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 0.895 ms | 0.895 ms | 0.895 ms | 0.895 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 151.866 ms | 151.866 ms | 151.866 ms | 151.866 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 144190 | 72.220 ms | 2064.893 ms | 2914.294 ms | 3917.463 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 288 | 102.904 ms | 2045.448 ms | 2829.858 ms | 3888.177 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 291 | 457.485 messages/s | 833.441 messages/s | 1353.156 messages/s | 2065.915 messages/s | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 1237.762 ms | 1237.762 ms | 1237.762 ms | 1237.762 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 1433.452 ms | 1433.452 ms | 1433.452 ms | 1433.452 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 11.098 ms | 59.340 ms | 68.926 ms | 71.322 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 1.074 ms | 6.031 ms | 6.980 ms | 7.217 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 12.663 ms | 647.926 ms | 774.933 ms | 806.684 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 23.255 ms | 713.752 ms | 851.434 ms | 885.855 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |

## 口径

- event_age_estimate_ms uses the local clock for Polymarket and a midpoint clock-offset estimate for Binance when available. Polymarket /time has one-second resolution and is recorded separately. Keep the system clock synchronized.
- CLOB measurements use read-only GET requests. They do not measure order acceptance or cancel latency.
- Polygon measurements use eth_blockNumber, eth_getBlockByNumber, and read-only eth_call. No transaction is broadcast.
- Chainlink feed age is an on-chain updatedAt freshness proxy and does not reproduce the market settlement TWAP.
- Polymarket geoblock status reports location eligibility from the public endpoint. It does not verify account permissions or order acceptance.
- Quantiles use a bounded random reservoir after 100000 observations per metric. Check quantile_sample_size for each result.

原始探测记录保存在 `samples.jsonl`，完整结构化结果保存在 `summary.json`。
