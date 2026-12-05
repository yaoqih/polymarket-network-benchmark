# Polymarket 网络 Benchmark 报告

节点：ap-northeast-1
开始：2026-12-04T23:28:00.498+00:00
结束：2026-12-04T23:33:04.812+00:00
计划时长：0.08333334 小时
Polymarket 地区资格：受限（JP / 13）
账户只读预检：not_configured

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 42118 | 0.005 ms | 0.015 ms | 0.026 ms | 4.592 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 42118 | 15.211 ms | 63.091 ms | 72.941 ms | 102.210 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 293 | 17.449 ms | 66.572 ms | 82.082 ms | 97.209 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 42117 | 0.046 ms | 44.110 ms | 97.272 ms | 294.080 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 293 | 125.205 messages/s | 279.616 messages/s | 394.221 messages/s | 481.584 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 29 | 18.809 ms | 26.152 ms | 72.402 ms | 89.909 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 42118 | 2.565 ms | 11.170 ms | 24.494 ms | 45.071 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 42118 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 42118 | 3.016 ms | 13.492 ms | 26.989 ms | 54.422 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 141.276 ms | 141.276 ms | 141.276 ms | 141.276 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 276.108 ms | 276.108 ms | 276.108 ms | 276.108 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 25.840 ms | 98.144 ms | 111.939 ms | 115.388 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 3.580 ms | 55.396 ms | 64.334 ms | 66.568 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 33.889 ms | 57.693 ms | 60.746 ms | 61.510 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 54.020 ms | 172.204 ms | 178.977 ms | 180.671 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 26.184 ms | 98.278 ms | 112.163 ms | 115.635 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 25.563 ms | 51.588 ms | 56.353 ms | 57.544 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 19.446 ms | 30.659 ms | 30.765 ms | 30.791 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 52.738 ms | 162.836 ms | 172.051 ms | 174.354 ms | 0 | 0 |
| binance_spot_bookticker | decode_ms | 159176 | 0.009 ms | 0.019 ms | 0.026 ms | 11.445 ms | 0 | 0 |
| binance_spot_bookticker | message_gap_ms | 159175 | 0.830 ms | 8.741 ms | 22.988 ms | 100.859 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 298 | 498.602 messages/s | 807.055 messages/s | 969.769 messages/s | 1061.742 messages/s | 0 | 0 |
| binance_spot_bookticker | ping_rtt_ms | 29 | 23.089 ms | 34.737 ms | 61.539 ms | 71.195 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 114.722 ms | 114.722 ms | 114.722 ms | 114.722 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 176.097 ms | 176.097 ms | 176.097 ms | 176.097 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 5 | 4.211 ms | 8.174 ms | 8.877 ms | 9.052 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 9.247 ms | 33.627 ms | 38.265 ms | 39.424 ms | 0 | 0 |
| binance_spot_clock | http_status | 5 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 5 | 38.969 ms | 118.538 ms | 134.249 ms | 138.176 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 5 | 11.533 ms | 49.209 ms | 56.505 ms | 58.329 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 2.336 ms | 3.589 ms | 3.767 ms | 3.811 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 5 | 16.270 ms | 41.830 ms | 46.733 ms | 47.959 ms | 0 | 0 |
| binance_spot_trade | decode_ms | 42130 | 0.005 ms | 0.015 ms | 0.025 ms | 2.332 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 42130 | 14.986 ms | 62.288 ms | 69.775 ms | 101.402 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 291 | 16.373 ms | 64.722 ms | 78.162 ms | 93.683 ms | 0 | 0 |
| binance_spot_trade | message_gap_ms | 42129 | 0.050 ms | 44.196 ms | 97.620 ms | 295.239 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 291 | 123.908 messages/s | 279.409 messages/s | 390.439 messages/s | 437.489 messages/s | 0 | 0 |
| binance_spot_trade | ping_rtt_ms | 29 | 24.132 ms | 33.149 ms | 62.308 ms | 73.483 ms | 0 | 0 |
| binance_spot_trade | publish_to_receive_ms | 42130 | 2.429 ms | 8.609 ms | 17.935 ms | 40.327 ms | 0 | 0 |
| binance_spot_trade | trade_to_publish_ms | 42130 | 0.000 ms | 1.000 ms | 8.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_receive_ms | 42130 | 2.733 ms | 10.269 ms | 22.672 ms | 48.157 ms | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 164.753 ms | 164.753 ms | 164.753 ms | 164.753 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 221.521 ms | 221.521 ms | 221.521 ms | 221.521 ms | 0 | 0 |
| binance_spot_trade_443 | decode_ms | 42130 | 0.005 ms | 0.014 ms | 0.024 ms | 2.833 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_estimate_ms | 42130 | 15.129 ms | 62.617 ms | 71.860 ms | 101.803 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_interval_p95_ms | 292 | 16.956 ms | 65.808 ms | 79.015 ms | 93.178 ms | 0 | 0 |
| binance_spot_trade_443 | message_gap_ms | 42129 | 0.042 ms | 44.327 ms | 97.668 ms | 294.931 ms | 0 | 0 |
| binance_spot_trade_443 | messages_per_second | 292 | 123.129 messages/s | 276.200 messages/s | 390.184 messages/s | 437.822 messages/s | 0 | 0 |
| binance_spot_trade_443 | ping_rtt_ms | 29 | 23.774 ms | 29.129 ms | 57.963 ms | 68.644 ms | 0 | 0 |
| binance_spot_trade_443 | publish_to_receive_ms | 42130 | 2.551 ms | 11.082 ms | 21.369 ms | 40.211 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_publish_ms | 42130 | 0.000 ms | 1.000 ms | 8.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_receive_ms | 42130 | 2.832 ms | 13.080 ms | 23.422 ms | 49.733 ms | 0 | 0 |
| binance_spot_trade_443 | ws_connect_ms | 1 | 139.025 ms | 139.025 ms | 139.025 ms | 139.025 ms | 0 | 0 |
| binance_spot_trade_443 | ws_first_message_ms | 1 | 195.457 ms | 195.457 ms | 195.457 ms | 195.457 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 9.217 ms | 79.095 ms | 92.131 ms | 95.390 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 1.046 ms | 43.252 ms | 51.529 ms | 53.599 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 32.325 ms | 53.776 ms | 56.481 ms | 57.157 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 51.440 ms | 117.365 ms | 118.198 ms | 118.406 ms | 0 | 0 |
| maker_shadow | evaluation_ms | 2721 | 0.047 ms | 0.066 ms | 0.078 ms | 0.111 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 4 | 735.244 ms | 1242.237 ms | 1242.238 ms | 1242.238 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.357 ms | 4.670 ms | 9.387 ms | 11.176 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 130.641 ms | 132.814 ms | 133.208 ms | 133.835 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 291.680 ms | 296.653 ms | 300.464 ms | 302.437 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 69.326 ms | 70.442 ms | 71.389 ms | 74.320 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 81.305 ms | 82.917 ms | 83.640 ms | 85.876 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 246.160 ms | 246.160 ms | 246.160 ms | 246.160 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 246.076 ms | 246.076 ms | 246.076 ms | 246.076 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 59 | 238.898 ms | 264.158 ms | 309.719 ms | 316.133 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 59 | 238.843 ms | 264.127 ms | 309.640 ms | 316.081 ms | 0 | 0 |
| polymarket_clob | dns_ms | 120 | 1.623 ms | 5.999 ms | 7.996 ms | 28.229 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 274.894 ms | 297.496 ms | 755.396 ms | 772.102 ms | 0 | 0 |
| polymarket_clob | http_status | 120 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 120 | 305.838 ms | 352.196 ms | 783.863 ms | 806.111 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -482.986 ms | -463.325 ms | 264.766 ms | 273.261 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 2.044 ms | 3.017 ms | 9.112 ms | 12.377 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 15.292 ms | 20.464 ms | 32.624 ms | 44.516 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 61 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 122 | 2.527 ms | 4.930 ms | 14.311 ms | 14.577 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 122 | 167.855 ms | 171.789 ms | 178.193 ms | 283.790 ms | 0 | 0 |
| polymarket_gamma | http_status | 122 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 122 | 366.414 ms | 373.984 ms | 426.464 ms | 482.630 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 122 | 86.805 ms | 87.577 ms | 90.304 ms | 92.906 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 122 | 99.003 ms | 102.273 ms | 122.692 ms | 152.878 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 15.534 ms | 15.534 ms | 15.534 ms | 15.534 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 354.380 ms | 354.380 ms | 354.380 ms | 354.380 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 422.329 ms | 422.329 ms | 422.329 ms | 422.329 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 1.821 ms | 1.821 ms | 1.821 ms | 1.821 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 38.665 ms | 38.665 ms | 38.665 ms | 38.665 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 5418 | 133.487 ms | 2103.707 ms | 7095.696 ms | 8076.853 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 5418 | 0.028 ms | 0.040 ms | 0.057 ms | 1.677 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 175205 | 0.011 ms | 0.033 ms | 0.085 ms | 5.784 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 175205 | 126.447 ms | 3279.559 ms | 7754.762 ms | 8119.242 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 289 | 147.629 ms | 2335.525 ms | 6458.330 ms | 8057.046 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 2703 | 114.750 ms | 2077.169 ms | 7100.969 ms | 8084.164 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 2703 | 0.008 ms | 0.016 ms | 0.025 ms | 0.042 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 175204 | 0.085 ms | 8.108 ms | 20.742 ms | 2055.986 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 290 | 463.898 messages/s | 1346.879 messages/s | 1663.966 messages/s | 2574.069 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 27 | 219.818 ms | 743.097 ms | 2876.574 ms | 3578.567 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 167093 | 126.583 ms | 3350.696 ms | 7775.878 ms | 8119.242 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 167093 | 0.007 ms | 0.020 ms | 0.026 ms | 10.481 ms | 0 | 0 |
| polymarket_market_ws | recovery_gap_ms | 1 | 2055.986 ms | 2055.986 ms | 2055.986 ms | 2055.986 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 2 | 836.319 ms | 850.286 ms | 851.527 ms | 851.838 ms | 0 | 0 |
| polymarket_market_ws | ws_disconnect | 1 | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 1.000 disconnects | 0 | 0 |
| polymarket_market_ws | ws_error | 0 | — | — | — | — | 1 | 0 |
| polymarket_market_ws | ws_first_message_ms | 2 | 1134.424 ms | 1206.314 ms | 1212.704 ms | 1214.302 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 26.269 ms | 98.449 ms | 112.324 ms | 115.792 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 87.499 ms | 95.523 ms | 97.082 ms | 97.472 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 99.896 ms | 105.769 ms | 106.595 ms | 106.801 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 213.996 ms | 293.390 ms | 306.393 ms | 309.643 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 5 | 0.219 ms | 0.238 ms | 0.241 ms | 0.242 ms | 0 | 0 |
| system_clock | system_offset_ms | 5 | 0.007 ms | 0.010 ms | 0.010 ms | 0.010 ms | 0 | 0 |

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
