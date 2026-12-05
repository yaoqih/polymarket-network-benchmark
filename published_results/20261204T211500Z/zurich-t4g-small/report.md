# Polymarket 网络 Benchmark 报告

节点：zurich-t4g-small
开始：2026-12-04T21:15:00.295+00:00
结束：2026-12-04T21:45:04.775+00:00
计划时长：0.5 小时
Polymarket 地区资格：允许（CH / ZH）

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 184205 | 0.005 ms | 0.012 ms | 0.019 ms | 0.664 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 184205 | 126.958 ms | 157.632 ms | 258.763 ms | 282.690 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 1633 | 128.001 ms | 153.149 ms | 260.720 ms | 278.506 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 184204 | 0.032 ms | 55.051 ms | 234.063 ms | 1151.086 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 1633 | 76.342 messages/s | 285.816 messages/s | 485.715 messages/s | 1063.638 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 174 | 318.481 ms | 321.594 ms | 328.803 ms | 331.682 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 184205 | 114.355 ms | 124.889 ms | 155.634 ms | 210.275 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 184205 | 0.000 ms | 2.000 ms | 12.000 ms | 70.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 184205 | 114.702 ms | 127.492 ms | 164.583 ms | 220.086 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 973.873 ms | 973.873 ms | 973.873 ms | 973.873 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1131.811 ms | 1131.811 ms | 1131.811 ms | 1131.811 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 30 | 11.085 ms | 45.753 ms | 59.790 ms | 63.980 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 30 | 232.724 ms | 243.545 ms | 248.721 ms | 250.564 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 30 | 461.299 ms | 476.960 ms | 480.338 ms | 481.593 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 30 | 711.722 ms | 750.198 ms | 767.649 ms | 774.534 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 30 | 4.826 ms | 45.198 ms | 50.795 ms | 51.278 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 30 | 231.216 ms | 243.333 ms | 244.309 ms | 244.701 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 30 | 234.565 ms | 248.939 ms | 258.038 ms | 261.323 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 30 | 479.840 ms | 518.176 ms | 526.204 ms | 527.978 ms | 0 | 0 |
| binance_spot_bookticker | decode_ms | 1014169 | 0.005 ms | 0.019 ms | 0.024 ms | 0.716 ms | 0 | 0 |
| binance_spot_bookticker | message_gap_ms | 1014168 | 0.040 ms | 8.980 ms | 30.283 ms | 442.777 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 1776 | 523.491 messages/s | 1092.528 messages/s | 1390.674 messages/s | 1842.937 messages/s | 0 | 0 |
| binance_spot_bookticker | ping_rtt_ms | 175 | 318.233 ms | 323.824 ms | 327.834 ms | 328.589 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 743.672 ms | 743.672 ms | 743.672 ms | 743.672 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 827.342 ms | 827.342 ms | 827.342 ms | 827.342 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 30 | 1.692 ms | 13.531 ms | 18.295 ms | 18.564 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 30 | 227.054 ms | 241.301 ms | 436.212 ms | 514.731 ms | 0 | 0 |
| binance_spot_clock | http_status | 30 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 30 | 257.935 ms | 272.531 ms | 463.080 ms | 540.361 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 30 | 11.525 ms | 17.005 ms | 107.068 ms | 143.448 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 30 | 0.910 ms | 1.807 ms | 2.056 ms | 2.137 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 30 | 12.618 ms | 15.546 ms | 17.359 ms | 17.997 ms | 0 | 0 |
| binance_spot_trade | decode_ms | 184211 | 0.005 ms | 0.016 ms | 0.024 ms | 0.341 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 184211 | 132.155 ms | 170.872 ms | 265.597 ms | 386.031 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 1631 | 133.081 ms | 165.939 ms | 267.550 ms | 385.509 ms | 0 | 0 |
| binance_spot_trade | message_gap_ms | 184210 | 0.034 ms | 54.052 ms | 232.604 ms | 1150.927 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 1631 | 76.899 messages/s | 278.977 messages/s | 495.300 messages/s | 1069.203 messages/s | 0 | 0 |
| binance_spot_trade | ping_rtt_ms | 174 | 320.720 ms | 328.780 ms | 330.348 ms | 331.262 ms | 0 | 0 |
| binance_spot_trade | publish_to_receive_ms | 184211 | 120.652 ms | 134.275 ms | 168.420 ms | 374.372 ms | 0 | 0 |
| binance_spot_trade | trade_to_publish_ms | 184211 | 0.000 ms | 2.000 ms | 12.000 ms | 70.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_receive_ms | 184211 | 120.999 ms | 136.376 ms | 180.064 ms | 375.372 ms | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 761.097 ms | 761.097 ms | 761.097 ms | 761.097 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 920.448 ms | 920.448 ms | 920.448 ms | 920.448 ms | 0 | 0 |
| binance_spot_trade_443 | decode_ms | 184211 | 0.005 ms | 0.014 ms | 0.023 ms | 1.847 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_estimate_ms | 184211 | 128.278 ms | 153.854 ms | 258.136 ms | 379.331 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_interval_p95_ms | 1633 | 129.020 ms | 154.902 ms | 259.562 ms | 378.849 ms | 0 | 0 |
| binance_spot_trade_443 | message_gap_ms | 184210 | 0.032 ms | 55.488 ms | 237.525 ms | 1150.739 ms | 0 | 0 |
| binance_spot_trade_443 | messages_per_second | 1633 | 76.543 messages/s | 285.272 messages/s | 495.598 messages/s | 1063.841 messages/s | 0 | 0 |
| binance_spot_trade_443 | ping_rtt_ms | 175 | 319.727 ms | 325.822 ms | 329.277 ms | 330.745 ms | 0 | 0 |
| binance_spot_trade_443 | publish_to_receive_ms | 184211 | 114.884 ms | 126.827 ms | 145.990 ms | 360.330 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_publish_ms | 184211 | 0.000 ms | 2.000 ms | 12.000 ms | 70.000 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_receive_ms | 184211 | 115.282 ms | 128.793 ms | 156.248 ms | 361.330 ms | 0 | 0 |
| binance_spot_trade_443 | ws_connect_ms | 1 | 750.121 ms | 750.121 ms | 750.121 ms | 750.121 ms | 0 | 0 |
| binance_spot_trade_443 | ws_first_message_ms | 1 | 901.513 ms | 901.513 ms | 901.513 ms | 901.513 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 30 | 4.681 ms | 40.710 ms | 49.992 ms | 50.281 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 30 | 231.079 ms | 241.750 ms | 242.048 ms | 242.155 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 30 | 240.169 ms | 249.268 ms | 252.614 ms | 252.703 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 30 | 479.532 ms | 520.108 ms | 528.848 ms | 531.348 ms | 0 | 0 |
| maker_shadow | evaluation_ms | 8801 | 0.050 ms | 0.079 ms | 0.093 ms | 0.183 ms | 0 | 0 |
| maker_shadow | receive_to_intent_ms | 2317 | 0.121 ms | 0.156 ms | 0.181 ms | 0.331 ms | 0 | 0 |
| maker_shadow | trade_to_intent_ms | 2317 | 120.627 ms | 122.788 ms | 127.934 ms | 372.230 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 8 | 79.693 ms | 238.588 ms | 238.591 ms | 238.592 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 360 | 0 |
| polygon_rpc:polygon_public | dns_ms | 1082 | 1.393 ms | 3.391 ms | 7.591 ms | 35.067 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 360 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 361 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 360 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 1082 | 55.957 ms | 59.276 ms | 64.917 ms | 79.386 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 1082 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 1082 | 94.145 ms | 100.745 ms | 108.215 ms | 129.437 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 1082 | 7.056 ms | 7.338 ms | 8.039 ms | 10.067 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 1082 | 20.857 ms | 24.476 ms | 28.396 ms | 49.840 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 37.309 ms | 37.309 ms | 37.309 ms | 37.309 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 37.183 ms | 37.183 ms | 37.183 ms | 37.183 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 359 | 31.531 ms | 41.521 ms | 50.088 ms | 62.240 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 359 | 31.387 ms | 41.442 ms | 50.038 ms | 62.182 ms | 0 | 0 |
| polymarket_clob | dns_ms | 720 | 1.676 ms | 6.421 ms | 11.408 ms | 21.840 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 720 | 58.418 ms | 71.219 ms | 86.844 ms | 192.580 ms | 0 | 0 |
| polymarket_clob | http_status | 720 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 720 | 103.302 ms | 120.606 ms | 134.618 ms | 239.646 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 360 | -801.671 ms | -698.308 ms | -684.233 ms | -675.919 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 720 | 3.111 ms | 12.389 ms | 17.648 ms | 19.537 ms | 0 | 0 |
| polymarket_clob | tls_ms | 720 | 23.680 ms | 35.656 ms | 41.716 ms | 50.982 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 361 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 722 | 2.336 ms | 4.194 ms | 9.224 ms | 14.008 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 722 | 5.163 ms | 11.608 ms | 15.904 ms | 24.254 ms | 0 | 0 |
| polymarket_gamma | http_status | 722 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 722 | 48.197 ms | 59.252 ms | 65.522 ms | 78.334 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 722 | 0.890 ms | 7.470 ms | 11.657 ms | 29.862 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 722 | 21.842 ms | 34.974 ms | 40.881 ms | 45.432 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 6 | 1.219 ms | 4.787 ms | 5.650 ms | 5.865 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 6 | 177.284 ms | 245.799 ms | 253.677 ms | 255.647 ms | 0 | 0 |
| polymarket_geoblock | http_status | 6 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 6 | 207.474 ms | 280.281 ms | 284.882 ms | 286.032 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 6 | 1.000 boolean | 1.000 boolean | 1.000 boolean | 1.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 6 | 1.135 ms | 1.256 ms | 1.284 ms | 1.291 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 6 | 17.810 ms | 23.730 ms | 24.748 ms | 25.003 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 26576 | 17.169 ms | 60.754 ms | 242.667 ms | 1518.981 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 26576 | 0.028 ms | 0.039 ms | 0.053 ms | 0.268 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 1343368 | 0.014 ms | 0.031 ms | 0.080 ms | 3.179 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 1343368 | 13.940 ms | 52.798 ms | 235.732 ms | 3271.613 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 1763 | 30.484 ms | 100.853 ms | 547.749 ms | 3270.469 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 13316 | 12.565 ms | 50.967 ms | 255.042 ms | 1714.641 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 13316 | 0.011 ms | 0.017 ms | 0.023 ms | 0.075 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 1343367 | 0.240 ms | 5.865 ms | 14.666 ms | 2854.454 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 1771 | 632.785 messages/s | 1674.558 messages/s | 2220.825 messages/s | 2641.150 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 179 | 20.827 ms | 22.513 ms | 33.367 ms | 40.353 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 1303474 | 13.876 ms | 52.225 ms | 223.286 ms | 3271.613 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 1303474 | 0.010 ms | 0.021 ms | 0.026 ms | 1.782 ms | 0 | 0 |
| polymarket_market_ws | tick_size_change_age_ms | 12 | 13.967 ms | 19.301 ms | 19.316 ms | 19.319 ms | 0 | 0 |
| polymarket_market_ws | tick_size_change_apply_ms | 12 | 0.005 ms | 0.028 ms | 0.040 ms | 0.043 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 160.675 ms | 160.675 ms | 160.675 ms | 160.675 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 203.521 ms | 203.521 ms | 203.521 ms | 203.521 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 30 | 4.183 ms | 51.384 ms | 54.705 ms | 55.702 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 30 | 0.997 ms | 1.468 ms | 1.669 ms | 1.695 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 30 | 13.184 ms | 28.513 ms | 40.613 ms | 43.453 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 30 | 19.259 ms | 68.378 ms | 74.122 ms | 75.981 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 30 | 0.382 ms | 0.413 ms | 0.416 ms | 0.417 ms | 0 | 0 |
| system_clock | system_offset_ms | 30 | -0.001 ms | 0.004 ms | 0.007 ms | 0.008 ms | 0 | 0 |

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
