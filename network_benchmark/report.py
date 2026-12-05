"""Build a cross-node report from downloaded benchmark artifacts."""

import argparse
import csv
import json
import statistics
from datetime import datetime
from pathlib import Path


BINANCE_STREAMS = {
    "binance_spot_trade": "9443",
    "binance_spot_trade_443": "443",
    "binance_backup_spot_trade": "备用域名",
}


def load_runs(root):
    results = {}
    for path in sorted(root.glob("*/summary.json")):
        result = json.loads(path.read_text(encoding="utf-8"))
        results[path.parent.name] = result
    return results


def metric(run, service, name):
    return run["metrics"].get(service, {}).get(name, {})


def latency(run, service, name):
    values = metric(run, service, name)
    if not values.get("samples"):
        return "—"
    return " / ".join(f"{values[field]:.2f}" for field in ("p50", "p95", "p99"))


def read_trade_samples(path):
    samples = {}
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            row = json.loads(line)
            if row["service"] not in BINANCE_STREAMS or row["metric"] != "publish_to_receive_ms":
                continue
            details = row["details"]
            key = row["service"], details["trade_id"], details["publish_epoch_ms"]
            samples.setdefault(key, details["receive_epoch_ns"])
    return samples


def matched_trades(root, runs, output):
    by_node = {node: read_trade_samples(root / node / "samples.jsonl") for node in runs}
    common = set.intersection(*(set(samples) for samples in by_node.values()))
    values = {}
    with (output / "matched_binance_trades.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["stream", "trade_id", "publish_epoch_ms", *[f"{node}_receive_epoch_ns" for node in runs]])
        for key in sorted(common):
            stamps = [samples[key] for samples in by_node.values()]
            writer.writerow([*key, *stamps])
            first = min(stamps)
            for node, stamp in zip(runs, stamps, strict=True):
                values.setdefault((node, key[0]), []).append((stamp - first) / 1e6)
    return values


def write_metrics(runs, output):
    columns = ["node", "service", "metric", "unit", "samples", "quantile_sample_size",
               "p50", "p90", "p95", "p99", "max", "failures", "timeouts",
               "over_100_ms", "over_250_ms"]
    with (output / "metrics.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(columns)
        for node, run in runs.items():
            for service, metrics in sorted(run["metrics"].items()):
                for name, values in sorted(metrics.items()):
                    writer.writerow([node, service, name, *[values.get(key) for key in columns[3:]]])


def render(runs, matched, inventory):
    starts = [datetime.fromisoformat(run["started_at_utc"]) for run in runs.values()]
    ends = [datetime.fromisoformat(run["finished_at_utc"]) for run in runs.values()]
    overlap = max(0, (min(ends) - max(starts)).total_seconds())
    lines = [
        "# Polymarket BTC Maker 网络测试报告",
        "",
        f"共 {len(runs)} 台节点，日志起点和终点的交集为 {overlap / 60:.2f} 分钟。",
        "每台的确切 Binance 同笔成交交集见下表。所有毫秒分位数均按 P50 / P95 / P99 排列。",
        "",
        "## 延迟",
        "",
        "| 节点 | 地区接口 | Warm CLOB /book 完整响应 | PM 增量消息年龄 | PM WS Ping RTT | Binance 9443 成交年龄 | 影子行情到意图 |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for node, run in runs.items():
        geo = run["polymarket_region_access"]
        row = [
            f"[{node}]({node}/report.md)",
            " ".join(str(geo.get(key) or "—") for key in ("status", "country")),
            latency(run, "polymarket_book_warm", "body_ms"),
            latency(run, "polymarket_market_ws", "price_change_age_ms"),
            latency(run, "polymarket_market_ws", "ping_rtt_ms"),
            latency(run, "binance_spot_trade", "trade_to_receive_ms"),
            latency(run, "maker_shadow", "trade_to_intent_ms"),
        ]
        lines.append("| " + " | ".join(row) + " |")
    lines.extend([
        "",
        "### 影子工作负载与超时预算",
        "",
        "| 节点 | 行情到本地意图样本 | 本地接收到意图 | 成交到意图 >100 ms | 成交到意图 >250 ms |",
        "|---|---:|---:|---:|---:|",
    ])
    for node, run in runs.items():
        intents = metric(run, "maker_shadow", "trade_to_intent_ms")
        n = intents.get("samples", 0)
        percentages = [f"{intents[key]}/{n} ({100 * intents[key] / n:.2f}%)" if n else "—"
                       for key in ("over_100_ms", "over_250_ms")]
        row = [node, n, latency(run, "maker_shadow", "receive_to_intent_ms"), *percentages]
        lines.append("| " + " | ".join(map(str, row)) + " |")
    lines.extend([
        "",
        "### Binance 同笔成交",
        "",
        "按流、成交 ID 和发布时间配对。每 64 个 ID 采一笔。差值是相对同笔成交最早收到的本轮节点，受节点时钟偏差影响。",
        "",
        "| 节点 | 连接 | 成交到发布 | 发布到接收 | 共同样本 | 比同笔最早节点晚 P50 (ms) |",
        "|---|---|---:|---:|---:|---:|",
    ])
    for node, run in runs.items():
        for service, label in BINANCE_STREAMS.items():
            samples = matched.get((node, service), [])
            slower = f"{statistics.median(samples):.2f}" if samples else "—"
            published = latency(run, service, "trade_to_publish_ms")
            received = latency(run, service, "publish_to_receive_ms")
            lines.append(f"| {node} | {label} | {published} | {received} | {len(samples)} | {slower} |")
    lines.extend([
        "",
        "## 运行与恢复",
        "",
        "| 节点 | PM 已建连断线 | PM 连接失败 | PM 恢复间隔 | Gamma 发现到双侧盘口 | Chrony 系统偏差 | Warm GET 失败 |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ])
    for node, run in runs.items():
        ws = "polymarket_market_ws"
        failed = metric(run, "polymarket_book_warm", "body_ms").get("failures", 0)
        failed += metric(run, "polymarket_book", "request_error").get("failures", 0)
        row = [node, metric(run, ws, "ws_disconnect").get("samples", 0),
               metric(run, ws, "ws_connect_error").get("failures", 0),
               latency(run, ws, "recovery_gap_ms"), latency(run, "market_rollover", "discovery_to_both_books_ms"),
               latency(run, "system_clock", "system_offset_ms"), failed]
        lines.append("| " + " | ".join(map(str, row)) + " |")
    lines.extend([
        "",
        "## 测量边界",
        "",
        "- 采集使用公开接口。地区结果来自 geoblock，API 开仓资格仍需核实。认证预检是否启用见逐节点 JSON。",
        "- Maker 影子计时使用实时两侧盘口、Binance 价格触发、500 ms 冷却和临期停开仓规则的独立工作负载。到达本地后的意图时间和超出 100 / 250 ms 的计数见 CSV。",
        "- 工作区缺少原 V3 回放及实盘策略代码。未测真实挂单、撤单、排队、User WS 订单回报、补腿成交、Split / Merge / Redeem。",
        "- Ping/Pong、warm GET、行情年龄各自计时。AWS 节点仅代表所测实例出口及时间窗。",
        "- 公共网络之外的端到端预算，仍需要收到真实交易所回执后才能校准。时间戳差为负的样本按原值保存。",
        "- Polygon 与 Chainlink 只读项保留在每台节点报告。",
        "",
        "[指标明细](metrics.csv) · [同笔 Binance 到达记录](matched_binance_trades.csv)",
    ])
    if inventory:
        lines.extend(["", "## AWS 资源", ""])
        for region, row in inventory.get("regions", {}).items():
            outcome = "已验证回收" if row.get("cleanup_verified") else "待核实"
            lines.append(f"- `{region}` · {row.get('zone', '—')} · {row.get('instance', '—')} · {outcome}")
        if inventory.get("estimated_total_usd") is not None:
            lines.extend(["", f"按公开价估算，EC2、8 GiB gp3 和公网 IPv4 合计约 US${inventory['estimated_total_usd']:.3f}。"
                          "用 AWS 记录的启动至终止请求时长估算，排除 S3、流量和税费。"
                          " [EC2](https://aws.amazon.com/ec2/pricing/on-demand/) · [EBS](https://aws.amazon.com/ebs/pricing/) · [公网 IPv4](https://aws.amazon.com/vpc/pricing/)"])
        if inventory.get("shared_cleanup_verified"):
            lines.extend(["", "临时 S3 桶、IAM 角色和实例配置已独立核实清理。"])
        lines.extend(["", "[AWS 运行及回收记录](aws_run.json)"])
        if inventory.get("source_sha256"):
            lines[-1] += " · [采集程序快照](source.tar.gz)"
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    root = args.root
    runs = load_runs(root)
    if not runs:
        parser.error("no node summaries found")
    matched = matched_trades(root, runs, root)
    write_metrics(runs, root)
    inventory = root / "aws_run.json"
    inventory_data = json.loads(inventory.read_text(encoding="utf-8")) if inventory.is_file() else {}
    (root / "REPORT.md").write_text(render(runs, matched, inventory_data), encoding="utf-8")


if __name__ == "__main__":
    main()
