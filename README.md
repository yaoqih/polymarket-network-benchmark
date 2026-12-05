# Polymarket 网络 Benchmark

这个工具在运行策略的 VPS 上同时测量 Polymarket、Binance 和 Polygon 的只读网络链路。它支持长时间运行、P50/P90/P95/P99 汇总、超时和断线统计，以及多个 VPS 结果排名。

## Published Results

The completed 2026-12-04 multi-region benchmark reports and selected detailed
samples are in [published_results](published_results/README.md). The reports
separate feed arrival, WebSocket RTT, warm CLOB reads, and same-trade comparisons.
No production orders were submitted.

工具不会提交或签名订单，也不会撤单或广播链上交易。CLOB 的 GET 响应时间只能作为订单 API 网络路径的参考，不能代替真实下单、接单或撤单回报延迟。

## 快速开始

使用 Python 3.10 或更新版本。

```bash
python -m pip install -r requirements.txt
python -m network_benchmark --hours 24 --node-label sg-vps-1
```

默认每 5 秒探测 CLOB 时间接口、可用 BTC 盘口和 Polygon RPC。Gamma 每分钟发现当前 BTC 5 分钟及 15 分钟市场。行情 WebSocket 会在整个运行期间保持连接，并在断线后退避重连。
启动时会先打印一次当前机器的地区资格，运行中每 5 分钟刷新，最终结果也写入报告。

程序会读取项目目录或当前工作目录中的 `.env`。终端已有环境变量优先于 `.env`。

运行结束后会在 `benchmark_results/<UTC 时间>-<节点名>/` 保存：

| 文件 | 内容 |
|---|---|
| `report.md` | 易读的延迟和失败统计 |
| `summary.json` | 完整结构化指标和测量口径 |
| `samples.jsonl` | HTTP/RPC 探测、连接分项和逐秒 WebSocket 汇总 |
| `config.json` | 已脱敏的运行参数和 RPC 主机名 |

按 Ctrl+C 或发送 SIGTERM 会结束连接并保存已采集结果。

## 服务和测量项

| 服务 | 测量项 |
|---|---|
| Polymarket CLOB | `/time`、当前 BTC token 的 `/book`、HTTP 总耗时、DNS、TCP、TLS、服务端时间差估计 |
| Polymarket Market WebSocket | 建连、首包、每秒消息量、可解析的事件时间年龄、DNS、TCP、TLS、断线和重连 |
| Polymarket User WebSocket | 使用账户 API 凭证连接并订阅 BTC 市场事件。不会请求签名或下单 |
| Binance Spot WebSocket | BTCUSDT 逐笔成交、bookTicker、备用逐笔域名、事件时间年龄和连接质量 |
| Polygon RPC | `eth_blockNumber`、最新区块时间、Chainlink BTC/USD 聚合器 `latestRoundData` 和更新时间年龄 |
| Gamma API | 活跃市场发现和 BTC 市场 token ID |
| 地区限制 | 每 5 分钟读取 Polymarket `/api/geoblock`，在报告显示最近一次地区资格结果 |

Polymarket 行情年龄使用本机接收时间减去远端事件时间，整数秒精度的 CLOB `/time` 单独记录。Binance 行情在 `/api/v3/time` 可用时用往返中点估算时钟偏差。运行前应让 VPS 系统时钟保持 NTP 同步，负年龄保留在结果里。

Polygon 默认使用公共 RPC `polygon-rpc.com`。对比 Alchemy、QuickNode 或 Infura 时，将各服务商的 HTTPS RPC URL 放入环境变量，避免 API key 出现在命令历史和输出中：

```bash
export POLYGON_RPC_URLS='alchemy=https://YOUR_ALCHEMY_POLYGON_URL,quicknode=https://YOUR_QUICKNODE_POLYGON_URL'
python -m network_benchmark --hours 24 --node-label sg-vps-1
```

如需启用私有 User WebSocket，在 `.env` 中设置 Polymarket API 凭证，或通过终端环境变量设置。凭证不会写入结果文件：

```bash
export POLYMARKET_API_KEY='...'
export POLYMARKET_API_SECRET='...'
export POLYMARKET_API_PASSPHRASE='...'
python -m network_benchmark --hours 24 --node-label sg-vps-1
```

地区检查报告 `允许`、`受限` 或 `未知`，并保留国家和地区代码。工具不保存 geoblock 响应中的公网 IP。地区资格结果反映检查时 Polymarket 接口返回的限制状态，账户权限和订单接受状态仍需单独确认。

Gamma 会自动发现 BTC 5 分钟和 15 分钟市场。若市场发现 API 暂时不可用，可通过 token ID 环境变量提供订阅对象：

```bash
export POLYMARKET_TOKEN_IDS='UP_TOKEN_ID,DOWN_TOKEN_ID'
python -m network_benchmark --hours 24 --node-label sg-vps-1
```

也可以增加一个或多个显式 RPC 地址：

```bash
python -m network_benchmark --hours 24 \
  --rpc-url 'alchemy=https://YOUR_ALCHEMY_POLYGON_URL' \
  --rpc-url 'quicknode=https://YOUR_QUICKNODE_POLYGON_URL' \
  --node-label sg-vps-1
```

命令行参数适合无密钥的测试地址。含 API key 的 URL 建议放在 `POLYGON_RPC_URLS` 环境变量中。结果只记录 RPC 标签和主机名。

## 比较多个 VPS

使用已登录的 AWS CLI，默认在 Dublin、Madrid、Zurich 和 Stockholm 各启动一台 `t4g.small`。通过 `--regions` 可以指定其他内置节点。

```bash
python -m network_benchmark.aws_runner --minutes 30
python -m network_benchmark.report aws_benchmark_results/<UTC时间>
```

各节点使用公开行情，凭证与项目的 `.env` 保留在本地。程序将结果下载到 `aws_benchmark_results/<UTC 时间>/`，清理实例、根盘、临时安全组、IAM 实例角色及私有 S3 桶。每次运行的资源和清理记录保存在 `aws_run.json`。启动准备和结果下载也计入 AWS 运行费用。需要 AWS CLI 身份具备对应的 EC2、SSM 公共 AMI 参数、S3 和 IAM 权限。

新版采集记录 warm/cold CLOB 响应、WebSocket Ping RTT、消息到达和解析、Binance 的成交时间与发布时间、双侧盘口就绪和独立 Maker 影子计时。指定 `--public` 可强制使用公开行情。要在本地读取账户 close-only 状态，使用 `--account-address` 或 `POLYMARKET_SIGNER_ADDRESS` 指定 API 凭证关联的签名者地址。报告只保存检查结果和耗时。

扩展探测可在欧洲节点读取 Coinbase、Kraken、Bitstamp、Deribit 与 Binance 公开逐笔。输出逐条记录交易所时间、接收时间和成交 ID。

```bash
python -m network_benchmark.extended --role zurich --seconds 360 --output observations.jsonl
```

`zurich` 模式也监听 TCP 38095，用于接收对应时窗内由 `tokyo` 模式转发的 Binance 样本。云上仅对东京测试实例的源地址开放该端口。东京进程通过 `--peer-public` 和 `--peer-private` 指向同一台接收端，同时发送相同成交 ID。只做地区和 CLOB GET 探测时使用 `--role region`。

每台 VPS 各运行一次，将生成目录复制到同一台机器，再按目录比较：

```bash
python -m network_benchmark compare \
  benchmark_results/20261205T000000Z-sg-vps-1 \
  benchmark_results/20261205T000000Z-tokyo-vps-1 \
  benchmark_results/20261205T000000Z-frankfurt-vps-1 \
  --output benchmark_comparison
```

排名比较 Binance 逐笔事件年龄、Polymarket 行情事件年龄和 CLOB GET 响应的 P95 与 P99，再加入 WebSocket 每百次连接的断线率，对七项名次取平均。缺少的指标按该批次最差名次计算。输出为 `vps_ranking.md` 和 `vps_ranking.csv`。排名用于筛选网络节点，CLOB GET 结果不代表真实订单的接受速度。

## 结果解释

- `http_total_ms` 包含单次新 HTTPS 连接的 DNS、TCP、TLS 和响应过程。各阶段也单独记录。
- WebSocket `ws_connect_ms` 包含 DNS、TCP、TLS 和 WebSocket 握手。`*_transport` 指标通过独立短连接测 DNS、TCP 和 TLS。
- `event_age_estimate_ms` 反映远端事件时间到本机接收时间的差值。Binance 校准还会受到网络路径不对称和轮询间隔影响。
- WebSocket 消息时间年龄在内存中逐条统计。`samples.jsonl` 保存逐秒消息量及该秒时间年龄 P95，避免 24 小时逐条写入造成过大的文件。指标分位数最多使用每类 100,000 个随机蓄水样本，`summary.json` 提供总样本数和分位数实际样本量。
- Polygon `latest_block_age_estimate_ms` 和 `chainlink_feed_age_estimate_ms` 反映节点所见链上更新时间。它们不能代表链上交易广播、打包确认，也不能精确复现 Polymarket 结算使用的 Chainlink 60 秒 TWAP。
- 当前工具不测真实下单 POST、撤单 POST、订单接受和成交回报。此类时延需要专门的沙盒或受控小额实盘流程，不能从只读 GET 推断。
