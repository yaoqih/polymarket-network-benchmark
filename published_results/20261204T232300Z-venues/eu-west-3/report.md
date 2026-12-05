# Polymarket 网络 Benchmark 报告

节点：eu-west-3
开始：2026-12-04T23:28:00.506+00:00
结束：2026-12-04T23:33:04.276+00:00
计划时长：0.08333334 小时
Polymarket 地区资格：受限（FR / IDF）
账户只读预检：not_configured

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 42015 | 0.005 ms | 0.016 ms | 0.026 ms | 0.478 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 42015 | 128.547 ms | 147.019 ms | 157.538 ms | 187.401 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 291 | 130.472 ms | 152.361 ms | 167.821 ms | 182.955 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 42014 | 0.049 ms | 44.005 ms | 97.185 ms | 293.896 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 291 | 128.208 messages/s | 266.447 messages/s | 418.488 messages/s | 492.253 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 29 | 223.916 ms | 262.852 ms | 307.861 ms | 318.775 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 42015 | 110.302 ms | 117.907 ms | 131.368 ms | 153.914 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 42015 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 42015 | 110.844 ms | 120.071 ms | 134.750 ms | 163.187 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 955.823 ms | 955.823 ms | 955.823 ms | 955.823 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1030.065 ms | 1030.065 ms | 1030.065 ms | 1030.065 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 18.382 ms | 36.205 ms | 39.279 ms | 40.047 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 233.608 ms | 264.338 ms | 269.619 ms | 270.940 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 456.438 ms | 461.724 ms | 462.579 ms | 462.793 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 711.212 ms | 735.087 ms | 735.474 ms | 735.571 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 18.628 ms | 37.110 ms | 40.072 ms | 40.812 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 223.092 ms | 243.893 ms | 244.100 ms | 244.152 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 234.582 ms | 252.831 ms | 255.358 ms | 255.990 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 482.019 ms | 516.619 ms | 519.083 ms | 519.699 ms | 0 | 0 |
| binance_spot_bookticker | decode_ms | 158783 | 0.009 ms | 0.019 ms | 0.026 ms | 4.944 ms | 0 | 0 |
| binance_spot_bookticker | message_gap_ms | 158782 | 0.817 ms | 8.466 ms | 22.869 ms | 128.345 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 297 | 498.505 messages/s | 817.106 messages/s | 950.193 messages/s | 1061.806 messages/s | 0 | 0 |
| binance_spot_bookticker | ping_rtt_ms | 29 | 224.468 ms | 314.610 ms | 320.426 ms | 320.869 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 729.158 ms | 729.158 ms | 729.158 ms | 729.158 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 839.859 ms | 839.859 ms | 839.859 ms | 839.859 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 5 | 2.657 ms | 4.230 ms | 4.386 ms | 4.425 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 222.720 ms | 227.882 ms | 227.920 ms | 227.929 ms | 0 | 0 |
| binance_spot_clock | http_status | 5 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 5 | 255.778 ms | 291.782 ms | 297.452 ms | 298.869 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 5 | 17.443 ms | 31.161 ms | 33.585 ms | 34.191 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 1.111 ms | 1.396 ms | 1.417 ms | 1.423 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 5 | 15.747 ms | 21.743 ms | 22.824 ms | 23.094 ms | 0 | 0 |
| binance_spot_trade | decode_ms | 42054 | 0.005 ms | 0.017 ms | 0.025 ms | 1.825 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 42054 | 131.625 ms | 149.881 ms | 162.197 ms | 189.010 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 291 | 133.396 ms | 154.868 ms | 169.616 ms | 183.439 ms | 0 | 0 |
| binance_spot_trade | message_gap_ms | 42053 | 0.054 ms | 44.170 ms | 97.357 ms | 294.709 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 291 | 129.129 messages/s | 268.234 messages/s | 418.231 messages/s | 491.840 messages/s | 0 | 0 |
| binance_spot_trade | ping_rtt_ms | 29 | 320.596 ms | 324.181 ms | 324.213 ms | 324.224 ms | 0 | 0 |
| binance_spot_trade | publish_to_receive_ms | 42054 | 113.748 ms | 120.749 ms | 134.421 ms | 152.170 ms | 0 | 0 |
| binance_spot_trade | trade_to_publish_ms | 42054 | 0.000 ms | 1.000 ms | 8.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_receive_ms | 42054 | 114.004 ms | 122.895 ms | 139.221 ms | 161.046 ms | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 763.611 ms | 763.611 ms | 763.611 ms | 763.611 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 815.366 ms | 815.366 ms | 815.366 ms | 815.366 ms | 0 | 0 |
| binance_spot_trade_443 | decode_ms | 42055 | 0.005 ms | 0.016 ms | 0.026 ms | 0.476 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_estimate_ms | 42055 | 128.162 ms | 146.293 ms | 156.351 ms | 363.513 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_interval_p95_ms | 292 | 129.936 ms | 150.486 ms | 168.847 ms | 363.272 ms | 0 | 0 |
| binance_spot_trade_443 | message_gap_ms | 42054 | 0.051 ms | 44.237 ms | 97.083 ms | 295.150 ms | 0 | 0 |
| binance_spot_trade_443 | messages_per_second | 292 | 128.952 messages/s | 266.009 messages/s | 417.701 messages/s | 492.234 messages/s | 0 | 0 |
| binance_spot_trade_443 | ping_rtt_ms | 29 | 226.154 ms | 234.867 ms | 251.110 ms | 257.131 ms | 0 | 0 |
| binance_spot_trade_443 | publish_to_receive_ms | 42055 | 110.270 ms | 116.362 ms | 128.902 ms | 344.473 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_publish_ms | 42055 | 0.000 ms | 1.000 ms | 8.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_receive_ms | 42055 | 110.535 ms | 118.334 ms | 132.997 ms | 344.473 ms | 0 | 0 |
| binance_spot_trade_443 | ws_connect_ms | 1 | 675.073 ms | 675.073 ms | 675.073 ms | 675.073 ms | 0 | 0 |
| binance_spot_trade_443 | ws_first_message_ms | 1 | 790.014 ms | 790.014 ms | 790.014 ms | 790.014 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 14.707 ms | 26.395 ms | 27.737 ms | 28.073 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 226.441 ms | 256.120 ms | 261.383 ms | 262.698 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 242.381 ms | 244.978 ms | 245.454 ms | 245.573 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 492.251 ms | 507.601 ms | 509.681 ms | 510.202 ms | 0 | 0 |
| maker_shadow | evaluation_ms | 2758 | 0.047 ms | 0.066 ms | 0.083 ms | 10.246 ms | 0 | 0 |
| maker_shadow | receive_to_intent_ms | 36 | 0.110 ms | 0.139 ms | 0.217 ms | 0.258 ms | 0 | 0 |
| maker_shadow | trade_to_intent_ms | 36 | 113.820 ms | 116.679 ms | 138.496 ms | 148.593 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 4 | 134.575 ms | 189.541 ms | 189.542 ms | 189.542 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.394 ms | 4.584 ms | 9.823 ms | 22.836 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 11.074 ms | 60.412 ms | 61.342 ms | 63.570 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 54.619 ms | 106.477 ms | 114.225 ms | 130.740 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 9.163 ms | 9.731 ms | 12.078 ms | 12.849 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 23.399 ms | 27.280 ms | 31.382 ms | 33.269 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 34.345 ms | 34.345 ms | 34.345 ms | 34.345 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 34.274 ms | 34.274 ms | 34.274 ms | 34.274 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 59 | 25.872 ms | 33.440 ms | 59.941 ms | 71.123 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 59 | 25.820 ms | 33.391 ms | 59.757 ms | 70.987 ms | 0 | 0 |
| polymarket_clob | dns_ms | 120 | 1.733 ms | 9.469 ms | 12.291 ms | 13.464 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 54.992 ms | 76.650 ms | 81.546 ms | 81.954 ms | 0 | 0 |
| polymarket_clob | http_status | 120 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 120 | 103.059 ms | 126.576 ms | 133.720 ms | 147.813 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -826.905 ms | -812.894 ms | -808.913 ms | -807.557 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 2.384 ms | 15.441 ms | 19.790 ms | 20.537 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 26.752 ms | 41.806 ms | 54.018 ms | 66.231 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 61 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 122 | 2.535 ms | 7.839 ms | 14.189 ms | 15.039 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 122 | 5.162 ms | 10.575 ms | 12.926 ms | 14.035 ms | 0 | 0 |
| polymarket_gamma | http_status | 122 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 122 | 48.024 ms | 62.166 ms | 84.047 ms | 110.254 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 122 | 0.910 ms | 4.752 ms | 13.330 ms | 25.551 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 122 | 21.685 ms | 37.070 ms | 46.880 ms | 85.948 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 8.565 ms | 8.565 ms | 8.565 ms | 8.565 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 144.981 ms | 144.981 ms | 144.981 ms | 144.981 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 184.982 ms | 184.982 ms | 184.982 ms | 184.982 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 1.629 ms | 1.629 ms | 1.629 ms | 1.629 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 20.588 ms | 20.588 ms | 20.588 ms | 20.588 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 5661 | 17.186 ms | 43.927 ms | 75.955 ms | 131.896 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 5661 | 0.027 ms | 0.038 ms | 0.053 ms | 0.111 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 182937 | 0.014 ms | 0.036 ms | 0.084 ms | 11.142 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 182937 | 13.397 ms | 42.255 ms | 80.905 ms | 1327.073 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 291 | 33.312 ms | 72.368 ms | 154.789 ms | 569.816 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 2832 | 8.904 ms | 27.014 ms | 59.170 ms | 112.990 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 2832 | 0.010 ms | 0.016 ms | 0.026 ms | 0.073 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 182936 | 0.316 ms | 7.373 ms | 16.781 ms | 2251.615 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 295 | 487.034 messages/s | 1506.738 messages/s | 2146.153 messages/s | 2347.124 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 29 | 11.257 ms | 25.507 ms | 33.500 ms | 36.232 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 174450 | 13.414 ms | 42.670 ms | 81.679 ms | 1327.073 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 174450 | 0.010 ms | 0.020 ms | 0.028 ms | 4.555 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 139.374 ms | 139.374 ms | 139.374 ms | 139.374 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 163.102 ms | 163.102 ms | 163.102 ms | 163.102 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 26.269 ms | 46.155 ms | 49.182 ms | 49.938 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 1.277 ms | 10.799 ms | 12.408 ms | 12.810 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 20.414 ms | 54.505 ms | 60.670 ms | 62.211 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 47.791 ms | 85.277 ms | 87.343 ms | 87.859 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 5 | 0.179 ms | 0.360 ms | 0.396 ms | 0.405 ms | 0 | 0 |
| system_clock | system_offset_ms | 5 | -0.002 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0 | 0 |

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
