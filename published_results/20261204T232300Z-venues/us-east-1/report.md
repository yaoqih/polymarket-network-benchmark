# Polymarket 网络 Benchmark 报告

节点：us-east-1
开始：2026-12-04T23:28:00.193+00:00
结束：2026-12-04T23:33:03.666+00:00
计划时长：0.08333334 小时
Polymarket 地区资格：受限（US / VA）
账户只读预检：not_configured

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 42065 | 0.006 ms | 0.023 ms | 0.027 ms | 0.235 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 42065 | 72.782 ms | 80.903 ms | 96.095 ms | 131.037 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 293 | 74.206 ms | 86.563 ms | 103.292 ms | 124.540 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 42064 | 0.057 ms | 44.159 ms | 97.408 ms | 293.835 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 293 | 125.218 messages/s | 282.674 messages/s | 370.725 messages/s | 507.610 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 29 | 222.323 ms | 229.293 ms | 235.082 ms | 237.319 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 42065 | 72.263 ms | 79.043 ms | 90.447 ms | 131.037 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 42065 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 42065 | 72.782 ms | 80.903 ms | 96.095 ms | 131.037 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 602.145 ms | 602.145 ms | 602.145 ms | 602.145 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 724.473 ms | 724.473 ms | 724.473 ms | 724.473 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 14.039 ms | 32.126 ms | 33.673 ms | 34.059 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 159.634 ms | 184.657 ms | 188.612 ms | 189.601 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 309.718 ms | 323.221 ms | 323.709 ms | 323.830 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 489.063 ms | 514.654 ms | 516.519 ms | 516.985 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 14.184 ms | 32.238 ms | 33.764 ms | 34.145 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 161.096 ms | 169.136 ms | 170.476 ms | 170.811 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 163.105 ms | 181.270 ms | 184.338 ms | 185.105 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 337.471 ms | 359.664 ms | 362.404 ms | 363.089 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_error | 0 | — | — | — | — | 14 | 0 |
| binance_spot_clock | dns_ms | 5 | 9.267 ms | 9.650 ms | 9.722 ms | 9.740 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 4.488 ms | 12.935 ms | 13.374 ms | 13.483 ms | 0 | 0 |
| binance_spot_clock | http_status | 0 | — | — | — | — | 5 | 0 |
| binance_spot_clock | http_total_ms | 5 | 41.862 ms | 58.982 ms | 59.081 ms | 59.105 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 0.810 ms | 1.151 ms | 1.218 ms | 1.234 ms | 0 | 0 |
| binance_spot_clock | time_parse_error | 0 | — | — | — | — | 5 | 0 |
| binance_spot_clock | tls_ms | 5 | 17.262 ms | 27.376 ms | 28.692 ms | 29.021 ms | 0 | 0 |
| binance_spot_trade | ws_connect_error | 0 | — | — | — | — | 14 | 0 |
| binance_spot_trade_443 | ws_connect_error | 0 | — | — | — | — | 14 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 6.720 ms | 30.177 ms | 31.417 ms | 31.727 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 152.550 ms | 189.953 ms | 196.756 ms | 198.456 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 165.515 ms | 170.088 ms | 170.199 ms | 170.227 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 347.144 ms | 368.607 ms | 370.426 ms | 370.881 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 4 | 367.248 ms | 581.701 ms | 581.702 ms | 581.703 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.309 ms | 3.418 ms | 6.279 ms | 8.267 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 54.920 ms | 56.925 ms | 58.948 ms | 74.036 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 91.025 ms | 95.656 ms | 102.475 ms | 122.699 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 6.641 ms | 7.007 ms | 7.512 ms | 13.212 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 19.483 ms | 22.676 ms | 27.223 ms | 41.812 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 114.690 ms | 114.690 ms | 114.690 ms | 114.690 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 113.518 ms | 113.518 ms | 113.518 ms | 113.518 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 59 | 101.263 ms | 113.464 ms | 127.462 ms | 134.267 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 59 | 101.202 ms | 113.411 ms | 127.404 ms | 134.213 ms | 0 | 0 |
| polymarket_clob | dns_ms | 120 | 1.578 ms | 8.703 ms | 11.413 ms | 15.435 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 131.473 ms | 272.889 ms | 286.817 ms | 410.931 ms | 0 | 0 |
| polymarket_clob | http_status | 120 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 120 | 177.181 ms | 319.266 ms | 331.521 ms | 454.207 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -470.948 ms | -446.650 ms | -441.487 ms | -441.311 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 2.882 ms | 12.195 ms | 16.322 ms | 17.848 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 24.146 ms | 39.015 ms | 40.899 ms | 45.194 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 61 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 122 | 1.727 ms | 4.127 ms | 12.358 ms | 14.727 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 122 | 5.195 ms | 10.932 ms | 13.205 ms | 20.872 ms | 0 | 0 |
| polymarket_gamma | http_status | 122 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 122 | 46.533 ms | 59.121 ms | 69.851 ms | 74.841 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 122 | 1.029 ms | 4.755 ms | 11.127 ms | 12.540 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 122 | 20.958 ms | 36.015 ms | 37.709 ms | 42.092 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 6.152 ms | 6.152 ms | 6.152 ms | 6.152 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 70.952 ms | 70.952 ms | 70.952 ms | 70.952 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 107.996 ms | 107.996 ms | 107.996 ms | 107.996 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 1.470 ms | 1.470 ms | 1.470 ms | 1.470 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 20.153 ms | 20.153 ms | 20.153 ms | 20.153 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 5661 | 56.975 ms | 2464.471 ms | 3519.429 ms | 3968.140 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 5661 | 0.026 ms | 0.038 ms | 0.050 ms | 0.090 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 182874 | 0.010 ms | 0.033 ms | 0.083 ms | 41.600 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 182874 | 55.083 ms | 2676.962 ms | 3610.248 ms | 3991.609 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 293 | 72.969 ms | 2561.783 ms | 3299.339 ms | 3972.667 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 2829 | 42.278 ms | 2484.464 ms | 3509.641 ms | 3985.882 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 2829 | 0.009 ms | 0.016 ms | 0.022 ms | 0.046 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 182873 | 0.072 ms | 8.212 ms | 19.820 ms | 2253.694 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 294 | 507.475 messages/s | 1356.786 messages/s | 1624.731 messages/s | 1888.926 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 28 | 77.780 ms | 2554.678 ms | 3169.282 ms | 3311.591 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 174390 | 55.075 ms | 2693.920 ms | 3614.508 ms | 3991.609 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 174390 | 0.007 ms | 0.019 ms | 0.024 ms | 0.793 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 393.451 ms | 393.451 ms | 393.451 ms | 393.451 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 547.223 ms | 547.223 ms | 547.223 ms | 547.223 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 34.002 ms | 38.523 ms | 38.701 ms | 38.745 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 1.046 ms | 6.173 ms | 6.942 ms | 7.134 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 17.623 ms | 43.216 ms | 47.055 ms | 48.015 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 54.496 ms | 78.743 ms | 82.388 ms | 83.300 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 5 | 0.197 ms | 0.377 ms | 0.377 ms | 0.377 ms | 0 | 0 |
| system_clock | system_offset_ms | 5 | 0.006 ms | 0.006 ms | 0.006 ms | 0.006 ms | 0 | 0 |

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
