# Polymarket 网络 Benchmark 报告

节点：dublin-t4g-small
开始：2026-12-04T19:04:41.895+00:00
结束：2026-12-04T19:09:45.495+00:00
计划时长：0.08333333 小时
Polymarket 地区资格：受限（IE / L）

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | event_age_estimate_ms | 31838 | 119.620 ms | 125.745 ms | 174.596 ms | 333.841 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 276 | 120.969 ms | 127.024 ms | 167.564 ms | 333.537 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 276 | 80.763 messages/s | 289.596 messages/s | 486.936 messages/s | 672.501 messages/s | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 1592.825 ms | 1592.825 ms | 1592.825 ms | 1592.825 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1917.587 ms | 1917.587 ms | 1917.587 ms | 1917.587 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 3.290 ms | 8.837 ms | 9.216 ms | 9.311 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 216.632 ms | 557.515 ms | 625.285 ms | 642.227 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 424.506 ms | 585.382 ms | 616.593 ms | 624.395 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 642.293 ms | 1150.785 ms | 1252.297 ms | 1277.674 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 3.665 ms | 9.116 ms | 9.623 ms | 9.750 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 210.308 ms | 487.737 ms | 541.571 ms | 555.030 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 218.311 ms | 427.659 ms | 468.544 ms | 478.765 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 439.152 ms | 923.062 ms | 1019.609 ms | 1043.746 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 294 | 508.346 messages/s | 890.384 messages/s | 1225.572 messages/s | 1553.632 messages/s | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 1352.758 ms | 1352.758 ms | 1352.758 ms | 1352.758 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 1430.510 ms | 1430.510 ms | 1430.510 ms | 1430.510 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 5 | 2.486 ms | 5.618 ms | 5.901 ms | 5.972 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 209.266 ms | 295.945 ms | 312.951 ms | 317.203 ms | 0 | 0 |
| binance_spot_clock | http_status | 5 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 5 | 247.633 ms | 436.989 ms | 474.360 ms | 483.702 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 5 | 18.182 ms | 19.585 ms | 19.744 ms | 19.784 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 0.500 ms | 0.685 ms | 0.709 ms | 0.716 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 5 | 24.256 ms | 65.531 ms | 73.465 ms | 75.449 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 31856 | 119.531 ms | 124.884 ms | 144.428 ms | 235.349 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 276 | 121.020 ms | 126.538 ms | 149.174 ms | 234.018 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 276 | 80.875 messages/s | 294.724 messages/s | 468.418 messages/s | 670.083 messages/s | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 1599.308 ms | 1599.308 ms | 1599.308 ms | 1599.308 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 1758.823 ms | 1758.823 ms | 1758.823 ms | 1758.823 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 4.962 ms | 11.568 ms | 12.728 ms | 13.018 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 201.979 ms | 613.034 ms | 690.672 ms | 710.082 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 213.796 ms | 303.599 ms | 320.735 ms | 325.020 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 421.728 ms | 927.707 ms | 1024.201 ms | 1048.324 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.372 ms | 4.275 ms | 56.859 ms | 73.297 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 32.738 ms | 88.804 ms | 98.854 ms | 144.459 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 97.223 ms | 257.247 ms | 316.959 ms | 573.207 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 20.019 ms | 74.564 ms | 77.768 ms | 91.132 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 33.846 ms | 135.047 ms | 139.534 ms | 228.780 ms | 0 | 0 |
| polymarket_clob | book_response_error | 0 | — | — | — | — | 3 | 0 |
| polymarket_clob | dns_ms | 120 | 1.741 ms | 8.698 ms | 56.190 ms | 68.571 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 59.024 ms | 91.978 ms | 148.697 ms | 151.649 ms | 0 | 0 |
| polymarket_clob | http_status | 117 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 3 | 0 |
| polymarket_clob | http_total_ms | 120 | 86.544 ms | 240.093 ms | 505.049 ms | 621.517 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -782.192 ms | -680.084 ms | -423.106 ms | -164.938 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 0.967 ms | 1.364 ms | 2.091 ms | 3.276 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 14.526 ms | 80.483 ms | 221.908 ms | 411.350 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 6 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 12 | 1.713 ms | 10.805 ms | 11.036 ms | 11.093 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 12 | 3.991 ms | 9.929 ms | 10.234 ms | 10.311 ms | 0 | 0 |
| polymarket_gamma | http_status | 12 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 12 | 38.817 ms | 437.375 ms | 474.136 ms | 483.326 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 12 | 0.550 ms | 35.101 ms | 60.366 ms | 66.683 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 12 | 18.587 ms | 313.165 ms | 316.012 ms | 316.724 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 61.446 ms | 61.446 ms | 61.446 ms | 61.446 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 94.510 ms | 94.510 ms | 94.510 ms | 94.510 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 241.163 ms | 241.163 ms | 241.163 ms | 241.163 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 0.934 ms | 0.934 ms | 0.934 ms | 0.934 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 19.780 ms | 19.780 ms | 19.780 ms | 19.780 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 144293 | 16.616 ms | 64.599 ms | 145.140 ms | 3410.362 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 285 | 40.350 ms | 168.013 ms | 1708.180 ms | 2405.497 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 290 | 426.397 messages/s | 1054.862 messages/s | 1747.397 messages/s | 1944.921 messages/s | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 804.978 ms | 804.978 ms | 804.978 ms | 804.978 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 880.210 ms | 880.210 ms | 880.210 ms | 880.210 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 4.361 ms | 9.476 ms | 9.912 ms | 10.022 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 0.697 ms | 120.495 ms | 144.453 ms | 150.443 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 12.400 ms | 510.374 ms | 609.713 ms | 634.548 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 17.512 ms | 640.275 ms | 764.248 ms | 795.241 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |

## 口径

- event_age_estimate_ms uses the local clock for Polymarket and a midpoint clock-offset estimate for Binance when available. Polymarket /time has one-second resolution and is recorded separately. Keep the system clock synchronized.
- CLOB measurements use read-only GET requests. They do not measure order acceptance or cancel latency.
- Polygon measurements use eth_blockNumber, eth_getBlockByNumber, and read-only eth_call. No transaction is broadcast.
- Chainlink feed age is an on-chain updatedAt freshness proxy and does not reproduce the market settlement TWAP.
- Polymarket geoblock status reports location eligibility from the public endpoint. It does not verify account permissions or order acceptance.
- Quantiles use a bounded random reservoir after 100000 observations per metric. Check quantile_sample_size for each result.

原始探测记录保存在 `samples.jsonl`，完整结构化结果保存在 `summary.json`。
