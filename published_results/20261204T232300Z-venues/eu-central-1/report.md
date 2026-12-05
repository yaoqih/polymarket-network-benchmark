# Polymarket 网络 Benchmark 报告

节点：eu-central-1
开始：2026-12-04T23:28:00.428+00:00
结束：2026-12-04T23:33:04.372+00:00
计划时长：0.08333334 小时
Polymarket 地区资格：受限（DE / HE）
账户只读预检：not_configured

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 42010 | 0.005 ms | 0.020 ms | 0.027 ms | 4.584 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 42010 | 140.211 ms | 152.954 ms | 166.236 ms | 192.393 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 291 | 140.538 ms | 157.151 ms | 173.164 ms | 189.039 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 42009 | 0.053 ms | 44.100 ms | 97.190 ms | 293.928 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 291 | 128.581 messages/s | 264.893 messages/s | 418.531 messages/s | 491.303 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 28 | 319.827 ms | 325.364 ms | 326.433 ms | 326.761 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 42010 | 115.071 ms | 121.897 ms | 132.536 ms | 157.716 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 42010 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 42010 | 115.643 ms | 123.749 ms | 138.360 ms | 167.288 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 939.734 ms | 939.734 ms | 939.734 ms | 939.734 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1053.759 ms | 1053.759 ms | 1053.759 ms | 1053.759 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 24.387 ms | 35.316 ms | 35.479 ms | 35.519 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 244.235 ms | 246.421 ms | 246.501 ms | 246.521 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 492.317 ms | 501.372 ms | 502.314 ms | 502.549 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 760.989 ms | 775.326 ms | 776.331 ms | 776.583 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 31.389 ms | 35.654 ms | 35.737 ms | 35.758 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 251.892 ms | 263.014 ms | 264.783 ms | 265.225 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 255.437 ms | 269.572 ms | 272.225 ms | 272.888 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 535.809 ms | 545.316 ms | 546.153 ms | 546.362 ms | 0 | 0 |
| binance_spot_bookticker | decode_ms | 158767 | 0.009 ms | 0.020 ms | 0.027 ms | 2.331 ms | 0 | 0 |
| binance_spot_bookticker | message_gap_ms | 158766 | 0.815 ms | 8.836 ms | 23.031 ms | 248.763 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 297 | 506.111 messages/s | 828.049 messages/s | 912.640 messages/s | 1053.569 messages/s | 0 | 0 |
| binance_spot_bookticker | ping_rtt_ms | 29 | 275.856 ms | 326.384 ms | 408.342 ms | 440.201 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 706.740 ms | 706.740 ms | 706.740 ms | 706.740 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 776.082 ms | 776.082 ms | 776.082 ms | 776.082 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 5 | 2.011 ms | 2.784 ms | 2.815 ms | 2.823 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 234.798 ms | 243.964 ms | 244.305 ms | 244.390 ms | 0 | 0 |
| binance_spot_clock | http_status | 5 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 5 | 283.547 ms | 325.805 ms | 333.752 ms | 335.738 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 5 | 23.487 ms | 33.262 ms | 34.758 ms | 35.132 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 1.654 ms | 2.104 ms | 2.141 ms | 2.151 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 5 | 21.167 ms | 32.946 ms | 33.925 ms | 34.169 ms | 0 | 0 |
| binance_spot_trade | decode_ms | 42046 | 0.005 ms | 0.017 ms | 0.026 ms | 0.444 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 42046 | 154.162 ms | 166.780 ms | 178.872 ms | 205.726 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 291 | 154.366 ms | 171.229 ms | 188.110 ms | 200.061 ms | 0 | 0 |
| binance_spot_trade | message_gap_ms | 42045 | 0.054 ms | 44.055 ms | 97.247 ms | 293.935 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 291 | 128.900 messages/s | 266.609 messages/s | 418.516 messages/s | 491.742 messages/s | 0 | 0 |
| binance_spot_trade | ping_rtt_ms | 28 | 325.933 ms | 333.738 ms | 335.466 ms | 335.851 ms | 0 | 0 |
| binance_spot_trade | publish_to_receive_ms | 42046 | 128.979 ms | 136.048 ms | 147.583 ms | 169.328 ms | 0 | 0 |
| binance_spot_trade | trade_to_publish_ms | 42046 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_receive_ms | 42046 | 129.534 ms | 138.391 ms | 151.015 ms | 178.381 ms | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 819.568 ms | 819.568 ms | 819.568 ms | 819.568 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 928.538 ms | 928.538 ms | 928.538 ms | 928.538 ms | 0 | 0 |
| binance_spot_trade_443 | decode_ms | 42047 | 0.005 ms | 0.018 ms | 0.026 ms | 5.815 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_estimate_ms | 42047 | 153.498 ms | 165.916 ms | 176.436 ms | 205.352 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_interval_p95_ms | 292 | 153.606 ms | 170.233 ms | 182.375 ms | 197.321 ms | 0 | 0 |
| binance_spot_trade_443 | message_gap_ms | 42046 | 0.049 ms | 44.177 ms | 97.139 ms | 295.742 ms | 0 | 0 |
| binance_spot_trade_443 | messages_per_second | 292 | 129.105 messages/s | 270.313 messages/s | 417.816 messages/s | 491.780 messages/s | 0 | 0 |
| binance_spot_trade_443 | ping_rtt_ms | 28 | 325.102 ms | 332.466 ms | 335.003 ms | 335.738 ms | 0 | 0 |
| binance_spot_trade_443 | publish_to_receive_ms | 42047 | 128.762 ms | 134.441 ms | 144.611 ms | 171.588 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_publish_ms | 42047 | 0.000 ms | 1.000 ms | 8.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_receive_ms | 42047 | 129.039 ms | 136.524 ms | 149.002 ms | 175.975 ms | 0 | 0 |
| binance_spot_trade_443 | ws_connect_ms | 1 | 793.341 ms | 793.341 ms | 793.341 ms | 793.341 ms | 0 | 0 |
| binance_spot_trade_443 | ws_first_message_ms | 1 | 830.041 ms | 830.041 ms | 830.041 ms | 830.041 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 16.944 ms | 28.846 ms | 29.178 ms | 29.261 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 237.242 ms | 252.992 ms | 255.594 ms | 256.245 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 249.919 ms | 273.377 ms | 277.535 ms | 278.574 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 514.623 ms | 535.376 ms | 538.045 ms | 538.713 ms | 0 | 0 |
| maker_shadow | evaluation_ms | 2761 | 0.048 ms | 0.069 ms | 0.090 ms | 1.366 ms | 0 | 0 |
| maker_shadow | receive_to_intent_ms | 33 | 0.113 ms | 0.155 ms | 0.223 ms | 0.253 ms | 0 | 0 |
| maker_shadow | trade_to_intent_ms | 33 | 128.969 ms | 131.748 ms | 141.695 ms | 146.145 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 4 | 173.982 ms | 216.871 ms | 216.872 ms | 216.872 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.422 ms | 4.192 ms | 7.370 ms | 10.457 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 44.304 ms | 47.211 ms | 59.072 ms | 85.807 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 71.714 ms | 79.929 ms | 97.937 ms | 113.352 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 1.203 ms | 1.542 ms | 1.859 ms | 2.045 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 15.486 ms | 20.015 ms | 24.813 ms | 32.948 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 37.501 ms | 37.501 ms | 37.501 ms | 37.501 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 36.607 ms | 36.607 ms | 36.607 ms | 36.607 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 59 | 31.181 ms | 42.204 ms | 46.626 ms | 51.638 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 59 | 31.126 ms | 42.009 ms | 46.234 ms | 51.616 ms | 0 | 0 |
| polymarket_clob | dns_ms | 120 | 1.991 ms | 9.368 ms | 14.894 ms | 15.522 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 58.645 ms | 74.285 ms | 82.531 ms | 85.610 ms | 0 | 0 |
| polymarket_clob | http_status | 120 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 120 | 107.343 ms | 126.328 ms | 136.572 ms | 137.611 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -813.930 ms | -782.517 ms | -780.581 ms | -780.102 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 2.066 ms | 17.134 ms | 19.309 ms | 19.932 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 25.812 ms | 38.121 ms | 44.732 ms | 45.898 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 61 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 122 | 2.593 ms | 7.572 ms | 18.158 ms | 19.637 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 122 | 4.372 ms | 9.487 ms | 12.884 ms | 16.718 ms | 0 | 0 |
| polymarket_gamma | http_status | 122 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 122 | 49.924 ms | 67.782 ms | 74.419 ms | 79.813 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 122 | 0.863 ms | 7.459 ms | 16.592 ms | 23.689 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 122 | 22.592 ms | 38.066 ms | 41.888 ms | 47.539 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 10.387 ms | 10.387 ms | 10.387 ms | 10.387 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 187.674 ms | 187.674 ms | 187.674 ms | 187.674 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 245.405 ms | 245.405 ms | 245.405 ms | 245.405 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 3.966 ms | 3.966 ms | 3.966 ms | 3.966 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 30.579 ms | 30.579 ms | 30.579 ms | 30.579 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 5661 | 18.272 ms | 74.375 ms | 250.897 ms | 434.404 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 5661 | 0.028 ms | 0.041 ms | 0.058 ms | 0.642 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 182922 | 0.014 ms | 0.037 ms | 0.086 ms | 10.078 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 182922 | 15.149 ms | 68.172 ms | 212.642 ms | 1326.684 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 292 | 34.026 ms | 98.811 ms | 345.936 ms | 574.032 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 2831 | 11.260 ms | 60.711 ms | 244.511 ms | 420.085 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 2831 | 0.010 ms | 0.017 ms | 0.027 ms | 0.180 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 182921 | 0.269 ms | 7.539 ms | 16.401 ms | 2254.355 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 295 | 481.369 messages/s | 1500.499 messages/s | 2196.863 messages/s | 2503.600 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 29 | 17.241 ms | 37.074 ms | 42.657 ms | 44.701 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 174436 | 15.100 ms | 66.919 ms | 212.407 ms | 1326.684 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 174436 | 0.010 ms | 0.021 ms | 0.028 ms | 3.727 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 145.399 ms | 145.399 ms | 145.399 ms | 145.399 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 181.159 ms | 181.159 ms | 181.159 ms | 181.159 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 39.073 ms | 54.807 ms | 56.002 ms | 56.301 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 1.062 ms | 1.347 ms | 1.380 ms | 1.388 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 15.556 ms | 20.237 ms | 20.862 ms | 21.018 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 60.664 ms | 70.476 ms | 71.435 ms | 71.675 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 5 | 0.405 ms | 0.420 ms | 0.420 ms | 0.420 ms | 0 | 0 |
| system_clock | system_offset_ms | 5 | -0.000 ms | 0.003 ms | 0.003 ms | 0.003 ms | 0 | 0 |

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
