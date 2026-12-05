# 跨地区交易所与 Polymarket 延迟

AWS t4g.small，采集时间为 2026-12-04 UTC。各列均为 P50 / P95 / P99，单位 ms。

| 节点 | Coinbase WS RTT | Coinbase 成交年龄 | Kraken WS RTT | Kraken 成交年龄 |
|---|---:|---:|---:|---:|
| Tokyo | 178.0 / 216.4 / 265.4 | 93.9 / 243.9 / 321.6 | 285.2 / 502.5 / 680.4 | 179.4 / 450.5 / 765.4 |
| Virginia | 6.6 / 41.4 / 44.8 | 42.8 / 200.7 / 675.7 | 106.3 / 173.9 / 252.7 | 77.7 / 169.3 / 230.9 |
| Dublin | 96.2 / 110.3 / 120.7 | 60.8 / 170.3 / 234.9 | 31.8 / 82.9 / 113.9 | 39.3 / 104.1 / 152.4 |
| London | 88.2 / 116.6 / 156.3 | 59.5 / 163.8 / 209.7 | 20.1 / 62.4 / 92.3 | 27.2 / 76.6 / 108.2 |
| Paris | 85.4 / 101.9 / 147.8 | 63.2 / 177.4 / 263.9 | 34.4 / 118.6 / 197.5 | 43.9 / 171.3 / 217.4 |
| Frankfurt | 96.2 / 124.9 / 134.0 | 67.5 / 200.4 / 260.1 | 45.0 / 142.7 / 194.1 | 60.3 / 249.3 / 359.5 |
| Zurich | 90.2 / 106.8 / 115.6 | 58.5 / 167.6 / 219.8 | 39.1 / 83.5 / 98.5 | 43.7 / 126.1 / 161.0 |
| Madrid | 87.4 / 116.2 / 377.4 | 55.2 / 195.4 / 550.9 | 62.4 / 147.6 / 246.5 | 56.3 / 169.1 / 312.7 |
| Stockholm | 114.3 / 139.2 / 224.9 | 70.1 / 211.2 / 300.4 | 49.0 / 153.5 / 238.4 | 54.0 / 168.6 / 311.3 |
| Amsterdam | — | — | — | — |

## 同笔成交到达

- coinbase，61,499 笔九地共同成交，各节点相对单笔最快节点的到达差中位数为 Tokyo 69.4 ms、Virginia 0.0 ms、Dublin 34.2 ms、London 31.4 ms、Paris 35.6 ms、Frankfurt 42.7 ms、Zurich 31.4 ms、Madrid 28.6 ms、Stockholm 44.5 ms。
- kraken，3,338 笔九地共同成交，各节点相对单笔最快节点的到达差中位数为 Tokyo 152.6 ms、Virginia 51.6 ms、Dublin 13.4 ms、London 0.0 ms、Paris 16.1 ms、Frankfurt 35.0 ms、Zurich 18.1 ms、Madrid 30.1 ms、Stockholm 28.5 ms。

## 其他行情与 Polymarket

| 节点 | Binance 9443 | Bitstamp | Deribit | PM 盘口增量 | PM warm GET | 地区接口 |
|---|---:|---:|---:|---:|---:|---|
| Tokyo | 2.7 / 10.3 / 22.7 | 141.8 / 198.6 / 276.5 | 302.6 / 442.3 / 453.6 | 126.6 / 3350.7 / 7775.9 | 238.9 / 264.2 / 309.7 | blocked JP |
| Virginia | — | 70.7 / 115.2 / 192.5 | 211.2 / 366.1 / 379.1 | 55.1 / 2693.9 / 3614.5 | 101.3 / 113.5 / 127.5 | blocked US |
| Dublin | 105.1 / 113.7 / 130.8 | 33.7 / 79.0 / 167.3 | 172.3 / 332.5 / 342.6 | 13.7 / 49.2 / 90.6 | 27.3 / 44.8 / 50.2 | blocked IE |
| London | 107.3 / 115.3 / 128.7 | 30.3 / 66.7 / 147.3 | 170.3 / 329.5 / 340.4 | 6.8 / 80.7 / 197.9 | 20.1 / 34.1 / 41.2 | blocked GB |
| Paris | 114.0 / 122.9 / 139.2 | 27.7 / 67.0 / 148.5 | 182.6 / 330.7 / 342.6 | 13.4 / 42.7 / 81.7 | 25.9 / 33.4 / 59.9 | blocked FR |
| Frankfurt | 129.5 / 138.4 / 151.0 | 22.5 / 68.5 / 138.7 | 183.0 / 338.9 / 352.4 | 15.1 / 66.9 / 212.4 | 31.2 / 42.2 / 46.6 | blocked DE |
| Zurich | 113.2 / 121.1 / 134.8 | 29.8 / 74.5 / 151.3 | 194.5 / 341.8 / 353.8 | 16.8 / 219.6 / 1342.0 | 31.2 / 44.7 / 67.2 | allowed CH |
| Madrid | 115.8 / 124.0 / 137.9 | 32.3 / 69.9 / 139.1 | 195.6 / 344.5 / 357.0 | 25.6 / 422.4 / 802.1 | 50.8 / 61.1 / 68.8 | allowed ES |
| Stockholm | 125.4 / 133.3 / 145.9 | 34.4 / 76.1 / 165.8 | 180.3 / 334.8 / 349.0 | 28.9 / 1181.4 / 3098.4 | 43.2 / 53.7 / 57.5 | allowed SE |
| Amsterdam | — | — | — | — | — | 未测 |

`reference` 最早采集开始于 2026-12-04T23:23:00+00:00。

`venues` 最早采集开始于 2026-12-04T23:28:00+00:00。

## 交易资格与其他测量

- Zurich、Madrid、Stockholm 的测试出口通过地区接口检查，生产接单资格待验证。Polymarket 官方把德国、法国、英国及美国列为网页端和 API 均仅可平仓。
- Dublin 和 Tokyo 的出口返回 blocked。官方把爱尔兰、日本和荷兰列为仅网页端受限。Dublin 和 Tokyo 的生产 API 资格仍需核实。AWS 的可用区域和 Local Zone 中未找到 Amsterdam，本轮无当地实测。
- 账户只读预检在本机返回 HTTP 401。生产发单 HTTP、User WS 挂单确认、撤单 HTTP 与 User WS 撤单确认均未取得测量值。真实限价单可在入簿后成交。零成交风险的订单生命周期测试需要 NEX 沙盒的独立签名者和测试凭证。
- WS RTT 使用协议 Ping/Pong。公开成交年龄使用消息内交易所时间到应用接收时刻，含源端批处理、路由和应用接收。Coinbase / Kraken / Bitstamp 使用 BTC/USD 现货，Binance 使用 BTCUSDT 现货，Deribit 使用 BTC 永续 100ms 公共流。
- Polymarket warm GET 计完整读簿响应，盘口延迟计增量时间戳至本机接收。表内 Binance 只列 9443，443 与备用入口在各节点 summary.json。
- 各节点各采 5 分钟。就绪速度不同可能使个别节点晚于统一开始时间。同笔成交仅在各节点都有采样时计入。

[Coinbase／Kraken 指标](reference.csv) · [其他行情指标](venues.csv) · [同笔成交](matched_trades.csv) · [AWS 运行及回收记录](aws_run.json) · [参考行情采集源码](reference-source.tar.gz) · [其他行情采集源码](venue-source.tar.gz)

[东京转发、Zurich 参考行情和 Chainlink 对照](../20261204T230000Z-extended/REPORT.md)

[Polymarket 地区规则](https://docs.polymarket.com/api-reference/geoblock) · [NEX 沙盒](https://docs.polymarket.com/nex/start-trading) · [AWS Local Zones](https://docs.aws.amazon.com/local-zones/latest/ug/available-local-zones.html)
