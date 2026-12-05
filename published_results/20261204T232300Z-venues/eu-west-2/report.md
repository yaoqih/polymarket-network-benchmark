# Polymarket 网络 Benchmark 报告

节点：eu-west-2
开始：2026-12-04T23:28:00.335+00:00
结束：2026-12-04T23:33:04.170+00:00
计划时长：0.08333334 小时
Polymarket 地区资格：受限（GB / ENG）
账户只读预检：not_configured

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 42028 | 0.005 ms | 0.014 ms | 0.023 ms | 0.571 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 42028 | 124.550 ms | 146.065 ms | 156.455 ms | 188.315 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 292 | 127.306 ms | 150.323 ms | 166.517 ms | 183.834 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 42027 | 0.047 ms | 44.141 ms | 97.219 ms | 294.088 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 292 | 123.322 messages/s | 280.021 messages/s | 403.289 messages/s | 481.576 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 29 | 220.043 ms | 226.849 ms | 269.827 ms | 286.226 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 42028 | 109.993 ms | 119.154 ms | 130.353 ms | 174.931 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 42028 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 42028 | 110.478 ms | 121.679 ms | 133.606 ms | 174.931 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 934.187 ms | 934.187 ms | 934.187 ms | 934.187 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1051.404 ms | 1051.404 ms | 1051.404 ms | 1051.404 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 6.236 ms | 27.747 ms | 30.259 ms | 30.887 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 216.984 ms | 228.987 ms | 230.750 ms | 231.191 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 439.446 ms | 472.928 ms | 478.584 ms | 479.999 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 682.200 ms | 699.884 ms | 702.449 ms | 703.091 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 6.310 ms | 29.485 ms | 31.038 ms | 31.426 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 222.853 ms | 236.164 ms | 238.166 ms | 238.667 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 226.546 ms | 249.110 ms | 252.393 ms | 253.214 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 471.252 ms | 492.494 ms | 494.591 ms | 495.116 ms | 0 | 0 |
| binance_spot_bookticker | decode_ms | 158710 | 0.009 ms | 0.018 ms | 0.025 ms | 2.749 ms | 0 | 0 |
| binance_spot_bookticker | message_gap_ms | 158709 | 0.839 ms | 8.824 ms | 23.010 ms | 238.806 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 297 | 505.522 messages/s | 829.749 messages/s | 927.478 messages/s | 1033.367 messages/s | 0 | 0 |
| binance_spot_bookticker | ping_rtt_ms | 29 | 223.020 ms | 228.421 ms | 229.496 ms | 229.517 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 718.646 ms | 718.646 ms | 718.646 ms | 718.646 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 864.356 ms | 864.356 ms | 864.356 ms | 864.356 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 5 | 1.635 ms | 2.095 ms | 2.128 ms | 2.136 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 218.890 ms | 259.105 ms | 266.958 ms | 268.922 ms | 0 | 0 |
| binance_spot_clock | http_status | 5 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 5 | 246.216 ms | 290.864 ms | 298.775 ms | 300.753 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 5 | 13.962 ms | 30.021 ms | 32.747 ms | 33.428 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 0.611 ms | 1.257 ms | 1.368 ms | 1.396 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 5 | 13.567 ms | 15.851 ms | 16.063 ms | 16.115 ms | 0 | 0 |
| binance_spot_trade | decode_ms | 42046 | 0.005 ms | 0.019 ms | 0.027 ms | 0.454 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 42046 | 121.233 ms | 142.062 ms | 151.523 ms | 183.781 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 291 | 123.726 ms | 145.299 ms | 160.630 ms | 180.041 ms | 0 | 0 |
| binance_spot_trade | message_gap_ms | 42045 | 0.056 ms | 44.160 ms | 97.110 ms | 294.480 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 291 | 124.875 messages/s | 285.360 messages/s | 370.578 messages/s | 508.290 messages/s | 0 | 0 |
| binance_spot_trade | ping_rtt_ms | 29 | 222.884 ms | 229.886 ms | 268.064 ms | 282.322 ms | 0 | 0 |
| binance_spot_trade | publish_to_receive_ms | 42046 | 106.789 ms | 113.276 ms | 125.478 ms | 150.352 ms | 0 | 0 |
| binance_spot_trade | trade_to_publish_ms | 42046 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_receive_ms | 42046 | 107.312 ms | 115.308 ms | 128.704 ms | 155.072 ms | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 671.604 ms | 671.604 ms | 671.604 ms | 671.604 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 799.481 ms | 799.481 ms | 799.481 ms | 799.481 ms | 0 | 0 |
| binance_spot_trade_443 | decode_ms | 42041 | 0.005 ms | 0.016 ms | 0.026 ms | 4.957 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_estimate_ms | 42041 | 123.760 ms | 144.608 ms | 154.061 ms | 185.978 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_interval_p95_ms | 291 | 126.428 ms | 147.866 ms | 163.847 ms | 182.507 ms | 0 | 0 |
| binance_spot_trade_443 | message_gap_ms | 42040 | 0.050 ms | 44.170 ms | 97.111 ms | 294.316 ms | 0 | 0 |
| binance_spot_trade_443 | messages_per_second | 291 | 123.613 messages/s | 283.024 messages/s | 403.457 messages/s | 481.493 messages/s | 0 | 0 |
| binance_spot_trade_443 | ping_rtt_ms | 29 | 225.772 ms | 235.353 ms | 290.278 ms | 311.059 ms | 0 | 0 |
| binance_spot_trade_443 | publish_to_receive_ms | 42041 | 109.262 ms | 116.693 ms | 127.811 ms | 168.389 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_publish_ms | 42041 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_receive_ms | 42041 | 109.830 ms | 118.603 ms | 131.442 ms | 168.389 ms | 0 | 0 |
| binance_spot_trade_443 | ws_connect_ms | 1 | 719.382 ms | 719.382 ms | 719.382 ms | 719.382 ms | 0 | 0 |
| binance_spot_trade_443 | ws_first_message_ms | 1 | 899.319 ms | 899.319 ms | 899.319 ms | 899.319 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 6.127 ms | 24.947 ms | 27.510 ms | 28.151 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 209.001 ms | 260.731 ms | 266.134 ms | 267.485 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 222.696 ms | 230.006 ms | 230.235 ms | 230.292 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 458.790 ms | 493.804 ms | 499.190 ms | 500.536 ms | 0 | 0 |
| maker_shadow | evaluation_ms | 2763 | 0.047 ms | 0.065 ms | 0.084 ms | 1.158 ms | 0 | 0 |
| maker_shadow | receive_to_intent_ms | 34 | 0.112 ms | 0.145 ms | 0.227 ms | 0.260 ms | 0 | 0 |
| maker_shadow | trade_to_intent_ms | 34 | 106.583 ms | 107.960 ms | 118.620 ms | 123.743 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 4 | 66.354 ms | 104.442 ms | 104.444 ms | 104.444 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.333 ms | 3.429 ms | 6.317 ms | 10.506 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 15.885 ms | 19.563 ms | 37.014 ms | 66.690 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 64.568 ms | 72.413 ms | 94.309 ms | 124.439 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 11.848 ms | 12.558 ms | 13.494 ms | 31.238 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 26.174 ms | 30.336 ms | 33.146 ms | 37.242 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 34.015 ms | 34.015 ms | 34.015 ms | 34.015 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 33.914 ms | 33.914 ms | 33.914 ms | 33.914 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 59 | 20.069 ms | 34.070 ms | 41.192 ms | 41.778 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 59 | 19.651 ms | 33.982 ms | 41.131 ms | 41.725 ms | 0 | 0 |
| polymarket_clob | dns_ms | 120 | 2.079 ms | 6.915 ms | 14.515 ms | 18.886 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 46.152 ms | 57.690 ms | 62.239 ms | 67.638 ms | 0 | 0 |
| polymarket_clob | http_status | 120 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 120 | 94.964 ms | 109.923 ms | 117.386 ms | 137.816 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -719.882 ms | -695.411 ms | -692.758 ms | -692.012 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 2.799 ms | 13.747 ms | 17.760 ms | 21.632 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 26.045 ms | 38.124 ms | 46.121 ms | 55.233 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 61 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 122 | 2.397 ms | 5.036 ms | 9.831 ms | 10.906 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 122 | 4.735 ms | 13.510 ms | 21.317 ms | 26.061 ms | 0 | 0 |
| polymarket_gamma | http_status | 122 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 122 | 52.095 ms | 64.931 ms | 72.444 ms | 79.732 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 122 | 1.043 ms | 5.224 ms | 18.229 ms | 23.249 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 122 | 23.144 ms | 36.877 ms | 42.975 ms | 47.454 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 4.344 ms | 4.344 ms | 4.344 ms | 4.344 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 204.266 ms | 204.266 ms | 204.266 ms | 204.266 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 245.562 ms | 245.562 ms | 245.562 ms | 245.562 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 2.873 ms | 2.873 ms | 2.873 ms | 2.873 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 23.522 ms | 23.522 ms | 23.522 ms | 23.522 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 5669 | 9.879 ms | 68.195 ms | 173.936 ms | 452.527 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 5669 | 0.027 ms | 0.038 ms | 0.056 ms | 0.101 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 183002 | 0.014 ms | 0.036 ms | 0.085 ms | 2.798 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 183002 | 6.781 ms | 79.839 ms | 196.965 ms | 1318.538 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 291 | 26.017 ms | 192.266 ms | 250.407 ms | 564.722 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 2829 | 3.720 ms | 8.926 ms | 195.061 ms | 405.901 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 2829 | 0.010 ms | 0.017 ms | 0.027 ms | 0.056 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 183001 | 0.389 ms | 7.153 ms | 16.251 ms | 2251.837 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 294 | 476.940 messages/s | 1497.907 messages/s | 2188.163 messages/s | 2849.838 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 29 | 2.507 ms | 3.408 ms | 4.161 ms | 4.433 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 174510 | 6.847 ms | 80.657 ms | 197.920 ms | 1318.538 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 174510 | 0.010 ms | 0.020 ms | 0.028 ms | 0.618 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 71.287 ms | 71.287 ms | 71.287 ms | 71.287 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 77.709 ms | 77.709 ms | 77.709 ms | 77.709 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 6.385 ms | 40.780 ms | 44.017 ms | 44.826 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 1.035 ms | 6.416 ms | 7.285 ms | 7.502 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 30.068 ms | 68.413 ms | 71.469 ms | 72.234 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 57.358 ms | 82.163 ms | 85.417 ms | 86.231 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 5 | 0.272 ms | 0.299 ms | 0.304 ms | 0.305 ms | 0 | 0 |
| system_clock | system_offset_ms | 5 | -0.002 ms | 0.019 ms | 0.022 ms | 0.023 ms | 0 | 0 |

## 口径

- event_age_estimate_ms uses the local clock for Polymarket and a midpoint clock-offset estimate for Binance when available. Polymarket /time has one-second resolution and is recorded separately. Keep the system clock synchronized.
- Binance trade_to_receive_ms and publish_to_receive_ms use the raw, NTP-synchronized receive clock. A shared trade ID is sampled every 64 trades.
- Receive timestamps are taken when the WebSocket reader returns a message. They include buffering above the socket.
- maker_shadow measures a standalone local workload up to order intent and serialization. V3 strategy and order execution are outside this timing.
- CLOB measurements use read-only GET requests. They do not measure order acceptance or cancel latency.
- Polygon measurements use eth_blockNumber, eth_getBlockByNumber, and read-only eth_call. No transaction is broadcast.
- Chainlink feed age is an on-chain updatedAt freshness proxy and does not reproduce the market settlement TWAP.
- Polymarket geoblock status reports location eligibility from the public endpoint. It does not verify account permissions or order acceptance.
- Quantiles use a bounded random reservoir after 100000 observations per metric. Check quantile_sample_size for each result.

原始探测记录保存在 `samples.jsonl`，完整结构化结果保存在 `summary.json`。
