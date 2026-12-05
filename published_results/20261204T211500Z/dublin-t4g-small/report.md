# Polymarket 网络 Benchmark 报告

节点：dublin-t4g-small
开始：2026-12-04T21:15:00.601+00:00
结束：2026-12-04T21:45:04.933+00:00
计划时长：0.5 小时
Polymarket 地区资格：受限（IE / L）

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 184209 | 0.005 ms | 0.014 ms | 0.024 ms | 2.909 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 184209 | 114.353 ms | 129.989 ms | 155.866 ms | 293.205 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 1634 | 115.511 ms | 130.432 ms | 151.723 ms | 292.799 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 184208 | 0.032 ms | 54.311 ms | 236.598 ms | 1150.944 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 1634 | 76.893 messages/s | 287.542 messages/s | 481.179 messages/s | 1066.857 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 175 | 220.914 ms | 231.515 ms | 250.530 ms | 299.636 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 184209 | 102.088 ms | 113.494 ms | 134.056 ms | 275.776 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 184209 | 0.000 ms | 2.000 ms | 12.000 ms | 70.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 184209 | 102.422 ms | 115.647 ms | 144.723 ms | 275.776 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 860.488 ms | 860.488 ms | 860.488 ms | 860.488 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 910.641 ms | 910.641 ms | 910.641 ms | 910.641 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 30 | 4.311 ms | 36.867 ms | 50.140 ms | 53.421 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 30 | 213.606 ms | 239.992 ms | 253.597 ms | 254.107 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 30 | 417.105 ms | 428.297 ms | 432.650 ms | 433.850 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 30 | 640.818 ms | 682.851 ms | 690.001 ms | 690.233 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 30 | 3.245 ms | 37.211 ms | 50.064 ms | 53.247 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 30 | 209.795 ms | 243.806 ms | 269.067 ms | 272.277 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 30 | 216.547 ms | 227.564 ms | 230.684 ms | 231.819 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 30 | 436.410 ms | 488.759 ms | 496.473 ms | 498.281 ms | 0 | 0 |
| binance_spot_bookticker | decode_ms | 1014080 | 0.005 ms | 0.018 ms | 0.024 ms | 12.413 ms | 0 | 0 |
| binance_spot_bookticker | message_gap_ms | 1014079 | 0.039 ms | 8.999 ms | 30.176 ms | 440.551 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 1776 | 527.269 messages/s | 1082.693 messages/s | 1401.610 messages/s | 1834.698 messages/s | 0 | 0 |
| binance_spot_bookticker | ping_rtt_ms | 175 | 221.975 ms | 229.848 ms | 231.288 ms | 277.921 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 690.961 ms | 690.961 ms | 690.961 ms | 690.961 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 749.770 ms | 749.770 ms | 749.770 ms | 749.770 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 30 | 2.169 ms | 4.300 ms | 4.558 ms | 4.610 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 30 | 206.905 ms | 212.724 ms | 216.789 ms | 218.202 ms | 0 | 0 |
| binance_spot_clock | http_status | 30 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 30 | 232.279 ms | 247.615 ms | 261.099 ms | 263.763 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 30 | 11.412 ms | 16.117 ms | 23.990 ms | 26.669 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 30 | 0.595 ms | 1.551 ms | 2.623 ms | 3.029 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 30 | 12.064 ms | 20.646 ms | 29.850 ms | 33.140 ms | 0 | 0 |
| binance_spot_trade | decode_ms | 184209 | 0.004 ms | 0.011 ms | 0.018 ms | 1.314 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 184209 | 115.520 ms | 130.695 ms | 156.263 ms | 336.880 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 1633 | 116.818 ms | 131.000 ms | 147.224 ms | 336.264 ms | 0 | 0 |
| binance_spot_trade | message_gap_ms | 184208 | 0.032 ms | 55.597 ms | 236.744 ms | 1150.992 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 1633 | 76.369 messages/s | 287.077 messages/s | 499.935 messages/s | 1066.334 messages/s | 0 | 0 |
| binance_spot_trade | ping_rtt_ms | 175 | 221.233 ms | 229.753 ms | 263.477 ms | 286.561 ms | 0 | 0 |
| binance_spot_trade | publish_to_receive_ms | 184209 | 103.357 ms | 114.652 ms | 134.342 ms | 324.856 ms | 0 | 0 |
| binance_spot_trade | trade_to_publish_ms | 184209 | 0.000 ms | 2.000 ms | 12.000 ms | 70.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_receive_ms | 184209 | 103.740 ms | 117.529 ms | 144.259 ms | 326.823 ms | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 690.827 ms | 690.827 ms | 690.827 ms | 690.827 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 944.756 ms | 944.756 ms | 944.756 ms | 944.756 ms | 0 | 0 |
| binance_spot_trade_443 | decode_ms | 184209 | 0.005 ms | 0.013 ms | 0.023 ms | 10.656 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_estimate_ms | 184209 | 114.887 ms | 128.955 ms | 150.175 ms | 328.536 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_interval_p95_ms | 1633 | 116.257 ms | 129.683 ms | 149.588 ms | 328.041 ms | 0 | 0 |
| binance_spot_trade_443 | message_gap_ms | 184208 | 0.031 ms | 56.571 ms | 233.465 ms | 1150.751 ms | 0 | 0 |
| binance_spot_trade_443 | messages_per_second | 1633 | 76.540 messages/s | 287.271 messages/s | 497.184 messages/s | 1066.982 messages/s | 0 | 0 |
| binance_spot_trade_443 | ping_rtt_ms | 176 | 220.766 ms | 229.386 ms | 257.292 ms | 265.770 ms | 0 | 0 |
| binance_spot_trade_443 | publish_to_receive_ms | 184209 | 102.709 ms | 112.498 ms | 129.898 ms | 314.880 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_publish_ms | 184209 | 0.000 ms | 2.000 ms | 12.000 ms | 70.000 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_receive_ms | 184209 | 103.064 ms | 114.917 ms | 138.495 ms | 315.880 ms | 0 | 0 |
| binance_spot_trade_443 | ws_connect_ms | 1 | 636.543 ms | 636.543 ms | 636.543 ms | 636.543 ms | 0 | 0 |
| binance_spot_trade_443 | ws_first_message_ms | 1 | 921.077 ms | 921.077 ms | 921.077 ms | 921.077 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 30 | 3.324 ms | 32.137 ms | 47.080 ms | 52.217 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 30 | 209.718 ms | 228.305 ms | 254.467 ms | 263.632 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 30 | 214.595 ms | 226.054 ms | 226.835 ms | 227.032 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 30 | 437.064 ms | 481.348 ms | 495.760 ms | 497.695 ms | 0 | 0 |
| maker_shadow | evaluation_ms | 8772 | 0.048 ms | 0.077 ms | 0.098 ms | 0.693 ms | 0 | 0 |
| maker_shadow | receive_to_intent_ms | 2306 | 0.106 ms | 0.138 ms | 0.163 ms | 0.769 ms | 0 | 0 |
| maker_shadow | trade_to_intent_ms | 2306 | 102.131 ms | 105.830 ms | 110.538 ms | 324.960 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 8 | 85.775 ms | 206.359 ms | 206.362 ms | 206.363 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 360 | 0 |
| polygon_rpc:polygon_public | dns_ms | 1082 | 1.346 ms | 4.298 ms | 7.103 ms | 15.536 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 360 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 361 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 360 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 1082 | 32.528 ms | 36.910 ms | 45.420 ms | 83.922 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 1082 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 1082 | 96.895 ms | 104.961 ms | 112.661 ms | 163.896 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 1082 | 20.044 ms | 20.746 ms | 21.585 ms | 29.993 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 1082 | 33.814 ms | 37.615 ms | 42.785 ms | 56.065 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 228.170 ms | 228.170 ms | 228.170 ms | 228.170 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 228.093 ms | 228.093 ms | 228.093 ms | 228.093 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 359 | 27.965 ms | 41.897 ms | 52.596 ms | 71.831 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 359 | 27.781 ms | 41.482 ms | 52.542 ms | 71.776 ms | 0 | 0 |
| polymarket_clob | dns_ms | 720 | 1.712 ms | 7.306 ms | 12.497 ms | 27.703 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 720 | 56.047 ms | 67.230 ms | 82.998 ms | 311.363 ms | 0 | 0 |
| polymarket_clob | http_status | 720 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 720 | 88.528 ms | 109.159 ms | 131.395 ms | 1157.896 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 360 | -112.530 ms | 6.707 ms | 36.178 ms | 564.043 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 720 | 1.158 ms | 9.852 ms | 17.169 ms | 1074.562 ms | 0 | 0 |
| polymarket_clob | tls_ms | 720 | 15.910 ms | 30.701 ms | 35.438 ms | 45.360 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 361 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 722 | 1.739 ms | 3.782 ms | 7.628 ms | 12.766 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 722 | 3.928 ms | 8.094 ms | 12.751 ms | 18.726 ms | 0 | 0 |
| polymarket_gamma | http_status | 722 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 722 | 30.868 ms | 53.240 ms | 58.383 ms | 75.670 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 722 | 0.549 ms | 1.411 ms | 8.252 ms | 12.744 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 722 | 13.377 ms | 28.840 ms | 37.533 ms | 42.429 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 6 | 2.452 ms | 9.297 ms | 10.547 ms | 10.860 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 6 | 196.800 ms | 228.245 ms | 231.747 ms | 232.622 ms | 0 | 0 |
| polymarket_geoblock | http_status | 6 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 6 | 232.179 ms | 300.239 ms | 314.613 ms | 318.206 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 6 | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 6 | 1.378 ms | 9.662 ms | 11.676 ms | 12.179 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 6 | 22.270 ms | 36.914 ms | 40.321 ms | 41.173 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 26562 | 14.159 ms | 52.877 ms | 175.664 ms | 1512.303 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 26562 | 0.027 ms | 0.037 ms | 0.054 ms | 0.750 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 1342990 | 0.013 ms | 0.031 ms | 0.081 ms | 9.637 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 1342990 | 10.460 ms | 41.398 ms | 161.812 ms | 3266.923 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 1761 | 27.302 ms | 94.697 ms | 408.059 ms | 3266.829 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 13302 | 8.660 ms | 28.566 ms | 177.073 ms | 1710.008 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 13302 | 0.010 ms | 0.016 ms | 0.023 ms | 0.057 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 1342989 | 0.162 ms | 5.861 ms | 14.215 ms | 2853.188 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 1772 | 632.841 messages/s | 1665.572 messages/s | 2259.317 messages/s | 3153.158 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 179 | 11.636 ms | 14.809 ms | 17.630 ms | 26.290 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 1303124 | 10.409 ms | 40.938 ms | 155.261 ms | 3266.923 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 1303124 | 0.009 ms | 0.020 ms | 0.027 ms | 9.745 ms | 0 | 0 |
| polymarket_market_ws | tick_size_change_age_ms | 12 | 10.919 ms | 22.895 ms | 23.145 ms | 23.208 ms | 0 | 0 |
| polymarket_market_ws | tick_size_change_apply_ms | 12 | 0.006 ms | 0.026 ms | 0.038 ms | 0.040 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 97.140 ms | 97.140 ms | 97.140 ms | 97.140 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 112.863 ms | 112.863 ms | 112.863 ms | 112.863 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 30 | 3.567 ms | 41.926 ms | 54.131 ms | 56.480 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 30 | 0.797 ms | 9.360 ms | 17.858 ms | 21.077 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 30 | 13.459 ms | 22.113 ms | 25.970 ms | 26.979 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 30 | 18.273 ms | 64.747 ms | 73.799 ms | 75.319 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 30 | 0.239 ms | 0.250 ms | 0.254 ms | 0.255 ms | 0 | 0 |
| system_clock | system_offset_ms | 30 | -0.000 ms | 0.002 ms | 0.004 ms | 0.004 ms | 0 | 0 |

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
