"""Build a multi-region matrix from the two public-feed benchmark captures."""

import argparse
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

from .extended_report import load, quantiles, write_rows


NODES = {
    "ap-northeast-1": "Tokyo",
    "us-east-1": "Virginia",
    "eu-west-1": "Dublin",
    "eu-west-2": "London",
    "eu-west-3": "Paris",
    "eu-central-1": "Frankfurt",
    "eu-central-2": "Zurich",
    "eu-south-2": "Madrid",
    "eu-north-1": "Stockholm",
}


def summary(root, phase, region, name):
    path = root / phase / region / name
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


def rows_for(root, phase, region):
    path = root / phase / region / "observations.jsonl"
    return load(path) if path.is_file() else []


def venue_rows(rows, name):
    return [row for row in rows if row.get("feed") == name]


def samples(rows, name):
    trades = {}
    for row in venue_rows(rows, name):
        if row["kind"] == "trade":
            key = row["id"], row["trade_ms"]
            trades.setdefault(key, row["receive_ns"])
    return trades


def triple(values):
    return " / ".join(f"{n:.1f}" for n in values) if values and values[0] is not None else "—"


def uptake(book, service, key):
    metric = book.get("metrics", {}).get(service, {}).get(key, {})
    return [metric.get(f"p{q}") for q in (50, 95, 99)]


def csv_fields(fields):
    return [f"{field}_{q}_ms" for field in fields for q in ("p50", "p95", "p99")]


def report(root):
    refs = {region: rows_for(root, "reference", region) for region in NODES}
    lines = [
        "# 跨地区交易所与 Polymarket 延迟", "",
        "AWS t4g.small，采集时间为 2026-12-04 UTC。各列均为 P50 / P95 / P99，单位 ms。", "",
        "| 节点 | Coinbase WS RTT | Coinbase 成交年龄 | Kraken WS RTT | Kraken 成交年龄 |",
        "|---|---:|---:|---:|---:|",
    ]
    columns = ["region", "city"]
    fields = ("coinbase_rtt", "coinbase_age", "kraken_rtt", "kraken_age")
    columns.extend(csv_fields(fields))
    columns.extend(["coinbase_trades", "coinbase_pings", "kraken_trades", "kraken_pings"])
    ref_rows = []
    for region, city in NODES.items():
        values = []
        counts = []
        for name in ("coinbase", "kraken"):
            trades = samples(refs[region], name)
            pings = [row["rtt_ms"] for row in venue_rows(refs[region], name) if row["kind"] == "ping_rtt"]
            values.extend((quantiles(pings), quantiles([ns / 1e6 - key[1] for key, ns in trades.items()])))
            counts.extend((len(trades), len(pings)))
        ref_rows.append([region, city, *[x for value in values for x in value], *counts])
        lines.append("| " + " | ".join([city, *map(triple, values)]) + " |")
    lines.append("| Amsterdam | — | — | — | — |")
    write_rows(root / "reference.csv", columns, ref_rows)
    lines.extend(["", "## 同笔成交到达", ""])
    with (root / "matched_trades.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["venue", "trade_id", "trade_epoch_ms", *NODES])
        for name in ("coinbase", "kraken"):
            by_node = {region: samples(rows, name) for region, rows in refs.items()}
            common = set.intersection(*(set(trades) for trades in by_node.values()))
            extra_delay = {region: [] for region in NODES}
            for key in sorted(common):
                arrivals = [by_node[region][key] for region in NODES]
                writer.writerow([name, *key, *arrivals])
                fastest = min(arrivals)
                for region, value in zip(NODES, arrivals, strict=True):
                    extra_delay[region].append((value - fastest) / 1e6)
            medians = [(NODES[region], quantiles(values)[0]) for region, values in extra_delay.items()]
            if common:
                details = "、".join(f"{label} {median:.1f} ms" for label, median in medians)
                lines.append(f"- {name}，{len(common):,} 笔九地共同成交，各节点相对单笔最快节点的到达差中位数为 {details}。")
            else:
                lines.append(f"- {name} 缺少九地共同成交样本，单节点记录见 CSV。")
    lines.extend([
        "",
        "## 其他行情与 Polymarket",
        "",
        "| 节点 | Binance 9443 | Bitstamp | Deribit | PM 盘口增量 | PM warm GET | 地区接口 |",
        "|---|---:|---:|---:|---:|---:|---|",
    ])
    venue_table = []
    for region, city in NODES.items():
        node = summary(root, "venues", region, "summary.json")
        others = rows_for(root, "venues", region)
        bitstamp, deribit = (
            quantiles([ns / 1e6 - key[1] for key, ns in samples(others, name).items()])
            for name in ("bitstamp", "deribit")
        )
        values = [
            uptake(node, "binance_spot_trade", "trade_to_receive_ms"),
            bitstamp, deribit,
            uptake(node, "polymarket_market_ws", "price_change_age_ms"),
            uptake(node, "polymarket_book_warm", "body_ms"),
        ]
        geoblock = node.get("polymarket_region_access", {})
        geo = f"{geoblock.get('status', 'unknown')} {geoblock.get('country') or ''}".strip()
        lines.append("| " + " | ".join([city, *map(triple, values), geo]) + " |")
        venue_table.append([region, city, *[x for value in values for x in value], geo])
    lines.append("| Amsterdam | — | — | — | — | — | 未测 |")
    write_rows(root / "venues.csv", ["region", "city", *csv_fields(("binance_age", "bitstamp_age",
               "deribit_age", "pm_book_change_age", "pm_warm_get")), "geoblock"], venue_table)
    starts = {phase: sorted({row["logged_ns"] for region in NODES for row in rows_for(root, phase, region)
                             if row["kind"] == "start"}) for phase in ("reference", "venues")}
    for phase, stamps in starts.items():
        if stamps:
            stamp = datetime.fromtimestamp(stamps[0] / 1e9, timezone.utc).isoformat(timespec="seconds")
            lines.append(f"\n`{phase}` 最早采集开始于 {stamp}。")
    lines.extend([
        "",
        "## 交易资格与其他测量",
        "",
        "- Zurich、Madrid、Stockholm 的测试出口通过地区接口检查，生产接单资格待验证。Polymarket 官方把德国、法国、英国及美国列为网页端和 API 均仅可平仓。",
        "- Dublin 和 Tokyo 的出口返回 blocked。官方把爱尔兰、日本和荷兰列为仅网页端受限。Dublin 和 Tokyo 的生产 API 资格仍需核实。AWS 的可用区域和 Local Zone 中未找到 Amsterdam，本轮无当地实测。",
        "- 账户只读预检在本机返回 HTTP 401。生产发单 HTTP、User WS 挂单确认、撤单 HTTP 与 User WS 撤单确认均未取得测量值。真实限价单可在入簿后成交。零成交风险的订单生命周期测试需要 NEX 沙盒的独立签名者和测试凭证。",
        "- WS RTT 使用协议 Ping/Pong。公开成交年龄使用消息内交易所时间到应用接收时刻，含源端批处理、路由和应用接收。Coinbase / Kraken / Bitstamp 使用 BTC/USD 现货，Binance 使用 BTCUSDT 现货，Deribit 使用 BTC 永续 100ms 公共流。",
        "- Polymarket warm GET 计完整读簿响应，盘口延迟计增量时间戳至本机接收。表内 Binance 只列 9443，443 与备用入口在各节点 summary.json。",
        "- 各节点各采 5 分钟。就绪速度不同可能使个别节点晚于统一开始时间。同笔成交仅在各节点都有采样时计入。",
        "",
        "[Coinbase／Kraken 指标](reference.csv) · [其他行情指标](venues.csv) · [同笔成交](matched_trades.csv) · [AWS 运行及回收记录](aws_run.json) · [参考行情采集源码](reference-source.tar.gz) · [其他行情采集源码](venue-source.tar.gz)",
        "",
        "[东京转发、Zurich 参考行情和 Chainlink 对照](../20261204T230000Z-extended/REPORT.md)",
        "",
        "[Polymarket 地区规则](https://docs.polymarket.com/api-reference/geoblock) · [NEX 沙盒](https://docs.polymarket.com/nex/start-trading) · [AWS Local Zones](https://docs.aws.amazon.com/local-zones/latest/ug/available-local-zones.html)",
        "",
    ])
    (root / "REPORT.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    report(parser.parse_args().root)


if __name__ == "__main__":
    main()
