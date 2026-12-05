# Polymarket 网络 Benchmark 报告

节点：eu-central-2
开始：2026-12-04T23:28:00.170+00:00
结束：2026-12-04T23:33:04.026+00:00
计划时长：0.08333334 小时
Polymarket 地区资格：允许（CH / ZH）
账户只读预检：not_configured

| 服务 | 指标 | 样本 | P50 | P95 | P99 | 最大值 | 失败 | 超时 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| binance_backup_spot_trade | decode_ms | 42031 | 0.005 ms | 0.019 ms | 0.029 ms | 0.082 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_estimate_ms | 42031 | 131.289 ms | 144.420 ms | 156.425 ms | 171.716 ms | 0 | 0 |
| binance_backup_spot_trade | event_age_interval_p95_ms | 290 | 132.757 ms | 151.471 ms | 164.887 ms | 168.246 ms | 0 | 0 |
| binance_backup_spot_trade | message_gap_ms | 42030 | 0.050 ms | 44.151 ms | 97.553 ms | 293.746 ms | 0 | 0 |
| binance_backup_spot_trade | messages_per_second | 290 | 124.416 messages/s | 277.645 messages/s | 390.712 messages/s | 437.574 messages/s | 0 | 0 |
| binance_backup_spot_trade | ping_rtt_ms | 29 | 318.143 ms | 321.498 ms | 321.653 ms | 321.700 ms | 0 | 0 |
| binance_backup_spot_trade | publish_to_receive_ms | 42031 | 112.434 ms | 121.237 ms | 132.551 ms | 154.738 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_publish_ms | 42031 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_backup_spot_trade | trade_to_receive_ms | 42031 | 112.950 ms | 123.158 ms | 136.133 ms | 164.233 ms | 0 | 0 |
| binance_backup_spot_trade | ws_connect_ms | 1 | 925.213 ms | 925.213 ms | 925.213 ms | 925.213 ms | 0 | 0 |
| binance_backup_spot_trade | ws_first_message_ms | 1 | 1055.704 ms | 1055.704 ms | 1055.704 ms | 1055.704 ms | 0 | 0 |
| binance_backup_trade_transport | dns_ms | 5 | 17.316 ms | 41.488 ms | 43.006 ms | 43.385 ms | 0 | 0 |
| binance_backup_trade_transport | tcp_ms | 5 | 230.265 ms | 261.514 ms | 267.454 ms | 268.939 ms | 0 | 0 |
| binance_backup_trade_transport | tls_ms | 5 | 464.388 ms | 469.684 ms | 470.579 ms | 470.803 ms | 0 | 0 |
| binance_backup_trade_transport | transport_total_ms | 5 | 723.391 ms | 747.473 ms | 750.239 ms | 750.931 ms | 0 | 0 |
| binance_bookticker_transport | dns_ms | 5 | 18.848 ms | 43.613 ms | 43.670 ms | 43.684 ms | 0 | 0 |
| binance_bookticker_transport | tcp_ms | 5 | 237.518 ms | 247.596 ms | 248.558 ms | 248.799 ms | 0 | 0 |
| binance_bookticker_transport | tls_ms | 5 | 235.627 ms | 239.993 ms | 240.618 ms | 240.775 ms | 0 | 0 |
| binance_bookticker_transport | transport_total_ms | 5 | 492.835 ms | 511.567 ms | 512.096 ms | 512.228 ms | 0 | 0 |
| binance_spot_bookticker | decode_ms | 158764 | 0.009 ms | 0.017 ms | 0.023 ms | 0.113 ms | 0 | 0 |
| binance_spot_bookticker | message_gap_ms | 158763 | 0.854 ms | 8.461 ms | 22.912 ms | 192.152 ms | 0 | 0 |
| binance_spot_bookticker | messages_per_second | 297 | 507.987 messages/s | 791.558 messages/s | 947.779 messages/s | 1053.648 messages/s | 0 | 0 |
| binance_spot_bookticker | ping_rtt_ms | 28 | 321.018 ms | 327.341 ms | 329.547 ms | 330.153 ms | 0 | 0 |
| binance_spot_bookticker | ws_connect_ms | 1 | 756.466 ms | 756.466 ms | 756.466 ms | 756.466 ms | 0 | 0 |
| binance_spot_bookticker | ws_first_message_ms | 1 | 773.431 ms | 773.431 ms | 773.431 ms | 773.431 ms | 0 | 0 |
| binance_spot_clock | dns_ms | 5 | 1.809 ms | 4.104 ms | 4.144 ms | 4.154 ms | 0 | 0 |
| binance_spot_clock | http_response_ms | 5 | 225.278 ms | 228.916 ms | 228.996 ms | 229.016 ms | 0 | 0 |
| binance_spot_clock | http_status | 5 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| binance_spot_clock | http_total_ms | 5 | 261.493 ms | 284.588 ms | 287.933 ms | 288.770 ms | 0 | 0 |
| binance_spot_clock | server_clock_offset_estimate_ms | 5 | 15.017 ms | 27.906 ms | 29.247 ms | 29.583 ms | 0 | 0 |
| binance_spot_clock | tcp_ms | 5 | 0.965 ms | 2.422 ms | 2.686 ms | 2.752 ms | 0 | 0 |
| binance_spot_clock | tls_ms | 5 | 15.525 ms | 33.090 ms | 36.532 ms | 37.393 ms | 0 | 0 |
| binance_spot_trade | decode_ms | 42066 | 0.005 ms | 0.013 ms | 0.024 ms | 0.078 ms | 0 | 0 |
| binance_spot_trade | event_age_estimate_ms | 42066 | 129.939 ms | 144.254 ms | 155.053 ms | 354.789 ms | 0 | 0 |
| binance_spot_trade | event_age_interval_p95_ms | 293 | 131.486 ms | 148.706 ms | 162.948 ms | 310.329 ms | 0 | 0 |
| binance_spot_trade | message_gap_ms | 42065 | 0.049 ms | 44.142 ms | 97.636 ms | 294.589 ms | 0 | 0 |
| binance_spot_trade | messages_per_second | 293 | 127.596 messages/s | 296.324 messages/s | 365.947 messages/s | 508.276 messages/s | 0 | 0 |
| binance_spot_trade | ping_rtt_ms | 29 | 227.212 ms | 322.109 ms | 322.169 ms | 322.190 ms | 0 | 0 |
| binance_spot_trade | publish_to_receive_ms | 42066 | 112.730 ms | 119.042 ms | 130.745 ms | 339.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_publish_ms | 42066 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade | trade_to_receive_ms | 42066 | 113.192 ms | 121.092 ms | 134.798 ms | 339.772 ms | 0 | 0 |
| binance_spot_trade | ws_connect_ms | 1 | 726.871 ms | 726.871 ms | 726.871 ms | 726.871 ms | 0 | 0 |
| binance_spot_trade | ws_first_message_ms | 1 | 790.893 ms | 790.893 ms | 790.893 ms | 790.893 ms | 0 | 0 |
| binance_spot_trade_443 | decode_ms | 42066 | 0.005 ms | 0.012 ms | 0.018 ms | 0.228 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_estimate_ms | 42066 | 131.423 ms | 145.370 ms | 158.437 ms | 376.385 ms | 0 | 0 |
| binance_spot_trade_443 | event_age_interval_p95_ms | 292 | 132.633 ms | 149.784 ms | 164.175 ms | 374.938 ms | 0 | 0 |
| binance_spot_trade_443 | message_gap_ms | 42065 | 0.043 ms | 44.138 ms | 97.566 ms | 294.152 ms | 0 | 0 |
| binance_spot_trade_443 | messages_per_second | 292 | 126.755 messages/s | 291.478 messages/s | 371.075 messages/s | 508.119 messages/s | 0 | 0 |
| binance_spot_trade_443 | ping_rtt_ms | 29 | 226.345 ms | 322.403 ms | 325.098 ms | 325.927 ms | 0 | 0 |
| binance_spot_trade_443 | publish_to_receive_ms | 42066 | 113.186 ms | 121.116 ms | 133.719 ms | 360.368 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_publish_ms | 42066 | 0.000 ms | 1.000 ms | 7.000 ms | 41.000 ms | 0 | 0 |
| binance_spot_trade_443 | trade_to_receive_ms | 42066 | 113.609 ms | 123.446 ms | 137.748 ms | 361.368 ms | 0 | 0 |
| binance_spot_trade_443 | ws_connect_ms | 1 | 684.968 ms | 684.968 ms | 684.968 ms | 684.968 ms | 0 | 0 |
| binance_spot_trade_443 | ws_first_message_ms | 1 | 770.395 ms | 770.395 ms | 770.395 ms | 770.395 ms | 0 | 0 |
| binance_spot_trade_transport | dns_ms | 5 | 16.196 ms | 37.921 ms | 38.529 ms | 38.680 ms | 0 | 0 |
| binance_spot_trade_transport | tcp_ms | 5 | 222.472 ms | 262.023 ms | 267.822 ms | 269.271 ms | 0 | 0 |
| binance_spot_trade_transport | tls_ms | 5 | 233.949 ms | 251.499 ms | 252.702 ms | 253.003 ms | 0 | 0 |
| binance_spot_trade_transport | transport_total_ms | 5 | 491.499 ms | 518.041 ms | 523.291 ms | 524.604 ms | 0 | 0 |
| maker_shadow | evaluation_ms | 2767 | 0.046 ms | 0.068 ms | 0.081 ms | 0.149 ms | 0 | 0 |
| maker_shadow | receive_to_intent_ms | 34 | 0.103 ms | 0.138 ms | 0.226 ms | 0.268 ms | 0 | 0 |
| maker_shadow | trade_to_intent_ms | 34 | 112.481 ms | 113.932 ms | 118.048 ms | 119.973 ms | 0 | 0 |
| market_rollover | discovery_to_both_books_ms | 4 | 163.745 ms | 220.893 ms | 220.895 ms | 220.895 ms | 0 | 0 |
| polygon_rpc:polygon_public | chainlink_feed_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | dns_ms | 182 | 1.355 ms | 4.299 ms | 6.641 ms | 34.774 ms | 0 | 0 |
| polygon_rpc:polygon_public | eth_blockNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | eth_call_error | 0 | — | — | — | — | 61 | 0 |
| polygon_rpc:polygon_public | eth_chainId_error | 0 | — | — | — | — | 1 | 0 |
| polygon_rpc:polygon_public | eth_getBlockByNumber_error | 0 | — | — | — | — | 60 | 0 |
| polygon_rpc:polygon_public | http_response_ms | 182 | 55.960 ms | 59.407 ms | 63.161 ms | 65.619 ms | 0 | 0 |
| polygon_rpc:polygon_public | http_status | 0 | — | — | — | — | 182 | 0 |
| polygon_rpc:polygon_public | http_total_ms | 182 | 94.018 ms | 100.043 ms | 104.110 ms | 149.274 ms | 0 | 0 |
| polygon_rpc:polygon_public | tcp_ms | 182 | 7.027 ms | 7.195 ms | 7.381 ms | 7.660 ms | 0 | 0 |
| polygon_rpc:polygon_public | tls_ms | 182 | 20.821 ms | 23.178 ms | 27.971 ms | 39.620 ms | 0 | 0 |
| polymarket_book_cold | body_ms | 1 | 51.849 ms | 51.849 ms | 51.849 ms | 51.849 ms | 0 | 0 |
| polymarket_book_cold | headers_ms | 1 | 51.750 ms | 51.750 ms | 51.750 ms | 51.750 ms | 0 | 0 |
| polymarket_book_warm | body_ms | 59 | 31.186 ms | 44.675 ms | 67.166 ms | 96.642 ms | 0 | 0 |
| polymarket_book_warm | headers_ms | 59 | 31.104 ms | 44.618 ms | 67.114 ms | 96.575 ms | 0 | 0 |
| polymarket_clob | dns_ms | 120 | 1.916 ms | 11.433 ms | 13.399 ms | 13.516 ms | 0 | 0 |
| polymarket_clob | http_response_ms | 120 | 58.315 ms | 64.269 ms | 67.641 ms | 72.684 ms | 0 | 0 |
| polymarket_clob | http_status | 120 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_clob | http_total_ms | 120 | 104.021 ms | 115.163 ms | 123.688 ms | 128.895 ms | 0 | 0 |
| polymarket_clob | server_clock_offset_estimate_ms | 60 | -563.345 ms | -547.225 ms | -541.657 ms | -541.528 ms | 0 | 0 |
| polymarket_clob | tcp_ms | 120 | 1.595 ms | 14.195 ms | 16.688 ms | 17.412 ms | 0 | 0 |
| polymarket_clob | tls_ms | 120 | 23.799 ms | 37.629 ms | 46.486 ms | 48.078 ms | 0 | 0 |
| polymarket_gamma | active_btc_markets | 61 | 2.000 markets | 2.000 markets | 2.000 markets | 2.000 markets | 0 | 0 |
| polymarket_gamma | dns_ms | 122 | 2.294 ms | 4.937 ms | 10.199 ms | 11.569 ms | 0 | 0 |
| polymarket_gamma | http_response_ms | 122 | 4.475 ms | 9.042 ms | 14.058 ms | 16.910 ms | 0 | 0 |
| polymarket_gamma | http_status | 122 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_gamma | http_total_ms | 122 | 47.751 ms | 58.125 ms | 62.417 ms | 65.699 ms | 0 | 0 |
| polymarket_gamma | tcp_ms | 122 | 0.878 ms | 5.433 ms | 9.964 ms | 21.776 ms | 0 | 0 |
| polymarket_gamma | tls_ms | 122 | 21.560 ms | 37.109 ms | 38.254 ms | 42.708 ms | 0 | 0 |
| polymarket_geoblock | dns_ms | 1 | 3.561 ms | 3.561 ms | 3.561 ms | 3.561 ms | 0 | 0 |
| polymarket_geoblock | http_response_ms | 1 | 240.723 ms | 240.723 ms | 240.723 ms | 240.723 ms | 0 | 0 |
| polymarket_geoblock | http_status | 1 | 200.000 status | 200.000 status | 200.000 status | 200.000 status | 0 | 0 |
| polymarket_geoblock | http_total_ms | 1 | 271.102 ms | 271.102 ms | 271.102 ms | 271.102 ms | 0 | 0 |
| polymarket_geoblock | region_allowed | 1 | 1.000 boolean | 1.000 boolean | 1.000 boolean | 1.000 boolean | 0 | 0 |
| polymarket_geoblock | tcp_ms | 1 | 1.073 ms | 1.073 ms | 1.073 ms | 1.073 ms | 0 | 0 |
| polymarket_geoblock | tls_ms | 1 | 16.503 ms | 16.503 ms | 16.503 ms | 16.503 ms | 0 | 0 |
| polymarket_market_ws | book_age_ms | 5665 | 20.138 ms | 166.581 ms | 952.339 ms | 1504.495 ms | 0 | 0 |
| polymarket_market_ws | book_apply_ms | 5665 | 0.027 ms | 0.036 ms | 0.048 ms | 0.082 ms | 0 | 0 |
| polymarket_market_ws | decode_ms | 182926 | 0.013 ms | 0.031 ms | 0.083 ms | 0.553 ms | 0 | 0 |
| polymarket_market_ws | event_age_estimate_ms | 182926 | 16.812 ms | 215.102 ms | 1334.230 ms | 1542.079 ms | 0 | 0 |
| polymarket_market_ws | event_age_interval_p95_ms | 292 | 35.876 ms | 164.547 ms | 861.485 ms | 1512.254 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_age_ms | 2833 | 12.051 ms | 167.815 ms | 939.516 ms | 1508.630 ms | 0 | 0 |
| polymarket_market_ws | last_trade_price_apply_ms | 2833 | 0.010 ms | 0.016 ms | 0.021 ms | 0.044 ms | 0 | 0 |
| polymarket_market_ws | message_gap_ms | 182925 | 0.236 ms | 7.615 ms | 16.980 ms | 2253.609 ms | 0 | 0 |
| polymarket_market_ws | messages_per_second | 294 | 496.529 messages/s | 1443.654 messages/s | 2164.556 messages/s | 2736.024 messages/s | 0 | 0 |
| polymarket_market_ws | ping_rtt_ms | 29 | 19.064 ms | 27.992 ms | 38.272 ms | 40.522 ms | 0 | 0 |
| polymarket_market_ws | price_change_age_ms | 174434 | 16.818 ms | 219.628 ms | 1341.981 ms | 1542.079 ms | 0 | 0 |
| polymarket_market_ws | price_change_apply_ms | 174434 | 0.009 ms | 0.019 ms | 0.023 ms | 1.531 ms | 0 | 0 |
| polymarket_market_ws | ws_connect_ms | 1 | 154.525 ms | 154.525 ms | 154.525 ms | 154.525 ms | 0 | 0 |
| polymarket_market_ws | ws_first_message_ms | 1 | 193.175 ms | 193.175 ms | 193.175 ms | 193.175 ms | 0 | 0 |
| polymarket_market_ws_transport | dns_ms | 5 | 27.394 ms | 53.075 ms | 53.882 ms | 54.084 ms | 0 | 0 |
| polymarket_market_ws_transport | tcp_ms | 5 | 0.994 ms | 3.183 ms | 3.598 ms | 3.702 ms | 0 | 0 |
| polymarket_market_ws_transport | tls_ms | 5 | 12.764 ms | 49.112 ms | 56.245 ms | 58.029 ms | 0 | 0 |
| polymarket_market_ws_transport | transport_total_ms | 5 | 63.605 ms | 71.280 ms | 71.941 ms | 72.107 ms | 0 | 0 |
| polymarket_user_ws | subscription_skipped | 0 | — | — | — | — | 1 | 0 |
| system_clock | root_dispersion_ms | 5 | 0.320 ms | 0.373 ms | 0.379 ms | 0.380 ms | 0 | 0 |
| system_clock | system_offset_ms | 5 | 0.007 ms | 0.015 ms | 0.016 ms | 0.016 ms | 0 | 0 |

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
