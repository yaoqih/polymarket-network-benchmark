# Polymarket 网络 Benchmark 报告

节点：eu-west-1
开始：2026-12-04T23:28:00.413+00:00
结束：2026-12-04T23:33:04.254+00:00
计划时长：0.08333334 小时
Polymarket 地区资格：受限（IE / L）
账户只读预检：not_configured

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 42039 | 0.005 ms | 0.016 ms | 0.023 ms | 0.279 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 42039 | 120.549 ms | 329.950 ms | 337.010 ms | 369.927 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 291 | 125.997 ms | 332.533 ms | 342.551 ms | 365.811 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 42038 | 0.048 ms | 44.230 ms | 97.202 ms | 295.012 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 291 | 128.347 messages/s | 265.043 messages/s | 418.102 messages/s | 491.758 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 29 | 221.309 ms | 230.638 ms | 232.634 ms | 233.038 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 42039 | 104.540 ms | 112.063 ms | 128.485 ms | 178.890 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 42039 | 0.000 ms | 1.000 ms | 8.000 ms | 41.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 42039 | 104.794 ms | 114.034 ms | 134.793 ms | 178.890 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 900.318 ms | 900.318 ms | 900.318 ms | 900.318 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 952.021 ms | 952.021 ms | 952.021 ms | 952.021 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 21.268 ms | 30.598 ms | 30.606 ms | 30.607 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 219.357 ms | 241.974 ms | 246.220 ms | 247.281 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 420.858 ms | 430.654 ms | 432.172 ms | 432.551 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 666.585 ms | 681.285 ms | 682.650 ms | 682.992 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 22.693 ms | 30.595 ms | 30.621 ms | 30.628 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 210.975 ms | 221.221 ms | 221.533 ms | 221.611 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 219.503 ms | 245.546 ms | 249.939 ms | 251.037 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 453.801 ms | 472.273 ms | 473.705 ms | 474.063 ms | 0 | 0 |
| binance_spot_bookticker | decode_ms | 158784 | 0.009 ms | 0.018 ms | 0.024 ms | 0.388 ms | 0 | 0 |
| binance_spot_bookticker | message_gap_ms | 158783 | 0.840 ms | 8.408 ms | 22.926 ms | 208.929 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 297 | 501.119 messages/s | 837.650 messages/s | 986.536 messages/s | 1184.350 messages/s | 0 | 0 |
| binance_spot_bookticker | ping_rtt_ms | 29 | 222.822 ms | 228.293 ms | 277.506 ms | 296.439 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 680.306 ms | 680.306 ms | 680.306 ms | 680.306 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 762.528 ms | 762.528 ms | 762.528 ms | 762.528 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 5 | 1.754 ms | 2.235 ms | 2.273 ms | 2.283 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 207.061 ms | 571.850 ms | 644.321 ms | 662.439 ms | 0 | 0 |
| binance_spot_clock | http_status | 5 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 5 | 238.867 ms | 624.960 ms | 697.182 ms | 715.238 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 5 | 15.359 ms | 183.702 ms | 215.942 ms | 224.002 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 0.554 ms | 0.742 ms | 0.763 ms | 0.768 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 5 | 16.684 ms | 30.153 ms | 32.452 ms | 33.027 ms | 0 | 0 |
| binance_spot_trade | decode_ms | 42052 | 0.005 ms | 0.014 ms | 0.022 ms | 0.965 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 42052 | 120.903 ms | 330.232 ms | 337.336 ms | 370.103 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 292 | 124.908 ms | 332.597 ms | 341.707 ms | 360.981 ms | 0 | 0 |
| binance_spot_trade | message_gap_ms | 42051 | 0.050 ms | 44.139 ms | 97.164 ms | 294.991 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 292 | 123.925 messages/s | 285.373 messages/s | 394.422 messages/s | 481.548 messages/s | 0 | 0 |
| binance_spot_trade | ping_rtt_ms | 29 | 227.513 ms | 237.985 ms | 254.038 ms | 260.001 ms | 0 | 0 |
| binance_spot_trade | publish_to_receive_ms | 42052 | 104.608 ms | 111.707 ms | 124.615 ms | 146.116 ms | 0 | 0 |
| binance_spot_trade | trade_to_publish_ms | 42052 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_receive_ms | 42052 | 105.081 ms | 113.703 ms | 130.790 ms | 152.708 ms | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 716.105 ms | 716.105 ms | 716.105 ms | 716.105 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 828.339 ms | 828.339 ms | 828.339 ms | 828.339 ms | 0 | 0 |
| binance_spot_trade_443 | decode_ms | 42057 | 0.005 ms | 0.018 ms | 0.026 ms | 0.243 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_estimate_ms | 42057 | 117.397 ms | 326.647 ms | 332.423 ms | 366.636 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_interval_p95_ms | 292 | 121.490 ms | 328.592 ms | 337.446 ms | 358.241 ms | 0 | 0 |
| binance_spot_trade_443 | message_gap_ms | 42056 | 0.050 ms | 44.168 ms | 97.422 ms | 293.617 ms | 0 | 0 |
| binance_spot_trade_443 | messages_per_second | 292 | 128.961 messages/s | 265.866 messages/s | 417.761 messages/s | 491.762 messages/s | 0 | 0 |
| binance_spot_trade_443 | ping_rtt_ms | 29 | 224.925 ms | 231.217 ms | 261.665 ms | 273.383 ms | 0 | 0 |
| binance_spot_trade_443 | publish_to_receive_ms | 42057 | 101.490 ms | 107.032 ms | 117.141 ms | 140.577 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_publish_ms | 42057 | 0.000 ms | 1.000 ms | 8.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_receive_ms | 42057 | 101.764 ms | 108.922 ms | 121.814 ms | 148.780 ms | 0 | 0 |
| binance_spot_trade_443 | ws_connect_ms | 1 | 623.171 ms | 623.171 ms | 623.171 ms | 623.171 ms | 0 | 0 |
| binance_spot_trade_443 | ws_first_message_ms | 1 | 676.393 ms | 676.393 ms | 676.393 ms | 676.393 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 14.545 ms | 30.483 ms | 30.491 ms | 30.493 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 210.308 ms | 226.346 ms | 228.875 ms | 229.507 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 224.355 ms | 238.944 ms | 241.495 ms | 242.133 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 452.386 ms | 472.499 ms | 473.947 ms | 474.309 ms | 0 | 0 |
| maker_shadow | evaluation_ms | 2760 | 0.046 ms | 0.064 ms | 0.077 ms | 0.119 ms | 0 | 0 |
| maker_shadow | receive_to_intent_ms | 36 | 0.107 ms | 0.154 ms | 0.222 ms | 0.253 ms | 0 | 0 |
| maker_shadow | trade_to_intent_ms | 36 | 104.548 ms | 107.093 ms | 131.940 ms | 143.484 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 4 | 119.995 ms | 156.854 ms | 156.855 ms | 156.855 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.333 ms | 3.205 ms | 7.834 ms | 12.830 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 32.603 ms | 35.672 ms | 38.514 ms | 45.512 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 97.128 ms | 102.180 ms | 106.272 ms | 109.304 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 20.053 ms | 20.770 ms | 21.425 ms | 23.485 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 33.925 ms | 36.658 ms | 38.430 ms | 42.675 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 46.016 ms | 46.016 ms | 46.016 ms | 46.016 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 45.943 ms | 45.943 ms | 45.943 ms | 45.943 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 59 | 27.330 ms | 44.815 ms | 50.230 ms | 53.142 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 59 | 27.259 ms | 44.738 ms | 50.063 ms | 52.955 ms | 0 | 0 |
| polymarket_clob | dns_ms | 120 | 1.735 ms | 10.611 ms | 11.865 ms | 13.726 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 53.006 ms | 63.804 ms | 65.836 ms | 66.361 ms | 0 | 0 |
| polymarket_clob | http_status | 120 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 120 | 96.516 ms | 110.980 ms | 117.210 ms | 120.884 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -797.948 ms | -784.360 ms | -780.340 ms | -779.055 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 1.637 ms | 12.035 ms | 14.819 ms | 15.098 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 24.263 ms | 35.636 ms | 41.421 ms | 43.933 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 61 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 122 | 2.351 ms | 4.158 ms | 9.574 ms | 10.953 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 122 | 3.977 ms | 10.344 ms | 16.322 ms | 17.877 ms | 0 | 0 |
| polymarket_gamma | http_status | 122 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 122 | 46.489 ms | 56.953 ms | 64.306 ms | 73.693 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 122 | 0.567 ms | 6.377 ms | 12.560 ms | 18.892 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 122 | 21.692 ms | 34.235 ms | 40.555 ms | 43.239 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 5.227 ms | 5.227 ms | 5.227 ms | 5.227 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 212.691 ms | 212.691 ms | 212.691 ms | 212.691 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 261.147 ms | 261.147 ms | 261.147 ms | 261.147 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 1.274 ms | 1.274 ms | 1.274 ms | 1.274 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 30.648 ms | 30.648 ms | 30.648 ms | 30.648 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 5661 | 17.198 ms | 51.923 ms | 90.100 ms | 155.979 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 5661 | 0.026 ms | 0.036 ms | 0.049 ms | 0.127 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 182930 | 0.014 ms | 0.034 ms | 0.083 ms | 3.897 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 182930 | 13.624 ms | 48.829 ms | 90.911 ms | 1324.104 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 292 | 31.830 ms | 86.337 ms | 192.800 ms | 572.151 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 2828 | 9.725 ms | 21.251 ms | 51.481 ms | 144.784 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 2828 | 0.010 ms | 0.016 ms | 0.023 ms | 0.045 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 182929 | 0.204 ms | 7.428 ms | 16.547 ms | 2253.574 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 295 | 486.967 messages/s | 1495.836 messages/s | 2136.090 messages/s | 2688.823 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 29 | 13.690 ms | 19.715 ms | 67.392 ms | 85.494 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 174447 | 13.680 ms | 49.151 ms | 90.628 ms | 1324.104 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 174447 | 0.009 ms | 0.019 ms | 0.025 ms | 7.840 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 95.539 ms | 95.539 ms | 95.539 ms | 95.539 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 126.141 ms | 126.141 ms | 126.141 ms | 126.141 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 23.851 ms | 37.014 ms | 38.251 ms | 38.561 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 1.117 ms | 11.025 ms | 11.247 ms | 11.303 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 13.465 ms | 24.344 ms | 24.569 ms | 24.626 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 45.487 ms | 51.830 ms | 52.211 ms | 52.306 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 5 | 0.201 ms | 0.215 ms | 0.215 ms | 0.215 ms | 0 | 0 |
| system_clock | system_offset_ms | 5 | -0.003 ms | 0.002 ms | 0.002 ms | 0.002 ms | 0 | 0 |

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
