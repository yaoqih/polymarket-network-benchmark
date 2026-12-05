# AWS Polymarket 网络短测

2026-12-04 19:03–19:10 UTC 使用五台 Amazon Linux 2023 ARM64 `t4g.small` 实例采集。每台运行约五分钟，五台的采集窗口重叠约四分钟。

| 节点 | Geoblock | CLOB GET P50 / P95 | Polymarket 行情年龄 P50 / P95 | Binance 逐笔年龄 P50 / P95 | 估算月费 |
|---|---|---:|---:|---:|---:|
| Dublin `eu-west-1` | 受限，IE | 59.0 / 92.0 ms | 16.6 / 64.6 ms | 119.5 / 124.9 ms | US$17.79 |
| Frankfurt `eu-central-1` | 受限，DE | 72.4 / 102.8 ms | 22.9 / 218.4 ms | 136.8 / 201.9 ms | US$18.43 |
| Virginia `us-east-1` | 受限，US-VA | 133.6 / 178.9 ms | 72.3 / 3410.5 ms | 76.2 / 103.6 ms，备用域名 | US$16.55 |
| Ohio `us-east-2` | 受限，US-OH | 146.6 / 224.0 ms | 72.2 / 2064.9 ms | 72.1 / 102.4 ms，备用域名 | US$16.55 |
| Tokyo `ap-northeast-1` | 受限，JP | 277.1 / 323.0 ms | 1565.5 / 16311.9 ms | 15.4 / 19.8 ms | US$20.19 |

Dublin 的 Polymarket CLOB GET 与盘口行情年龄均为本轮最低，五个 AWS 出口在采集时全部返回 `blocked=true`。地区结果只覆盖本次实例出口。CLOB GET 包括 `/time` 和 `/book` 的 HTTP 请求及响应阶段。所有采集均使用公开数据，未验证账户权限或下单撤单延迟。

Virginia 和 Ohio 的 Binance 主域名未产出逐笔行情样本，表内展示各自的备用域名。所有节点均发现了 BTC 5 分钟和 15 分钟盘口。

月费按 730 小时 Linux 按需计算、8 GiB gp3 和一个公网 IPv4 估算。成功轮从 EC2 启动计到确认清理约 US$0.026，含准备和下载时间。估算排除前几轮的资源使用、税费、S3 请求和流量费用。 [EC2 价格](https://aws.amazon.com/ec2/pricing/on-demand/) · [EBS 价格](https://aws.amazon.com/ebs/pricing/) · [公网 IPv4 价格](https://aws.amazon.com/vpc/pricing/)

五台的 `summary.json`、`report.md`、`samples.jsonl` 和脱敏 `config.json` 已从 S3 取回。AWS CLI 复查确认测试范围内无现存实例、EBS 卷、临时安全组或密钥对，两轮使用的 S3 桶、IAM 角色和实例配置也已删除。 [综合排名](comparison/vps_ranking.md) · [CSV](comparison/vps_ranking.csv) · [AWS 回收记录](aws_run.json)
