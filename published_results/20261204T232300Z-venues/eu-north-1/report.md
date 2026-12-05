# Polymarket 网络 Benchmark 报告

节点：eu-north-1
开始：2026-12-04T23:28:00.314+00:00
结束：2026-12-04T23:33:04.125+00:00
计划时长：0.08333334 小时
Polymarket 地区资格：允许（SE / AB）
账户只读预检：not_configured

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 42034 | 0.005 ms | 0.014 ms | 0.023 ms | 0.062 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 42034 | 139.463 ms | 178.127 ms | 187.802 ms | 452.189 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 291 | 141.259 ms | 180.893 ms | 191.454 ms | 451.409 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 42033 | 0.045 ms | 44.128 ms | 97.399 ms | 293.865 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 291 | 128.250 messages/s | 283.316 messages/s | 370.753 messages/s | 508.968 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 28 | 322.468 ms | 332.141 ms | 333.268 ms | 333.440 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 42034 | 124.935 ms | 133.442 ms | 149.117 ms | 399.889 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 42034 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 42034 | 125.480 ms | 135.342 ms | 154.154 ms | 400.766 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 1015.348 ms | 1015.348 ms | 1015.348 ms | 1015.348 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1042.598 ms | 1042.598 ms | 1042.598 ms | 1042.598 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 5.643 ms | 36.762 ms | 37.701 ms | 37.936 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 258.514 ms | 281.582 ms | 284.720 ms | 285.504 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 523.440 ms | 528.377 ms | 528.897 ms | 529.027 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 814.778 ms | 827.705 ms | 829.300 ms | 829.699 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 3.892 ms | 35.522 ms | 36.793 ms | 37.110 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 265.499 ms | 288.279 ms | 292.217 ms | 293.202 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 267.399 ms | 272.089 ms | 272.767 ms | 272.937 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 553.464 ms | 569.593 ms | 570.557 ms | 570.799 ms | 0 | 0 |
| binance_spot_bookticker | decode_ms | 158680 | 0.009 ms | 0.016 ms | 0.023 ms | 0.751 ms | 0 | 0 |
| binance_spot_bookticker | message_gap_ms | 158679 | 0.853 ms | 8.713 ms | 22.976 ms | 269.818 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 296 | 501.836 messages/s | 841.327 messages/s | 941.129 messages/s | 1081.957 messages/s | 0 | 0 |
| binance_spot_bookticker | ping_rtt_ms | 28 | 325.508 ms | 332.842 ms | 350.565 ms | 356.689 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 851.076 ms | 851.076 ms | 851.076 ms | 851.076 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 947.594 ms | 947.594 ms | 947.594 ms | 947.594 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 5 | 2.305 ms | 2.355 ms | 2.360 ms | 2.361 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 250.401 ms | 320.563 ms | 331.811 ms | 334.623 ms | 0 | 0 |
| binance_spot_clock | http_status | 5 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 5 | 283.386 ms | 348.865 ms | 360.079 ms | 362.882 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 5 | 13.724 ms | 44.072 ms | 49.953 ms | 51.423 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 2.256 ms | 2.687 ms | 2.738 ms | 2.750 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 5 | 15.870 ms | 18.786 ms | 19.239 ms | 19.352 ms | 0 | 0 |
| binance_spot_trade | decode_ms | 42035 | 0.005 ms | 0.017 ms | 0.027 ms | 0.164 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 42035 | 139.615 ms | 177.855 ms | 183.742 ms | 217.359 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 291 | 140.972 ms | 180.649 ms | 189.579 ms | 210.017 ms | 0 | 0 |
| binance_spot_trade | message_gap_ms | 42034 | 0.053 ms | 44.182 ms | 97.206 ms | 294.967 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 291 | 125.243 messages/s | 279.270 messages/s | 390.392 messages/s | 437.680 messages/s | 0 | 0 |
| binance_spot_trade | ping_rtt_ms | 28 | 324.705 ms | 331.787 ms | 337.961 ms | 340.176 ms | 0 | 0 |
| binance_spot_trade | publish_to_receive_ms | 42035 | 125.121 ms | 131.449 ms | 141.579 ms | 175.601 ms | 0 | 0 |
| binance_spot_trade | trade_to_publish_ms | 42035 | 0.000 ms | 1.000 ms | 8.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_receive_ms | 42035 | 125.412 ms | 133.266 ms | 145.906 ms | 175.601 ms | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 847.708 ms | 847.708 ms | 847.708 ms | 847.708 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 994.454 ms | 994.454 ms | 994.454 ms | 994.454 ms | 0 | 0 |
| binance_spot_trade_443 | decode_ms | 42040 | 0.005 ms | 0.013 ms | 0.022 ms | 0.253 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_estimate_ms | 42040 | 140.052 ms | 178.732 ms | 188.800 ms | 434.066 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_interval_p95_ms | 292 | 141.934 ms | 182.186 ms | 192.031 ms | 433.318 ms | 0 | 0 |
| binance_spot_trade_443 | message_gap_ms | 42039 | 0.045 ms | 44.086 ms | 97.287 ms | 294.009 ms | 0 | 0 |
| binance_spot_trade_443 | messages_per_second | 292 | 124.891 messages/s | 285.416 messages/s | 403.462 messages/s | 481.605 messages/s | 0 | 0 |
| binance_spot_trade_443 | ping_rtt_ms | 28 | 321.722 ms | 328.129 ms | 329.723 ms | 330.016 ms | 0 | 0 |
| binance_spot_trade_443 | publish_to_receive_ms | 42040 | 125.526 ms | 133.019 ms | 144.848 ms | 381.772 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_publish_ms | 42040 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_receive_ms | 42040 | 126.053 ms | 135.120 ms | 150.924 ms | 382.644 ms | 0 | 0 |
| binance_spot_trade_443 | ws_connect_ms | 1 | 813.369 ms | 813.369 ms | 813.369 ms | 813.369 ms | 0 | 0 |
| binance_spot_trade_443 | ws_first_message_ms | 1 | 850.961 ms | 850.961 ms | 850.961 ms | 850.961 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 5.486 ms | 35.612 ms | 36.666 ms | 36.929 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 247.406 ms | 274.499 ms | 276.172 ms | 276.591 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 258.609 ms | 283.355 ms | 286.084 ms | 286.766 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 538.824 ms | 563.850 ms | 568.009 ms | 569.049 ms | 0 | 0 |
| maker_shadow | evaluation_ms | 2762 | 0.046 ms | 0.070 ms | 0.080 ms | 0.129 ms | 0 | 0 |
| maker_shadow | receive_to_intent_ms | 36 | 0.109 ms | 0.144 ms | 0.237 ms | 0.275 ms | 0 | 0 |
| maker_shadow | trade_to_intent_ms | 36 | 125.150 ms | 125.914 ms | 129.904 ms | 132.009 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 4 | 162.373 ms | 266.928 ms | 266.929 ms | 266.929 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.341 ms | 2.478 ms | 4.013 ms | 6.607 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 39.507 ms | 43.495 ms | 46.406 ms | 50.177 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 110.366 ms | 115.717 ms | 121.260 ms | 129.818 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 23.497 ms | 23.823 ms | 23.984 ms | 30.891 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 37.176 ms | 39.937 ms | 45.795 ms | 50.132 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 73.743 ms | 73.743 ms | 73.743 ms | 73.743 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 67.485 ms | 67.485 ms | 67.485 ms | 67.485 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 59 | 43.235 ms | 53.724 ms | 57.540 ms | 59.545 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 59 | 43.179 ms | 53.660 ms | 57.483 ms | 59.487 ms | 0 | 0 |
| polymarket_clob | dns_ms | 120 | 1.612 ms | 3.282 ms | 8.522 ms | 9.616 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 75.146 ms | 85.406 ms | 105.396 ms | 135.259 ms | 0 | 0 |
| polymarket_clob | http_status | 120 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 120 | 124.732 ms | 139.905 ms | 157.406 ms | 182.982 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -669.645 ms | -654.484 ms | -648.601 ms | -646.999 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 4.137 ms | 17.481 ms | 19.744 ms | 20.130 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 27.155 ms | 40.531 ms | 48.446 ms | 53.254 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 61 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 122 | 2.220 ms | 5.552 ms | 11.488 ms | 11.954 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 122 | 5.635 ms | 11.542 ms | 13.195 ms | 19.062 ms | 0 | 0 |
| polymarket_gamma | http_status | 122 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 122 | 50.099 ms | 61.155 ms | 68.435 ms | 72.630 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 122 | 2.257 ms | 3.903 ms | 5.693 ms | 9.776 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 122 | 22.324 ms | 36.764 ms | 41.439 ms | 43.214 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 3.248 ms | 3.248 ms | 3.248 ms | 3.248 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 174.779 ms | 174.779 ms | 174.779 ms | 174.779 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 210.830 ms | 210.830 ms | 210.830 ms | 210.830 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 1.000 boolean | 1.000 boolean | 1.000 boolean | 1.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 4.076 ms | 4.076 ms | 4.076 ms | 4.076 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 19.197 ms | 19.197 ms | 19.197 ms | 19.197 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 5665 | 31.565 ms | 636.348 ms | 1487.847 ms | 3188.502 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 5665 | 0.027 ms | 0.037 ms | 0.051 ms | 0.144 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 182982 | 0.012 ms | 0.032 ms | 0.082 ms | 2.199 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 182982 | 28.851 ms | 1175.764 ms | 3096.644 ms | 3193.112 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 291 | 47.709 ms | 711.571 ms | 2507.604 ms | 3183.834 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 2829 | 21.662 ms | 605.776 ms | 1449.107 ms | 3191.097 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 2829 | 0.009 ms | 0.016 ms | 0.023 ms | 0.051 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 182981 | 0.112 ms | 7.780 ms | 17.943 ms | 2252.043 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 294 | 475.317 messages/s | 1452.902 messages/s | 1947.578 messages/s | 2574.974 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 29 | 35.187 ms | 341.894 ms | 997.409 ms | 1195.074 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 174494 | 28.920 ms | 1181.418 ms | 3098.449 ms | 3193.112 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 174494 | 0.008 ms | 0.019 ms | 0.025 ms | 4.588 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 167.742 ms | 167.742 ms | 167.742 ms | 167.742 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 236.866 ms | 236.866 ms | 236.866 ms | 236.866 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 4.307 ms | 36.130 ms | 37.394 ms | 37.709 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 4.915 ms | 10.142 ms | 10.623 ms | 10.744 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 16.725 ms | 21.619 ms | 22.169 ms | 22.306 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 35.724 ms | 57.531 ms | 58.239 ms | 58.416 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 5 | 0.250 ms | 0.264 ms | 0.264 ms | 0.264 ms | 0 | 0 |
| system_clock | system_offset_ms | 5 | 0.002 ms | 0.007 ms | 0.009 ms | 0.009 ms | 0 | 0 |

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
