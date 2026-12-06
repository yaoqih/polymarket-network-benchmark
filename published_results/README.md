# Polymarket BTC 网络测试结果

本目录保存 2026 年 12 月 4 日的 AWS 多地区只读测试，以及 12 月 6 日的都柏林与苏黎世生产挂单和撤单测试。

## 报告与明细

- [都柏林与苏黎世生产订单与行情延迟](20261206T1528Z-dublin-zurich-trading/REPORT.md)
- [两地订单生命周期明细](20261206T1528Z-dublin-zurich-trading/order-lifecycle.json)
- [九地交易所与 Polymarket 对照报告](20261204T232300Z-venues/REPORT.md)
- [Coinbase 与 Kraken 地区指标](20261204T232300Z-venues/reference.csv)
- [其他交易所和 Polymarket 指标](20261204T232300Z-venues/venues.csv)
- [Coinbase、Kraken 同笔成交跨地区记录](20261204T232300Z-venues/matched_trades.csv)
- [东京转发、Chainlink 和 CLOB 诊断](20261204T230000Z-extended/REPORT.md)
- [东京至苏黎世 VPC 对等连接同笔对照](20261204T230000Z-extended/matched_relay.csv)
- [都柏林、马德里、斯德哥尔摩和苏黎世的 30 分钟测试](20261204T211500Z/REPORT.md)
- [首轮五地测试](20261204T190216Z/REPORT.md)

各节点目录包含结构化指标、脱敏配置和单节点报告。逐条 WebSocket 原始采集和凭据没有公开。跨地区同笔成交表保留用于复核的时间戳和成交编号。

## 测量方法

测试实例使用 Amazon Linux 2023 ARM64 `t4g.small`。报告中明确区分 WebSocket Ping/Pong 往返时间、消息事件时间到应用收到的年龄、热连接 CLOB 读簿响应和同笔成交到达。跨节点对照只统计共同收到的成交。

扩展测试连接了旧版公开 RTDS 主题，但没有收到可用的 60 秒 Chainlink TWAP 帧。通过 PolyBolt 获取该 TWAP 需要 Chainlink 凭证。AWS 本地区域测试中没有可用的阿姆斯特丹实例，因此没有当地实测结果。

12 月 4 日只读报告记录了地区接口响应，账户只读预检返回 HTTP 401。12 月 6 日生产订单测试中，两地的挂单和撤单均成功，最终成交量为零。影子决策测量使用独立的行情负载和本地报价规则。

AWS 测试确认实例、EBS、网络、IAM 和临时 S3 资源已清理。公开运行摘要已去除账户、实例、VPC、安全组、公网地址和临时存储桶标识。
