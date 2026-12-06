# Polymarket 网络基准测试

![自动测试](https://github.com/yaoqih/polymarket-network-benchmark/actions/workflows/tests.yml/badge.svg)

在云主机上测量 Polymarket、Binance、Coinbase、Kraken、Polygon 等服务的行情到达时间、网络往返、接口响应、断线和超时。本项目包含可复跑的 Python 只读工具、AWS 多地区运行器，以及 2026 年 12 月 4 日的行情测试和 12 月 6 日的生产订单测试。

12 月 6 日，都柏林和苏黎世的生产 CLOB 均接受了测试挂单，两笔订单随后成功撤销，成交量均为零。都柏林的 `/api/geoblock` 在同一次测试中返回 `blocked`，生产 API 仍接受了开仓单。

## 实测结果

### 都柏林与苏黎世生产挂单和撤单

2026 年 12 月 6 日，两地各使用一台 AWS `t4g.small`（Amazon Linux 2023 ARM64）。公开行情并行采集约五分钟。随后两地对同一 BTC 15 分钟市场各提交一笔 post-only GTD 限价买单，买入 Up 5 份，限价 0.01 pUSD，每笔名义金额 0.05 pUSD。下单返回 `live` 后立即撤单，最终均为 `CANCELED`。

| 指标（ms） | 都柏林 `eu-west-1` | 苏黎世 `eu-central-2` |
|---|---:|---:|
| 下单 HTTP 完整响应 | 88.67 | 105.58 |
| 下单发出 → User WS 挂单回报 | 72.82 | 103.76 |
| 撤单 HTTP 完整响应 | 32.87 | 56.64 |
| 撤单发出 → User WS 撤单回报 | 30.43 | 53.58 |
| 下单发出 → User WS 撤单回报 | 119.33 | 159.39 |
| 保持连接的读簿响应 P50 / P95 / P99 | 24.46 / 38.37 / 45.21 | 29.12 / 43.16 / 48.47 |
| 行情 WS 往返 P50 / P95 / P99 | 12.74 / 16.38 / 19.13 | 19.91 / 20.94 / 21.04 |
| Polymarket 盘口消息年龄 P50 / P95 / P99 | 19.68 / 49.57 / 191.22 | 23.68 / 73.02 / 142.57 |

实单每地一笔，订单请求复用 HTTPS 连接，本轮无成交与结算延迟样本。苏黎世地区检查返回 `allowed`。都柏林的实测结果符合 Polymarket 将爱尔兰列为前端仅可平仓、API 可开仓的说明。 [两地完整报告与数据](published_results/20261206T1528Z-dublin-zurich-trading/REPORT.md) · [Polymarket 地区规则](https://docs.polymarket.com/api-reference/geoblock)

### 九地行情与 Polymarket

2026 年 12 月 4 日使用 AWS `t4g.small` 进行短时并行采集。以下各列按 **P50 / P95 / P99** 排列，单位为毫秒。行情年龄是远端消息时间到本机应用收到消息的估计值，CLOB 读簿是已建立连接后的完整 HTTP 响应时间。

| AWS 地区 | 地区接口 | Binance 成交年龄 | Polymarket 盘口年龄 | Polymarket 读簿 |
|---|---|---:|---:|---:|
| 东京 | 受限 JP | 2.7 / 10.3 / 22.7 | 126.6 / 3,350.7 / 7,775.9 | 238.9 / 264.2 / 309.7 |
| 弗吉尼亚 | 受限 US | 无样本 | 55.1 / 2,693.9 / 3,614.5 | 101.3 / 113.5 / 127.5 |
| 都柏林 | 受限 IE | 105.1 / 113.7 / 130.8 | 13.7 / 49.2 / 90.6 | 27.3 / 44.8 / 50.2 |
| 伦敦 | 受限 GB | 107.3 / 115.3 / 128.7 | 6.8 / 80.7 / 197.9 | 20.1 / 34.1 / 41.2 |
| 巴黎 | 受限 FR | 114.0 / 122.9 / 139.2 | 13.4 / 42.7 / 81.7 | 25.9 / 33.4 / 59.9 |
| 法兰克福 | 受限 DE | 129.5 / 138.4 / 151.0 | 15.1 / 66.9 / 212.4 | 31.2 / 42.2 / 46.6 |
| 苏黎世 | 允许 CH | 113.2 / 121.1 / 134.8 | 16.8 / 219.6 / 1,342.0 | 31.2 / 44.7 / 67.2 |
| 马德里 | 允许 ES | 115.8 / 124.0 / 137.9 | 25.6 / 422.4 / 802.1 | 50.8 / 61.1 / 68.8 |
| 斯德哥尔摩 | 允许 SE | 125.4 / 133.3 / 145.9 | 28.9 / 1,181.4 / 3,098.4 | 43.2 / 53.7 / 57.5 |

本轮没有阿姆斯特丹实例。地区接口的“允许”只表示该次出口 IP 检查未被拦截，不等于账户认证或真实订单已获准。低 P50 也不代表 P95、P99 稳定，尤其要留意盘口消息年龄的长尾。

### Coinbase 与 Kraken

Coinbase、Kraken 的 WebSocket 测试在另一个相邻的五分钟窗口采集，不与上表的 Polymarket/Binance 测试严格同步。以下列出中位数；九地完整的 P50、P95、P99 和样本量见[地区指标表](published_results/20261204T232300Z-venues/reference.csv)。

| AWS 地区 | Coinbase 往返 | Coinbase 成交年龄 | Kraken 往返 | Kraken 成交年龄 |
|---|---:|---:|---:|---:|
| 东京 | 178.0 | 93.9 | 285.2 | 179.4 |
| 弗吉尼亚 | 6.6 | 42.8 | 106.3 | 77.7 |
| 都柏林 | 96.2 | 60.8 | 31.8 | 39.3 |
| 伦敦 | 88.2 | 59.5 | 20.1 | 27.2 |
| 巴黎 | 85.4 | 63.2 | 34.4 | 43.9 |
| 法兰克福 | 96.2 | 67.5 | 45.0 | 60.3 |
| 苏黎世 | 90.2 | 58.5 | 39.1 | 43.7 |
| 马德里 | 87.4 | 55.2 | 62.4 | 56.3 |
| 斯德哥尔摩 | 114.3 | 70.1 | 49.0 | 54.0 |

上表单位均为毫秒。Coinbase 往返 P50 最低的是弗吉尼亚，Kraken 往返与成交年龄 P50 最低的是伦敦。两地的 Polymarket 地区接口均返回受限。交易所延迟不能单独决定策略部署地点。

### 苏黎世的 Polymarket P90

30 分钟测试的结构化指标保留了 P90，但没有保存 P75。P75 无法由已有分位数准确推算。

| 指标 | 样本数 | P50 | P90 |
|---|---:|---:|---:|
| CLOB 读簿完整响应 | 359 | 31.53 ms | 39.26 ms |
| 行情 WebSocket 盘口更新年龄 | 26,576 | 17.17 ms | 38.93 ms |
| 行情 WebSocket 事件时间年龄 | 1,343,368 | 13.94 ms | 32.97 ms |
| 行情 WebSocket Ping/Pong 往返 | 179 | 20.83 ms | 21.93 ms |

较长测试的逐节点报告、配置和结构化分位数见[苏黎世结果目录](published_results/20261204T211500Z/zurich-t4g-small)。

### 四地做市影子计时

2026 年 12 月 4 日另对都柏林、马德里、斯德哥尔摩和苏黎世进行了约 30 分钟的并行观测。下面的数值仍为 P50 / P95 / P99，不能视为策略实盘表现。

| 节点 | 地区接口 | CLOB 读簿 | 盘口消息年龄 | 行情 WebSocket 往返 | Binance 成交年龄 | 行情到本地意图 |
|---|---|---:|---:|---:|---:|---:|
| 都柏林 | 受限 IE | 27.97 / 41.90 / 52.60 | 10.41 / 40.94 / 155.26 | 11.64 / 14.81 / 17.63 | 103.74 / 117.53 / 144.26 | 102.13 / 105.83 / 110.54 |
| 马德里 | 允许 ES | 50.71 / 65.29 / 102.48 | 21.89 / 309.42 / 968.97 | 30.93 / 45.59 / 446.12 | 119.20 / 132.05 / 159.58 | 117.92 / 121.18 / 125.62 |
| 斯德哥尔摩 | 允许 SE | 43.12 / 52.65 / 67.48 | 27.79 / 687.36 / 1,463.93 | 35.58 / 418.25 / 678.02 | 128.04 / 149.88 / 204.98 | 125.91 / 143.57 / 145.81 |
| 苏黎世 | 允许 CH | 31.53 / 41.52 / 50.09 | 13.88 / 52.22 / 223.29 | 20.83 / 22.51 / 33.37 | 121.00 / 136.38 / 180.06 | 120.63 / 122.79 / 127.93 |

每地生成约 2,300 个本地影子意图。源成交到意图耗时超过 100 ms 的比例为 100%，超过 250 ms 的比例为 0–0.04%。这项影子负载只复用公开盘口和简化的本地报价触发规则，没有接入 V3 策略回放，也没有实际下单、排队、撤单或成交。

### 东京转发到苏黎世与数据缺口

对 13,158 笔三条路径都收到的 Binance 成交进行配对后，东京到苏黎世的 VPC 对等连接转发相对公网转发，中位数快 0.60 ms，单跳 P99 改善约 3.34 ms。相对苏黎世直接连接 Binance，对等连接路径的成交年龄 P99 快约 9.67 ms，但中位数慢 0.60 ms。此次未测试 AWS Global Accelerator。

12 月 4 日的扩展测试连接旧 RTDS 主题 6 分钟，期间未收到可用的 Chainlink 60 秒 TWAP 更新。该轮生产 CLOB 下单、撤单和 User WebSocket 委托回报均未测量。所有地区、交易所和转发数据均附有逐节点文件及配对明细。

### 结果文件

- [都柏林与苏黎世订单生命周期](published_results/20261206T1528Z-dublin-zurich-trading/order-lifecycle.json)，含逐笔下单、撤单、WebSocket 回报和最终订单状态。
- [九地综合报告](published_results/20261204T232300Z-venues/REPORT.md)：含地区状态、Polymarket、Binance、Coinbase、Kraken、Bitstamp 和 Deribit 对照。
- [Coinbase 与 Kraken 指标](published_results/20261204T232300Z-venues/reference.csv)：九地往返、成交年龄和样本量。
- [其他交易所与 Polymarket 指标](published_results/20261204T232300Z-venues/venues.csv)：各节点分位数表。
- [跨地区同笔成交](published_results/20261204T232300Z-venues/matched_trades.csv)：按交易编号配对的到达时刻。
- [东京转发与 Chainlink 诊断](published_results/20261204T230000Z-extended/REPORT.md)：含 VPC 对等连接和直连对照。
- [四地做市影子计时报告](published_results/20261204T211500Z/REPORT.md)：含逐节点结果及苏黎世 P90。
- [首轮五地报告](published_results/20261204T190216Z/REPORT.md)：含首轮跨地区读簿和行情基线。

## 能测什么

| 服务 | 测量内容 |
|---|---|
| Polymarket CLOB | `/time`、`/book`、完整响应时间、DNS、TCP、TLS 和服务端时钟差估计 |
| Polymarket 行情 WebSocket | 建连、首条消息、盘口和事件年龄、消息间隔、Ping/Pong、断线与重连 |
| Polymarket 用户 WebSocket | 配置凭证后测试连接和只读订阅，不发送委托 |
| Binance 现货 | BTCUSDT 逐笔、最优盘口、备用域名、事件年龄和传输分项 |
| Coinbase、Kraken、Bitstamp、Deribit | 公开逐笔成交时间、消息到达、Ping/Pong 和同笔跨节点比较 |
| Polygon | 区块高度、最新区块时间、Chainlink BTC/USD 聚合器更新时间 |
| Gamma | BTC 5 分钟及 15 分钟市场发现和 token ID |
| Polymarket 地区接口 | 定时读取 `/api/geoblock`，记录地区状态但不保存出口公网 IP |

仓库的基准命令执行只读测量。12 月 6 日的挂单与撤单由临时脚本单独执行，相关延迟从生产 CLOB HTTP 响应和 User WebSocket 回报取得。

## 安装与运行

需要 Python 3.10 或更新版本。安装项目及依赖：

```bash
python -m pip install -e .
```

运行短测或长期采集：

```bash
python -m network_benchmark --hours 1 --node-label my-node
```

也可以通过安装的命令行入口运行：

```bash
polymarket-network-benchmark --hours 24 --node-label my-node
```

默认每 5 秒探测 REST 和 Polygon RPC，每分钟发现 BTC 市场。行情 WebSocket 在采集期间保持连接，断线后退避重连。启动时检查一次地区状态，此后每 5 分钟检查一次。按 Ctrl+C 或发送 SIGTERM 会收尾并保存已采集结果。

运行结果默认写入 `benchmark_results/<UTC时间>-<节点名>/`：

| 文件 | 内容 |
|---|---|
| `report.md` | 延迟、失败和地区检查的可读摘要 |
| `summary.json` | 全部指标、分位数、样本数和测量口径 |
| `samples.jsonl` | HTTP/RPC 探测、连接分项及逐秒 WebSocket 汇总 |
| `config.json` | 脱敏运行参数和 RPC 主机名 |

## 可选配置

程序会从项目根目录或当前工作目录读取 `.env`，已有环境变量优先。先复制示例文件并在本机填写凭证：

```bash
cp .env.example .env
```

`.env` 已加入忽略列表，不要把真实凭证提交到 Git。私有 User WebSocket 和只读账户预检使用以下变量：

```dotenv
POLYMARKET_API_KEY=
POLYMARKET_API_SECRET=
POLYMARKET_API_PASSPHRASE=
POLYMARKET_SIGNER_ADDRESS=
```

用 `--public` 可强制只运行公开行情探测。Gamma 不可用时，可以手动提供 token ID：

```bash
export POLYMARKET_TOKEN_IDS='UP_TOKEN_ID,DOWN_TOKEN_ID'
python -m network_benchmark --hours 1 --node-label my-node
```

对比不同 Polygon RPC 服务时，将 HTTPS 地址放在环境变量中，以免凭证出现在命令历史和输出文件：

```bash
export POLYGON_RPC_URLS='alchemy=https://YOUR_RPC_URL,quicknode=https://YOUR_RPC_URL'
python -m network_benchmark --hours 1 --node-label my-node
```

## 多地区 AWS 测试

需要 AWS CLI、有效的 AWS 身份，以及目标区域中的 EC2、SSM 参数、S3 和 IAM 权限。默认运行都柏林、马德里、苏黎世和斯德哥尔摩，可通过区域列表选择不同节点。单次时长最多 30 分钟，实例和临时资源会在结束后清理。

```bash
python -m network_benchmark.aws_runner --minutes 10
```

可指定区域，例如：

```bash
python -m network_benchmark.aws_runner --minutes 10 \
  --regions eu-central-1 eu-west-3 eu-west-1 us-east-1 ap-northeast-1
```

结果保存在 `aws_benchmark_results/<UTC时间>/`，包含地区结果、对照表和资源清理记录。AWS 实例、磁盘、S3、流量及临时配置可能产生费用。

分别在各节点运行基准后，可将结果目录复制到同一台机器并排名：

```bash
python -m network_benchmark compare \
  benchmark_results/run-a \
  benchmark_results/run-b \
  --output benchmark_comparison
```

扩展行情采集入口可用于参考交易所和东京至苏黎世的转发测试，选项由命令帮助列出：

```bash
python -m network_benchmark.extended --help
```

## 指标解释与边界

- WebSocket Ping/Pong 是网络往返时间；事件年龄是消息时间戳到本机接收的估计值，两者含义不同。
- 事件年龄受云主机时钟、交易所时间戳精度、源端批次和路由影响。运行前应启用 NTP，并保留负时间差以便排查时钟偏差。
- 指标对每类最多保留 100,000 个蓄水样本计算分位数。报告同时给出总样本数和分位数实际使用的样本数。
- Polygon 的最新区块及 Chainlink 更新时间不代表交易广播或打包确认时间，也不等价于 Polymarket 结算采用的 60 秒 TWAP。
- 本轮 AWS 结果是历史时段的短测。跨节点同笔成交比较只包含共同收到的样本，不应将其解释为长期服务水平承诺。
- 12 月 6 日的订单测试覆盖生产挂单、撤单及其回报，每地一笔，成交和链上结算仍无样本。

## 开发与测试

本地运行单元测试和命令行检查：

```bash
python -m unittest discover -s tests -v
python -m network_benchmark --help
```

每次推送和合并请求会通过 GitHub Actions 在 Python 3.10、3.11 和 3.12 上运行上述检查。提交代码和测试前，请阅读[贡献指南](CONTRIBUTING.md)。
