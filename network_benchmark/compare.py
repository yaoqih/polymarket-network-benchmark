from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any


HOT_PATH_METRICS = (
    ("binance_spot_trade", "event_age_estimate_ms", "p95", "binance_trade_event_age_p95_ms"),
    ("polymarket_market_ws", "event_age_estimate_ms", "p95", "polymarket_market_event_age_p95_ms"),
    ("polymarket_clob", "http_response_ms", "p95", "clob_get_response_p95_ms"),
    ("binance_spot_trade", "event_age_estimate_ms", "p99", "binance_trade_event_age_p99_ms"),
    ("polymarket_market_ws", "event_age_estimate_ms", "p99", "polymarket_market_event_age_p99_ms"),
    ("polymarket_clob", "http_response_ms", "p99", "clob_get_response_p99_ms"),
)


def _summary_path(value: Path) -> Path:
    return value / "summary.json" if value.is_dir() else value


def _load_result(path: Path) -> dict[str, Any]:
    summary_path = _summary_path(path)
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    summary["_path"] = str(summary_path.parent)
    return summary


def _metric_quantile(summary: dict[str, Any], service: str, metric: str, quantile: str) -> float | None:
    value = summary.get("metrics", {}).get(service, {}).get(metric)
    if not value or value.get("samples", 0) == 0 or value.get(quantile) is None:
        return None
    return float(value[quantile])


def _disconnects(summary: dict[str, Any]) -> int:
    total = 0
    for service, metrics in summary.get("metrics", {}).items():
        if service.endswith("_ws") or service.startswith("binance_"):
            total += int(metrics.get("ws_disconnect", {}).get("samples", 0))
    return total


def _connection_count(summary: dict[str, Any]) -> int:
    total = 0
    for service, metrics in summary.get("metrics", {}).items():
        if service.endswith("_ws") or service.startswith("binance_"):
            total += int(metrics.get("ws_connect_ms", {}).get("samples", 0))
    return total


def _hot_path_values(summary: dict[str, Any]) -> list[float | None]:
    values = [
        _metric_quantile(summary, service, metric, quantile)
        for service, metric, quantile, _ in HOT_PATH_METRICS
    ]
    connections = _connection_count(summary)
    disconnect_rate = 100 * _disconnects(summary) / connections if connections else None
    return values + [disconnect_rate]


def _rank_rows(results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    values_by_metric = [
        [
            _metric_quantile(result, service, metric, quantile)
            for result in results
        ]
        for service, metric, quantile, _ in HOT_PATH_METRICS
    ]
    values_by_metric.append(
        [
            100 * _disconnects(result) / _connection_count(result) if _connection_count(result) else None
            for result in results
        ]
    )
    ranks_by_metric: list[list[float]] = []
    for metric_values in values_by_metric:
        worst_rank = len(results) + 1
        indexed = sorted(
            ((value, index) for index, value in enumerate(metric_values) if value is not None),
            key=lambda item: item[0],
        )
        ranks = [worst_rank] * len(results)
        position = 0
        while position < len(indexed):
            end = position + 1
            while end < len(indexed) and indexed[end][0] == indexed[position][0]:
                end += 1
            average_rank = (position + 1 + end) / 2
            for _, index in indexed[position:end]:
                ranks[index] = average_rank
            position = end
        ranks_by_metric.append(ranks)

    rows = []
    for index, result in enumerate(results):
        metric_values = _hot_path_values(result)
        metric_ranks = [ranks[index] for ranks in ranks_by_metric]
        rows.append(
            {
                "node": result.get("node", "unknown"),
                "path": result["_path"],
                **{
                    name: value
                    for (_, _, _, name), value in zip(HOT_PATH_METRICS, metric_values[: len(HOT_PATH_METRICS)], strict=True)
                },
                "disconnects": _disconnects(result),
                "disconnects_per_100_connections": metric_values[-1],
                "available_metrics": sum(value is not None for value in metric_values),
                "average_rank": sum(metric_ranks) / len(metric_ranks),
            }
        )
    return sorted(rows, key=lambda row: (row["average_rank"], -row["available_metrics"], row["disconnects"]))


def _write_comparison(rows: list[dict[str, Any]], output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    csv_path = output / "vps_ranking.csv"
    columns = list(rows[0])
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)

    markdown = [
        "# VPS 网络基准排名",
        "",
        "综合排名对六项 P95/P99 指标和 WebSocket 断线率分别排序，再对名次取平均。缺失指标按该批次最差名次处理。",
        "这些指标用于比较网络路径，CLOB GET 响应不代表真实下单或撤单延迟。",
        "",
        "| 排名 | 节点 | Binance 年龄 P95 | Polymarket 年龄 P95 | CLOB GET P95 | Binance 年龄 P99 | Polymarket 年龄 P99 | CLOB GET P99 | WS 断线 | 每百连接断线 | 有效指标 | 平均名次 |",
        "|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for rank, row in enumerate(rows, start=1):
        def formatted(key: str) -> str:
            value = row[key]
            return "—" if value is None else f"{value:.3f} ms"

        disconnect_rate = row["disconnects_per_100_connections"]
        disconnect_rate_text = "—" if disconnect_rate is None else f"{disconnect_rate:.3f}%"

        markdown.append(
            f"| {rank} | {row['node']} | {formatted('binance_trade_event_age_p95_ms')} | "
            f"{formatted('polymarket_market_event_age_p95_ms')} | {formatted('clob_get_response_p95_ms')} | "
            f"{formatted('binance_trade_event_age_p99_ms')} | {formatted('polymarket_market_event_age_p99_ms')} | "
            f"{formatted('clob_get_response_p99_ms')} | {row['disconnects']} | "
            f"{disconnect_rate_text} | {row['available_metrics']}/7 | {row['average_rank']:.2f} |"
        )
    markdown.extend(["", "CSV 明细保存在 `vps_ranking.csv`。", ""])
    (output / "vps_ranking.md").write_text("\n".join(markdown), encoding="utf-8")


def compare_main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="python -m network_benchmark compare",
        description="Rank saved benchmark runs from multiple VPS nodes.",
    )
    parser.add_argument("runs", nargs="+", type=Path, help="Run directories or summary.json files.")
    parser.add_argument("--output", type=Path, default=Path("benchmark_comparison"), help="Comparison output directory.")
    args = parser.parse_args(argv)
    results = [_load_result(path) for path in args.runs]
    rows = _rank_rows(results)
    _write_comparison(rows, args.output)
    print(f"VPS ranking: {(args.output / 'vps_ranking.md').resolve()}")
    print(f"CSV: {(args.output / 'vps_ranking.csv').resolve()}")
