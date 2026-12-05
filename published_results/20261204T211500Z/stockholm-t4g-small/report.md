# Polymarket 网络 Benchmark 报告

节点：stockholm-t4g-small
开始：2026-12-04T21:15:00.441+00:00
结束：2026-12-04T21:45:04.943+00:00
计划时长：0.5 小时
Polymarket 地区资格：允许（SE / AB）

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 184104 | 0.005 ms | 0.011 ms | 0.017 ms | 4.292 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 184104 | 140.596 ms | 341.143 ms | 385.540 ms | 408.397 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 1632 | 142.100 ms | 344.494 ms | 387.859 ms | 401.865 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 184103 | 0.031 ms | 55.262 ms | 235.830 ms | 1150.953 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 1632 | 76.565 messages/s | 287.323 messages/s | 486.227 messages/s | 1069.999 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 174 | 317.803 ms | 324.951 ms | 325.808 ms | 326.139 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 184104 | 127.053 ms | 142.550 ms | 176.268 ms | 261.366 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 184104 | 0.000 ms | 2.000 ms | 12.000 ms | 70.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 184104 | 127.377 ms | 144.515 ms | 188.422 ms | 265.898 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 1047.917 ms | 1047.917 ms | 1047.917 ms | 1047.917 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1175.152 ms | 1175.152 ms | 1175.152 ms | 1175.152 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 30 | 3.683 ms | 26.546 ms | 30.611 ms | 32.007 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 30 | 257.288 ms | 272.640 ms | 282.204 ms | 284.867 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 30 | 508.622 ms | 531.995 ms | 537.585 ms | 539.679 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 30 | 775.356 ms | 807.466 ms | 812.218 ms | 813.762 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 30 | 3.628 ms | 26.699 ms | 30.742 ms | 32.290 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 30 | 258.890 ms | 271.589 ms | 275.901 ms | 277.025 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 30 | 263.035 ms | 279.514 ms | 282.081 ms | 283.061 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 30 | 529.421 ms | 556.940 ms | 563.274 ms | 564.721 ms | 0 | 0 |
| binance_spot_bookticker | decode_ms | 1013998 | 0.005 ms | 0.016 ms | 0.023 ms | 2.115 ms | 0 | 0 |
| binance_spot_bookticker | message_gap_ms | 1013997 | 0.038 ms | 8.938 ms | 30.051 ms | 438.836 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 1775 | 524.690 messages/s | 1083.435 messages/s | 1380.928 messages/s | 1840.172 messages/s | 0 | 0 |
| binance_spot_bookticker | ping_rtt_ms | 174 | 321.804 ms | 330.096 ms | 331.736 ms | 334.085 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 842.720 ms | 842.720 ms | 842.720 ms | 842.720 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 905.562 ms | 905.562 ms | 905.562 ms | 905.562 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 30 | 2.094 ms | 9.535 ms | 11.312 ms | 11.406 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 30 | 250.710 ms | 543.056 ms | 744.727 ms | 749.355 ms | 0 | 0 |
| binance_spot_clock | http_status | 30 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 30 | 280.349 ms | 572.163 ms | 771.374 ms | 775.448 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 30 | 12.043 ms | 136.353 ms | 246.013 ms | 258.414 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 30 | 2.258 ms | 3.188 ms | 5.077 ms | 5.807 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 30 | 13.959 ms | 16.149 ms | 18.445 ms | 19.264 ms | 0 | 0 |
| binance_spot_trade | decode_ms | 184147 | 0.005 ms | 0.014 ms | 0.024 ms | 6.450 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 184147 | 141.562 ms | 341.025 ms | 384.975 ms | 438.562 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 1632 | 142.751 ms | 343.157 ms | 386.734 ms | 437.892 ms | 0 | 0 |
| binance_spot_trade | message_gap_ms | 184146 | 0.033 ms | 53.987 ms | 234.042 ms | 1150.888 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 1632 | 76.698 messages/s | 289.898 messages/s | 486.189 messages/s | 1075.439 messages/s | 0 | 0 |
| binance_spot_trade | ping_rtt_ms | 174 | 321.417 ms | 328.901 ms | 330.605 ms | 331.505 ms | 0 | 0 |
| binance_spot_trade | publish_to_receive_ms | 184147 | 127.590 ms | 148.078 ms | 190.556 ms | 425.117 ms | 0 | 0 |
| binance_spot_trade | trade_to_publish_ms | 184147 | 0.000 ms | 2.000 ms | 12.000 ms | 70.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_receive_ms | 184147 | 128.038 ms | 149.882 ms | 204.978 ms | 427.214 ms | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 882.933 ms | 882.933 ms | 882.933 ms | 882.933 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 979.871 ms | 979.871 ms | 979.871 ms | 979.871 ms | 0 | 0 |
| binance_spot_trade_443 | decode_ms | 184209 | 0.005 ms | 0.013 ms | 0.023 ms | 4.772 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_estimate_ms | 184209 | 139.596 ms | 341.589 ms | 386.114 ms | 403.851 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_interval_p95_ms | 1632 | 141.070 ms | 344.731 ms | 388.258 ms | 398.954 ms | 0 | 0 |
| binance_spot_trade_443 | message_gap_ms | 184208 | 0.031 ms | 53.670 ms | 235.804 ms | 1150.758 ms | 0 | 0 |
| binance_spot_trade_443 | messages_per_second | 1632 | 76.537 messages/s | 287.239 messages/s | 486.052 messages/s | 1068.763 messages/s | 0 | 0 |
| binance_spot_trade_443 | ping_rtt_ms | 174 | 319.937 ms | 326.069 ms | 328.168 ms | 328.500 ms | 0 | 0 |
| binance_spot_trade_443 | publish_to_receive_ms | 184209 | 126.479 ms | 135.808 ms | 159.083 ms | 381.600 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_publish_ms | 184209 | 0.000 ms | 2.000 ms | 12.000 ms | 70.000 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_receive_ms | 184209 | 126.810 ms | 138.122 ms | 174.563 ms | 382.600 ms | 0 | 0 |
| binance_spot_trade_443 | ws_connect_ms | 1 | 753.510 ms | 753.510 ms | 753.510 ms | 753.510 ms | 0 | 0 |
| binance_spot_trade_443 | ws_first_message_ms | 1 | 902.961 ms | 902.961 ms | 902.961 ms | 902.961 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 30 | 3.254 ms | 24.223 ms | 27.766 ms | 28.946 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 30 | 256.638 ms | 274.218 ms | 276.559 ms | 276.739 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 30 | 265.150 ms | 273.691 ms | 275.021 ms | 275.550 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 30 | 528.049 ms | 552.209 ms | 561.464 ms | 564.578 ms | 0 | 0 |
| maker_shadow | evaluation_ms | 8792 | 0.049 ms | 0.080 ms | 0.100 ms | 0.468 ms | 0 | 0 |
| maker_shadow | receive_to_intent_ms | 2274 | 0.118 ms | 0.166 ms | 0.192 ms | 0.428 ms | 0 | 0 |
| maker_shadow | trade_to_intent_ms | 2274 | 125.915 ms | 143.567 ms | 145.812 ms | 214.045 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 8 | 110.730 ms | 329.593 ms | 329.596 ms | 329.597 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 360 | 0 |
| polygon_rpc:polygon_public | dns_ms | 1082 | 1.295 ms | 3.175 ms | 5.846 ms | 11.725 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 360 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 361 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 360 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 1082 | 39.409 ms | 43.179 ms | 50.277 ms | 89.900 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 1082 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 1082 | 110.088 ms | 116.306 ms | 129.435 ms | 222.649 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 1082 | 23.499 ms | 23.774 ms | 24.133 ms | 25.041 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 1082 | 37.050 ms | 40.532 ms | 45.791 ms | 64.422 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 73.243 ms | 73.243 ms | 73.243 ms | 73.243 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 73.162 ms | 73.162 ms | 73.162 ms | 73.162 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 359 | 43.120 ms | 52.649 ms | 67.483 ms | 106.753 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 359 | 43.022 ms | 52.592 ms | 67.353 ms | 106.686 ms | 0 | 0 |
| polymarket_clob | dns_ms | 720 | 1.656 ms | 5.599 ms | 10.956 ms | 16.008 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 720 | 80.028 ms | 101.912 ms | 138.838 ms | 233.627 ms | 0 | 0 |
| polymarket_clob | http_status | 720 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 720 | 114.105 ms | 144.194 ms | 186.814 ms | 1137.864 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 360 | -119.255 ms | 24.794 ms | 37.035 ms | 284.114 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 720 | 3.925 ms | 9.683 ms | 16.329 ms | 1024.580 ms | 0 | 0 |
| polymarket_clob | tls_ms | 720 | 17.380 ms | 26.554 ms | 30.981 ms | 40.487 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 361 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 722 | 1.911 ms | 5.597 ms | 9.191 ms | 16.920 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 722 | 6.044 ms | 9.246 ms | 13.976 ms | 37.888 ms | 0 | 0 |
| polymarket_gamma | http_status | 722 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 722 | 35.356 ms | 47.135 ms | 57.870 ms | 66.521 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 722 | 2.260 ms | 2.628 ms | 3.203 ms | 4.873 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 722 | 14.227 ms | 19.985 ms | 27.033 ms | 44.196 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 6 | 2.211 ms | 5.004 ms | 5.253 ms | 5.315 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 6 | 180.483 ms | 310.827 ms | 318.720 ms | 320.693 ms | 0 | 0 |
| polymarket_geoblock | http_status | 6 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 6 | 214.843 ms | 356.046 ms | 364.462 ms | 366.566 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 6 | 1.000 boolean | 1.000 boolean | 1.000 boolean | 1.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 6 | 3.906 ms | 4.106 ms | 4.111 ms | 4.113 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 6 | 19.755 ms | 28.236 ms | 28.302 ms | 28.319 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 26470 | 32.135 ms | 605.510 ms | 1388.506 ms | 2098.336 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 26470 | 0.027 ms | 0.038 ms | 0.052 ms | 0.256 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 1337747 | 0.011 ms | 0.029 ms | 0.078 ms | 5.192 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 1337747 | 27.810 ms | 687.141 ms | 1412.680 ms | 3280.887 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 1759 | 46.705 ms | 546.346 ms | 1318.202 ms | 3280.778 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 13256 | 22.848 ms | 618.616 ms | 1396.293 ms | 2093.516 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 13256 | 0.009 ms | 0.017 ms | 0.021 ms | 0.454 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 1337746 | 0.101 ms | 6.351 ms | 16.090 ms | 2168.347 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 1769 | 636.573 messages/s | 1649.965 messages/s | 2279.622 messages/s | 3512.863 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 177 | 35.579 ms | 418.246 ms | 678.022 ms | 1164.629 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 1298022 | 27.789 ms | 687.361 ms | 1463.926 ms | 3280.887 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 1298022 | 0.008 ms | 0.020 ms | 0.025 ms | 6.072 ms | 0 | 0 |
| polymarket_market_ws | recovery_gap_ms | 1 | 1268.181 ms | 1268.181 ms | 1268.181 ms | 1268.181 ms | 0 | 0 |
| polymarket_market_ws | tick_size_change_age_ms | 12 | 24.335 ms | 30.420 ms | 30.436 ms | 30.440 ms | 0 | 0 |
| polymarket_market_ws | tick_size_change_apply_ms | 12 | 0.005 ms | 0.027 ms | 0.040 ms | 0.043 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 2 | 171.545 ms | 181.583 ms | 182.476 ms | 182.699 ms | 0 | 0 |
| polymarket_market_ws | ws_disconnect | 1 | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 0 | 0 |
| polymarket_market_ws | ws_error | 0 | — | — | — | — | 1 | 0 |
| polymarket_market_ws | ws_first_message_ms | 2 | 269.321 ms | 295.034 ms | 297.320 ms | 297.891 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 30 | 4.128 ms | 29.426 ms | 32.541 ms | 33.219 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 30 | 2.746 ms | 11.686 ms | 14.978 ms | 15.344 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 30 | 15.790 ms | 23.012 ms | 34.529 ms | 39.098 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 30 | 24.360 ms | 51.504 ms | 52.659 ms | 52.785 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 30 | 0.204 ms | 0.226 ms | 0.232 ms | 0.234 ms | 0 | 0 |
| system_clock | system_offset_ms | 30 | 0.000 ms | 0.003 ms | 0.005 ms | 0.006 ms | 0 | 0 |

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
