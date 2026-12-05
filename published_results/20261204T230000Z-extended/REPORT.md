# Zurich 参考行情与东京转发

采集窗口为 2026 年 12 月 4 日 23:00–23:06 UTC。各列为 P50 / P95 / P99，单位 ms。成交年龄从交易所消息内成交时刻计到本机应用接收。

| Zurich 直连 | 成交数 | 成交年龄 | 行情帧间隔 |
|---|---:|---:|---:|
| Binance BTCUSDT 9443 | 52,635 | 112.8 / 117.4 / 139.2 | 0.0 / 42.8 / 97.0 |
| Coinbase BTC/USD | 60,257 | 56.2 / 167.9 / 277.4 | 0.0 / 35.9 / 110.4 |
| Kraken BTC/USD | 3,957 | 51.5 / 172.5 / 236.6 | 113.6 / 715.3 / 1,225.6 |
| Bitstamp BTC/USD | 2,378 | 31.0 / 82.6 / 296.1 | 29.1 / 647.3 / 1,145.5 |
| Deribit BTC-PERPETUAL 100 ms | 6,159 | 203.9 / 355.2 / 546.7 | 332.8 / 994.3 / 2,116.4 |

Deribit 订阅使用公开域名，结果未验证 LD4 专线。各交易所的时间戳和推送批次不同。跨交易所的成交年龄可用于评估收到的信号有多新鲜，同一交易所用按成交 ID 匹配的样本比较节点。

## 东京到 Zurich

同一东京实例在收到 Binance 成交后，同步向 Zurich 的公网 IPv4 和 VPC Peering 私网地址写入相同记录。下表均使用三条路径共同收到的 13,158 个成交 ID。

| 路径 | Binance 成交到 Zurich 接收 | 东京发送到 Zurich 接收 |
|---|---:|---:|
| Zurich 直连 Binance 9443 | 112.8 / 117.5 / 139.2 | — |
| 东京接 Binance，经 EC2 公网转发 | 114.0 / 119.2 / 134.2 | 111.1 / 112.3 / 115.4 |
| 东京接 Binance，经 VPC Peering 转发 | 113.4 / 118.0 / 129.5 | 110.5 / 111.0 / 112.1 |

Peering 相比东京公网转发的单笔节省中位数为 0.60 ms，转发单跳 P99 下降约 3.34 ms。与 Zurich 直连比较，Peering 的成交年龄 P99 下降约 9.67 ms，中位数慢 0.60 ms，并在 334 / 13,158 笔共同样本中更早到达。公网组测的是两个 EC2 公网地址之间的实际连接。所有路径的应用读写时间包含在测量里，未部署 Global Accelerator。

## Chainlink 与发撤单

旧 RTDS 连接成功，6 分钟内订阅 `crypto_prices_twap_sixty` 收到 0 条可用 BTC/USD 更新，因此推送频率与延迟没有可估值样本。当前 PolyBolt 的 Chainlink TWAP 需要 Chainlink 凭证。Chainlink Data Streams 的 REST 文档列有 `/api/v1/reports/page` 等历史接口，该流的覆盖日期、留存及可查性未通过授权查询验证。 [PolyBolt](https://docs.polymarket.com/migrate/rtds-to-polybolt) · [Data Streams API](https://docs.chain.link/data-streams/reference/data-streams-api/interface-api)

CLOB 账户只读预检在本机返回 HTTP 401。生产 POST、DELETE 与 User WS 挂撤单确认四项均未测。0.01 限价买单入簿后仍有成交可能。NEX 沙盒使用独立签名者和测试凭证，当前缺少该环境凭证。 [NEX 沙盒](https://docs.polymarket.com/nex/start-trading)

[逐源指标](feeds.csv) · [CLOB 读簿](clob.csv) · [同笔转发明细](matched_relay.csv) · [结构化结果](measurement.json) · [九地延迟矩阵](../20261204T232300Z-venues/REPORT.md)
