# Polymarket 网络 Benchmark 报告

节点：frankfurt-t4g-small
开始：2026-12-04T19:03:39.340+00:00
结束：2026-12-04T19:08:42.659+00:00
计划时长：0.08333333 小时
Polymarket 地区资格：受限（DE / HE）

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | event_age_estimate_ms | 36309 | 149.001 ms | 168.777 ms | 361.707 ms | 424.135 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 279 | 149.556 ms | 159.865 ms | 231.397 ms | 423.525 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 279 | 82.484 messages/s | 340.520 messages/s | 703.121 messages/s | 1067.883 messages/s | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 1020.912 ms | 1020.912 ms | 1020.912 ms | 1020.912 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1098.766 ms | 1098.766 ms | 1098.766 ms | 1098.766 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 12.213 ms | 18.938 ms | 20.116 ms | 20.411 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 238.845 ms | 252.065 ms | 253.016 ms | 253.253 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 489.138 ms | 501.340 ms | 502.631 ms | 502.954 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 746.940 ms | 762.611 ms | 763.717 ms | 763.993 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 12.375 ms | 19.136 ms | 20.329 ms | 20.627 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 239.744 ms | 267.825 ms | 271.201 ms | 272.045 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 251.359 ms | 254.315 ms | 254.590 ms | 254.659 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 503.700 ms | 530.870 ms | 533.605 ms | 534.289 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 296 | 528.858 messages/s | 957.635 messages/s | 1245.928 messages/s | 1751.045 messages/s | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 698.525 ms | 698.525 ms | 698.525 ms | 698.525 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 735.625 ms | 735.625 ms | 735.625 ms | 735.625 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 5 | 3.455 ms | 12.178 ms | 13.810 ms | 14.218 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 243.810 ms | 246.919 ms | 247.363 ms | 247.474 ms | 0 | 0 |
| binance_spot_clock | http_status | 5 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 5 | 301.348 ms | 310.138 ms | 310.769 ms | 310.926 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 5 | 19.559 ms | 26.178 ms | 27.220 ms | 27.481 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 0.367 ms | 3.762 ms | 4.374 ms | 4.527 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 5 | 14.234 ms | 27.020 ms | 29.390 ms | 29.983 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 36312 | 136.831 ms | 201.902 ms | 381.909 ms | 399.805 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 279 | 137.408 ms | 147.711 ms | 377.552 ms | 397.393 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 279 | 83.438 messages/s | 340.962 messages/s | 595.717 messages/s | 1271.019 messages/s | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 735.072 ms | 735.072 ms | 735.072 ms | 735.072 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 1035.397 ms | 1035.397 ms | 1035.397 ms | 1035.397 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 3.395 ms | 9.628 ms | 10.243 ms | 10.397 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 245.506 ms | 259.875 ms | 262.429 ms | 263.067 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 239.537 ms | 260.964 ms | 262.419 ms | 262.782 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 487.921 ms | 528.916 ms | 532.400 ms | 533.271 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.345 ms | 3.972 ms | 10.175 ms | 30.747 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 43.828 ms | 47.806 ms | 53.076 ms | 58.480 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 69.527 ms | 79.906 ms | 97.404 ms | 151.822 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 0.896 ms | 1.131 ms | 1.982 ms | 14.226 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 14.557 ms | 19.115 ms | 34.030 ms | 58.342 ms | 0 | 0 |
| polymarket_clob | book_response_error | 0 | — | — | — | — | 3 | 0 |
| polymarket_clob | dns_ms | 120 | 1.546 ms | 4.047 ms | 4.891 ms | 9.753 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 72.355 ms | 102.779 ms | 116.977 ms | 122.658 ms | 0 | 0 |
| polymarket_clob | http_status | 117 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 3 | 0 |
| polymarket_clob | http_total_ms | 120 | 101.319 ms | 137.813 ms | 154.359 ms | 157.499 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -680.702 ms | -657.571 ms | -654.087 ms | -653.163 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 1.144 ms | 2.478 ms | 7.789 ms | 9.831 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 16.164 ms | 27.366 ms | 51.052 ms | 57.324 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 6 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 12 | 6.688 ms | 28.080 ms | 29.634 ms | 30.022 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 12 | 5.391 ms | 8.874 ms | 10.231 ms | 10.571 ms | 0 | 0 |
| polymarket_gamma | http_status | 12 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 12 | 54.490 ms | 78.118 ms | 82.490 ms | 83.583 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 12 | 0.344 ms | 5.394 ms | 6.021 ms | 6.178 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 12 | 16.881 ms | 44.933 ms | 52.087 ms | 53.876 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 12.749 ms | 12.749 ms | 12.749 ms | 12.749 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 166.234 ms | 166.234 ms | 166.234 ms | 166.234 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 219.283 ms | 219.283 ms | 219.283 ms | 219.283 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 0.895 ms | 0.895 ms | 0.895 ms | 0.895 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 28.656 ms | 28.656 ms | 28.656 ms | 28.656 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 151819 | 22.856 ms | 218.359 ms | 502.955 ms | 3416.356 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 290 | 40.090 ms | 244.982 ms | 693.108 ms | 3174.508 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 293 | 450.823 messages/s | 1091.681 messages/s | 1649.401 messages/s | 2068.663 messages/s | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 147.253 ms | 147.253 ms | 147.253 ms | 147.253 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 183.594 ms | 183.594 ms | 183.594 ms | 183.594 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 22.885 ms | 34.475 ms | 36.161 ms | 36.582 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 0.430 ms | 11.246 ms | 13.401 ms | 13.940 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 14.195 ms | 17.060 ms | 17.186 ms | 17.218 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 37.725 ms | 62.503 ms | 66.246 ms | 67.182 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |

## 口径

- event_age_estimate_ms uses the local clock for Polymarket and a midpoint clock-offset estimate for Binance when available. Polymarket /time has one-second resolution and is recorded separately. Keep the system clock synchronized.
- CLOB measurements use read-only GET requests. They do not measure order acceptance or cancel latency.
- Polygon measurements use eth_blockNumber, eth_getBlockByNumber, and read-only eth_call. No transaction is broadcast.
- Chainlink feed age is an on-chain updatedAt freshness proxy and does not reproduce the market settlement TWAP.
- Polymarket geoblock status reports location eligibility from the public endpoint. It does not verify account permissions or order acceptance.
- Quantiles use a bounded random reservoir after 100000 observations per metric. Check quantile_sample_size for each result.

原始探测记录保存在 `samples.jsonl`，完整结构化结果保存在 `summary.json`。
