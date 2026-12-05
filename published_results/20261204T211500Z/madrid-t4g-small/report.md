# Polymarket 网络 Benchmark 报告

节点：madrid-t4g-small
开始：2026-12-04T21:15:00.986+00:00
结束：2026-12-04T21:45:05.637+00:00
计划时长：0.5 小时
Polymarket 地区资格：允许（ES / AR）

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 183985 | 0.005 ms | 0.013 ms | 0.021 ms | 0.305 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 183985 | 171.735 ms | 207.487 ms | 387.366 ms | 473.607 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 1633 | 172.040 ms | 207.529 ms | 389.966 ms | 472.871 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 183984 | 0.031 ms | 54.764 ms | 235.394 ms | 1151.044 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 1633 | 76.671 messages/s | 284.981 messages/s | 485.593 messages/s | 1065.883 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 174 | 317.727 ms | 325.029 ms | 326.837 ms | 334.230 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 183985 | 117.208 ms | 128.993 ms | 151.309 ms | 196.407 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 183985 | 0.000 ms | 2.000 ms | 12.000 ms | 70.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 183985 | 117.580 ms | 131.189 ms | 163.070 ms | 225.771 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 1048.538 ms | 1048.538 ms | 1048.538 ms | 1048.538 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1318.489 ms | 1318.489 ms | 1318.489 ms | 1318.489 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 30 | 17.146 ms | 83.636 ms | 130.706 ms | 147.094 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 30 | 233.069 ms | 248.373 ms | 255.511 ms | 257.916 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 30 | 473.611 ms | 483.323 ms | 492.188 ms | 495.295 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 30 | 738.648 ms | 796.849 ms | 848.505 ms | 865.325 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 30 | 14.306 ms | 68.561 ms | 82.378 ms | 84.753 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 30 | 235.483 ms | 250.854 ms | 252.116 ms | 252.157 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 30 | 242.779 ms | 251.625 ms | 252.552 ms | 252.638 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 30 | 503.003 ms | 548.907 ms | 558.522 ms | 560.340 ms | 0 | 0 |
| binance_spot_bookticker | decode_ms | 1013548 | 0.005 ms | 0.017 ms | 0.024 ms | 6.882 ms | 0 | 0 |
| binance_spot_bookticker | message_gap_ms | 1013547 | 0.038 ms | 8.958 ms | 30.630 ms | 438.842 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 1776 | 525.581 messages/s | 1079.998 messages/s | 1384.127 messages/s | 1840.643 messages/s | 0 | 0 |
| binance_spot_bookticker | ping_rtt_ms | 174 | 319.431 ms | 325.488 ms | 327.157 ms | 328.248 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 755.364 ms | 755.364 ms | 755.364 ms | 755.364 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 762.997 ms | 762.997 ms | 762.997 ms | 762.997 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 30 | 58.736 ms | 104.602 ms | 118.066 ms | 120.579 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 30 | 234.747 ms | 238.152 ms | 547.507 ms | 673.702 ms | 0 | 0 |
| binance_spot_clock | http_status | 30 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 30 | 337.218 ms | 398.362 ms | 663.421 ms | 771.207 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 30 | 51.047 ms | 81.820 ms | 214.922 ms | 268.814 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 30 | 10.259 ms | 11.443 ms | 13.990 ms | 14.774 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 30 | 22.482 ms | 33.379 ms | 45.336 ms | 50.048 ms | 0 | 0 |
| binance_spot_trade | decode_ms | 183990 | 0.005 ms | 0.012 ms | 0.018 ms | 0.789 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 183990 | 173.401 ms | 207.812 ms | 389.169 ms | 467.916 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 1632 | 173.716 ms | 208.381 ms | 391.633 ms | 467.131 ms | 0 | 0 |
| binance_spot_trade | message_gap_ms | 183989 | 0.032 ms | 54.054 ms | 228.621 ms | 1150.144 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 1632 | 76.347 messages/s | 282.900 messages/s | 496.604 messages/s | 1063.719 messages/s | 0 | 0 |
| binance_spot_trade | ping_rtt_ms | 174 | 318.906 ms | 324.226 ms | 325.647 ms | 327.317 ms | 0 | 0 |
| binance_spot_trade | publish_to_receive_ms | 183990 | 118.792 ms | 129.874 ms | 146.359 ms | 190.227 ms | 0 | 0 |
| binance_spot_trade | trade_to_publish_ms | 183990 | 0.000 ms | 2.000 ms | 12.000 ms | 70.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_receive_ms | 183990 | 119.202 ms | 132.051 ms | 159.581 ms | 214.820 ms | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 820.885 ms | 820.885 ms | 820.885 ms | 820.885 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 921.024 ms | 921.024 ms | 921.024 ms | 921.024 ms | 0 | 0 |
| binance_spot_trade_443 | decode_ms | 183990 | 0.005 ms | 0.014 ms | 0.022 ms | 5.148 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_estimate_ms | 183990 | 171.061 ms | 208.403 ms | 387.165 ms | 483.372 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_interval_p95_ms | 1633 | 171.330 ms | 207.048 ms | 388.230 ms | 481.852 ms | 0 | 0 |
| binance_spot_trade_443 | message_gap_ms | 183989 | 0.032 ms | 56.609 ms | 237.075 ms | 1150.337 ms | 0 | 0 |
| binance_spot_trade_443 | messages_per_second | 1633 | 76.280 messages/s | 285.025 messages/s | 485.773 messages/s | 1064.125 messages/s | 0 | 0 |
| binance_spot_trade_443 | ping_rtt_ms | 174 | 322.305 ms | 329.095 ms | 331.027 ms | 331.869 ms | 0 | 0 |
| binance_spot_trade_443 | publish_to_receive_ms | 183990 | 116.800 ms | 126.838 ms | 151.279 ms | 362.990 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_publish_ms | 183990 | 0.000 ms | 2.000 ms | 12.000 ms | 70.000 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_receive_ms | 183990 | 117.237 ms | 129.198 ms | 169.826 ms | 364.990 ms | 0 | 0 |
| binance_spot_trade_443 | ws_connect_ms | 1 | 801.596 ms | 801.596 ms | 801.596 ms | 801.596 ms | 0 | 0 |
| binance_spot_trade_443 | ws_first_message_ms | 1 | 901.945 ms | 901.945 ms | 901.945 ms | 901.945 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 30 | 13.492 ms | 67.521 ms | 76.367 ms | 76.852 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 30 | 232.089 ms | 243.304 ms | 248.408 ms | 249.985 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 30 | 242.814 ms | 258.702 ms | 261.527 ms | 262.128 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 30 | 496.969 ms | 547.859 ms | 558.981 ms | 562.881 ms | 0 | 0 |
| maker_shadow | evaluation_ms | 8774 | 0.048 ms | 0.076 ms | 0.092 ms | 24.239 ms | 0 | 0 |
| maker_shadow | receive_to_intent_ms | 2305 | 0.109 ms | 0.139 ms | 0.159 ms | 24.263 ms | 0 | 0 |
| maker_shadow | trade_to_intent_ms | 2305 | 117.916 ms | 121.180 ms | 125.622 ms | 178.785 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 8 | 73.342 ms | 411.146 ms | 411.149 ms | 411.150 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 360 | 0 |
| polygon_rpc:polygon_public | dns_ms | 1082 | 1.325 ms | 3.993 ms | 8.291 ms | 75.937 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 360 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 361 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 360 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 1082 | 63.601 ms | 75.358 ms | 90.462 ms | 159.220 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 1082 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 1082 | 157.842 ms | 181.753 ms | 197.445 ms | 261.769 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 1082 | 32.173 ms | 40.882 ms | 41.479 ms | 42.226 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 1082 | 50.003 ms | 55.288 ms | 59.123 ms | 67.521 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 97.253 ms | 97.253 ms | 97.253 ms | 97.253 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 97.137 ms | 97.137 ms | 97.137 ms | 97.137 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 359 | 50.707 ms | 65.294 ms | 102.481 ms | 199.189 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 359 | 50.221 ms | 64.435 ms | 102.400 ms | 199.131 ms | 0 | 0 |
| polymarket_clob | dns_ms | 720 | 1.553 ms | 4.265 ms | 11.938 ms | 19.006 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 720 | 90.262 ms | 110.179 ms | 165.190 ms | 240.061 ms | 0 | 0 |
| polymarket_clob | http_status | 720 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 720 | 144.872 ms | 164.298 ms | 218.966 ms | 292.156 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 360 | -789.018 ms | -668.331 ms | -659.300 ms | 76.841 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 720 | 10.668 ms | 18.859 ms | 20.952 ms | 28.497 ms | 0 | 0 |
| polymarket_clob | tls_ms | 720 | 28.286 ms | 37.284 ms | 42.167 ms | 69.333 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 361 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 722 | 2.252 ms | 48.903 ms | 65.010 ms | 109.528 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 722 | 12.250 ms | 17.132 ms | 22.139 ms | 49.486 ms | 0 | 0 |
| polymarket_gamma | http_status | 722 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 722 | 59.623 ms | 96.957 ms | 115.927 ms | 164.323 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 722 | 6.401 ms | 10.743 ms | 17.506 ms | 21.078 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 722 | 23.232 ms | 32.562 ms | 37.234 ms | 40.816 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 6 | 14.528 ms | 105.999 ms | 128.685 ms | 134.357 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 6 | 221.347 ms | 259.292 ms | 260.035 ms | 260.221 ms | 0 | 0 |
| polymarket_geoblock | http_status | 6 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 6 | 279.138 ms | 404.615 ms | 428.300 ms | 434.221 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 6 | 1.000 boolean | 1.000 boolean | 1.000 boolean | 1.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 6 | 8.607 ms | 10.644 ms | 10.662 ms | 10.666 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 6 | 27.689 ms | 31.136 ms | 31.581 ms | 31.692 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 26472 | 26.320 ms | 285.247 ms | 996.450 ms | 2462.902 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 26472 | 0.027 ms | 0.038 ms | 0.051 ms | 0.254 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 1340880 | 0.012 ms | 0.029 ms | 0.080 ms | 8.312 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 1340880 | 21.904 ms | 300.339 ms | 975.167 ms | 3277.397 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 1762 | 40.939 ms | 251.955 ms | 1211.146 ms | 3277.261 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 13258 | 18.843 ms | 268.211 ms | 999.894 ms | 2459.946 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 13258 | 0.010 ms | 0.017 ms | 0.022 ms | 0.057 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 1340879 | 0.122 ms | 5.974 ms | 14.814 ms | 2846.511 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 1772 | 633.795 messages/s | 1655.753 messages/s | 2228.763 messages/s | 4564.532 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 179 | 30.931 ms | 45.592 ms | 446.115 ms | 2166.837 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 1301148 | 21.886 ms | 309.416 ms | 968.966 ms | 3277.397 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 1301148 | 0.008 ms | 0.020 ms | 0.025 ms | 12.206 ms | 0 | 0 |
| polymarket_market_ws | tick_size_change_age_ms | 12 | 20.212 ms | 32.487 ms | 32.502 ms | 32.505 ms | 0 | 0 |
| polymarket_market_ws | tick_size_change_apply_ms | 12 | 0.005 ms | 0.033 ms | 0.050 ms | 0.054 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 328.421 ms | 328.421 ms | 328.421 ms | 328.421 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 389.196 ms | 389.196 ms | 389.196 ms | 389.196 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 30 | 53.475 ms | 121.061 ms | 169.325 ms | 182.795 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 30 | 8.513 ms | 25.697 ms | 63.519 ms | 76.087 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 30 | 22.476 ms | 35.666 ms | 40.089 ms | 41.896 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 30 | 87.331 ms | 178.791 ms | 198.831 ms | 206.470 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 30 | 0.322 ms | 0.361 ms | 0.379 ms | 0.386 ms | 0 | 0 |
| system_clock | system_offset_ms | 30 | 0.001 ms | 0.004 ms | 0.005 ms | 0.005 ms | 0 | 0 |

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
