# Polymarket 网络 Benchmark 报告

节点：eu-south-2
开始：2026-12-04T23:28:00.295+00:00
结束：2026-12-04T23:33:04.253+00:00
计划时长：0.08333334 小时
Polymarket 地区资格：允许（ES / AR）
账户只读预检：not_configured

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 42006 | 0.005 ms | 0.013 ms | 0.024 ms | 6.957 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 42006 | 186.956 ms | 206.936 ms | 226.071 ms | 255.779 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 291 | 189.602 ms | 210.166 ms | 231.573 ms | 254.688 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 42005 | 0.046 ms | 44.164 ms | 97.182 ms | 295.267 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 291 | 129.027 messages/s | 270.204 messages/s | 418.238 messages/s | 491.586 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 28 | 318.002 ms | 323.250 ms | 326.211 ms | 326.835 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 42006 | 115.946 ms | 124.819 ms | 140.014 ms | 156.110 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 42006 | 0.000 ms | 1.000 ms | 8.000 ms | 41.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 42006 | 116.236 ms | 126.998 ms | 141.959 ms | 165.733 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 1078.591 ms | 1078.591 ms | 1078.591 ms | 1078.591 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1093.566 ms | 1093.566 ms | 1093.566 ms | 1093.566 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 79.925 ms | 135.872 ms | 142.958 ms | 144.729 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 232.403 ms | 237.589 ms | 237.658 ms | 237.675 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 473.251 ms | 480.668 ms | 481.425 ms | 481.614 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 778.735 ms | 843.174 ms | 853.311 ms | 855.845 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 50.803 ms | 105.729 ms | 106.440 ms | 106.618 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 230.378 ms | 252.631 ms | 255.916 ms | 256.737 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 241.327 ms | 253.852 ms | 254.876 ms | 255.132 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 562.865 ms | 578.340 ms | 579.551 ms | 579.854 ms | 0 | 0 |
| binance_spot_bookticker | decode_ms | 158748 | 0.010 ms | 0.020 ms | 0.027 ms | 4.825 ms | 0 | 0 |
| binance_spot_bookticker | message_gap_ms | 158747 | 0.827 ms | 8.813 ms | 22.840 ms | 238.379 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 297 | 497.269 messages/s | 824.549 messages/s | 948.642 messages/s | 1061.111 messages/s | 0 | 0 |
| binance_spot_bookticker | ping_rtt_ms | 28 | 321.647 ms | 325.898 ms | 328.597 ms | 329.493 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 797.521 ms | 797.521 ms | 797.521 ms | 797.521 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 845.383 ms | 845.383 ms | 845.383 ms | 845.383 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 5 | 98.660 ms | 124.002 ms | 126.813 ms | 127.515 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 229.664 ms | 232.496 ms | 232.835 ms | 232.920 ms | 0 | 0 |
| binance_spot_clock | http_status | 5 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 5 | 375.827 ms | 406.395 ms | 411.507 ms | 412.785 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 5 | 71.270 ms | 86.601 ms | 89.357 ms | 90.046 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 8.046 ms | 12.328 ms | 12.749 ms | 12.855 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 5 | 22.513 ms | 27.524 ms | 27.926 ms | 28.026 ms | 0 | 0 |
| binance_spot_trade | decode_ms | 42045 | 0.005 ms | 0.019 ms | 0.030 ms | 0.575 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 42045 | 186.555 ms | 206.238 ms | 215.426 ms | 252.705 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 292 | 188.698 ms | 209.358 ms | 222.298 ms | 251.522 ms | 0 | 0 |
| binance_spot_trade | message_gap_ms | 42044 | 0.055 ms | 44.173 ms | 97.105 ms | 295.126 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 292 | 131.075 messages/s | 270.210 messages/s | 417.991 messages/s | 491.734 messages/s | 0 | 0 |
| binance_spot_trade | ping_rtt_ms | 29 | 324.901 ms | 328.364 ms | 330.077 ms | 330.695 ms | 0 | 0 |
| binance_spot_trade | publish_to_receive_ms | 42045 | 115.480 ms | 122.353 ms | 133.169 ms | 153.939 ms | 0 | 0 |
| binance_spot_trade | trade_to_publish_ms | 42045 | 0.000 ms | 1.000 ms | 8.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_receive_ms | 42045 | 115.779 ms | 123.957 ms | 137.935 ms | 162.660 ms | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 818.370 ms | 818.370 ms | 818.370 ms | 818.370 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 892.614 ms | 892.614 ms | 892.614 ms | 892.614 ms | 0 | 0 |
| binance_spot_trade_443 | decode_ms | 42045 | 0.005 ms | 0.016 ms | 0.026 ms | 0.456 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_estimate_ms | 42045 | 186.567 ms | 207.116 ms | 223.132 ms | 443.937 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_interval_p95_ms | 291 | 189.368 ms | 209.783 ms | 225.412 ms | 443.194 ms | 0 | 0 |
| binance_spot_trade_443 | message_gap_ms | 42044 | 0.046 ms | 44.024 ms | 97.218 ms | 294.133 ms | 0 | 0 |
| binance_spot_trade_443 | messages_per_second | 291 | 126.241 messages/s | 284.855 messages/s | 371.740 messages/s | 507.424 messages/s | 0 | 0 |
| binance_spot_trade_443 | ping_rtt_ms | 29 | 322.619 ms | 327.738 ms | 328.264 ms | 328.375 ms | 0 | 0 |
| binance_spot_trade_443 | publish_to_receive_ms | 42045 | 115.775 ms | 124.242 ms | 138.720 ms | 370.245 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_publish_ms | 42045 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_receive_ms | 42045 | 116.234 ms | 126.505 ms | 145.572 ms | 371.113 ms | 0 | 0 |
| binance_spot_trade_443 | ws_connect_ms | 1 | 750.407 ms | 750.407 ms | 750.407 ms | 750.407 ms | 0 | 0 |
| binance_spot_trade_443 | ws_first_message_ms | 1 | 875.495 ms | 875.495 ms | 875.495 ms | 875.495 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 50.530 ms | 101.147 ms | 105.474 ms | 106.556 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 239.095 ms | 246.416 ms | 246.905 ms | 247.027 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 242.349 ms | 259.890 ms | 261.579 ms | 262.001 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 559.781 ms | 582.147 ms | 585.808 ms | 586.724 ms | 0 | 0 |
| maker_shadow | evaluation_ms | 2762 | 0.048 ms | 0.071 ms | 0.088 ms | 5.335 ms | 0 | 0 |
| maker_shadow | receive_to_intent_ms | 37 | 0.116 ms | 0.155 ms | 0.236 ms | 0.255 ms | 0 | 0 |
| maker_shadow | trade_to_intent_ms | 37 | 115.484 ms | 117.581 ms | 122.373 ms | 122.439 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 4 | 274.655 ms | 348.819 ms | 348.820 ms | 348.820 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.372 ms | 4.558 ms | 8.113 ms | 107.171 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 68.804 ms | 74.148 ms | 78.016 ms | 92.199 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 168.651 ms | 181.879 ms | 188.038 ms | 239.344 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 38.358 ms | 40.868 ms | 41.479 ms | 41.553 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 51.334 ms | 55.425 ms | 61.444 ms | 69.303 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 86.100 ms | 86.100 ms | 86.100 ms | 86.100 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 86.019 ms | 86.019 ms | 86.019 ms | 86.019 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 59 | 50.842 ms | 61.057 ms | 68.844 ms | 71.430 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 59 | 50.775 ms | 60.986 ms | 68.782 ms | 71.357 ms | 0 | 0 |
| polymarket_clob | dns_ms | 120 | 1.550 ms | 4.479 ms | 11.094 ms | 13.542 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 88.473 ms | 102.494 ms | 154.343 ms | 156.800 ms | 0 | 0 |
| polymarket_clob | http_status | 120 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 120 | 144.249 ms | 160.919 ms | 207.393 ms | 216.744 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -773.252 ms | -752.995 ms | -749.076 ms | -746.215 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 10.673 ms | 16.715 ms | 18.639 ms | 19.014 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 29.520 ms | 37.967 ms | 40.652 ms | 42.188 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 61 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 122 | 2.072 ms | 69.787 ms | 80.639 ms | 81.364 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 122 | 11.587 ms | 16.302 ms | 19.966 ms | 20.981 ms | 0 | 0 |
| polymarket_gamma | http_status | 122 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 122 | 60.260 ms | 114.640 ms | 137.507 ms | 148.798 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 122 | 6.768 ms | 10.587 ms | 12.706 ms | 16.537 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 122 | 23.643 ms | 31.396 ms | 34.398 ms | 35.533 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 16.088 ms | 16.088 ms | 16.088 ms | 16.088 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 179.666 ms | 179.666 ms | 179.666 ms | 179.666 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 243.543 ms | 243.543 ms | 243.543 ms | 243.543 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 1.000 boolean | 1.000 boolean | 1.000 boolean | 1.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 10.778 ms | 10.778 ms | 10.778 ms | 10.778 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 27.092 ms | 27.092 ms | 27.092 ms | 27.092 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 5661 | 28.480 ms | 302.424 ms | 643.418 ms | 989.191 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 5661 | 0.028 ms | 0.039 ms | 0.056 ms | 0.168 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 182872 | 0.014 ms | 0.036 ms | 0.086 ms | 4.504 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 182872 | 25.528 ms | 420.533 ms | 820.501 ms | 1333.444 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 291 | 44.079 ms | 356.742 ms | 670.546 ms | 1006.523 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 2828 | 18.732 ms | 295.703 ms | 640.721 ms | 1006.435 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 2828 | 0.010 ms | 0.017 ms | 0.028 ms | 1.348 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 182871 | 0.176 ms | 7.692 ms | 17.463 ms | 2253.904 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 294 | 490.474 messages/s | 1439.927 messages/s | 2170.849 messages/s | 2625.711 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 29 | 31.529 ms | 266.114 ms | 585.165 ms | 668.222 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 174389 | 25.588 ms | 422.381 ms | 802.149 ms | 1333.444 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 174389 | 0.009 ms | 0.020 ms | 0.029 ms | 6.237 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 262.353 ms | 262.353 ms | 262.353 ms | 262.353 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 327.866 ms | 327.866 ms | 327.866 ms | 327.866 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 105.489 ms | 148.118 ms | 148.847 ms | 149.029 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 10.312 ms | 25.826 ms | 28.642 ms | 29.346 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 22.216 ms | 25.689 ms | 26.051 ms | 26.141 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 159.054 ms | 175.541 ms | 177.150 ms | 177.552 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 5 | 0.362 ms | 0.417 ms | 0.422 ms | 0.423 ms | 0 | 0 |
| system_clock | system_offset_ms | 5 | 0.001 ms | 0.005 ms | 0.006 ms | 0.006 ms | 0 | 0 |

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
