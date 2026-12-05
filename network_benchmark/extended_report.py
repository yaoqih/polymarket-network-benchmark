"""Summarize reference feeds and compare matched relay paths."""

import argparse
import csv
import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path


def quantiles(values):
    if not values:
        return [None] * 3
    bounds = statistics.quantiles(values, n=100, method="inclusive") if len(values) > 1 else values * 99
    return [bounds[index] for index in (49, 94, 98)]


def load(path):
    with path.open(encoding="utf-8") as source:
        return [json.loads(line) for line in source]


def write_rows(path, columns, rows):
    with path.open("w", encoding="utf-8", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(columns)
        writer.writerows(rows)


def analyze(root):
    nodes = {
        path.parent.name: load(path)
        for path in sorted(root.glob("*/observations.jsonl"))
    }
    if "zurich" not in nodes or "tokyo" not in nodes:
        raise ValueError("Both Zurich and Tokyo captures are required")
    feed_rows = []
    book_rows = []
    summary = {}
    for node, rows in nodes.items():
        start, = (row["logged_ns"] for row in rows if row["kind"] == "start")
        end, = (row["logged_ns"] for row in rows if row["kind"] == "end")
        elapsed_s = (end - start) / 1e9
        summary[node] = {
            "start_ns": start, "end_ns": end, "elapsed_s": elapsed_s,
            "geoblock": [
                {key: row.get(key) for key in ("blocked", "country", "region")}
                for row in rows if row["kind"] == "geoblock"
            ],
            "clock": [
                {key: row.get(key) for key in ("system_offset_ms", "root_dispersion_ms", "leap_status")}
                for row in rows if row["kind"] == "clock"
            ],
            "events": dict(Counter(row["kind"] for row in rows)),
            "connections": {
                key: dict(Counter(row["state"] for row in rows
                                  if row["kind"] == "connection" and row["feed"] == key))
                for key in sorted({row["feed"] for row in rows if row["kind"] == "connection"})
            },
        }
        by_feed = defaultdict(list)
        for row in rows:
            if row["kind"] == "trade":
                by_feed[row["feed"]].append(row)
        for name in sorted(set(by_feed) | summary[node]["connections"].keys()):
            trades = by_feed[name]
            ages = [row["receive_ns"] / 1e6 - row["trade_ms"] for row in trades]
            frames = sorted({row["receive_ns"] for row in trades})
            gaps = [(b - a) / 1e6 for a, b in zip(frames, frames[1:])]
            feed_rows.append([node, name, len(trades), len(frames), len(frames) / elapsed_s,
                              *quantiles(ages), sum(age < 0 for age in ages), *quantiles(gaps),
                              max(gaps, default=None)])
        books = [row for row in rows if row["kind"] == "clob_book"]
        warm = [row["body_ms"] for row in books if row["reused"] and row["status"] == 200]
        statuses = dict(Counter(row["status"] for row in books))
        book_rows.append([node, len(warm), *quantiles(warm), json.dumps(statuses, sort_keys=True)])
    write_rows(root / "feeds.csv",
               ["node", "feed", "trades", "frames", "frames_per_sec", "age_p50_ms", "age_p95_ms",
                "age_p99_ms", "negative_age", "frame_gap_p50_ms", "frame_gap_p95_ms", "frame_gap_p99_ms",
                "max_frame_gap_ms"], feed_rows)
    write_rows(root / "clob.csv", ["node", "warm_success", "p50_ms", "p95_ms", "p99_ms", "statuses"], book_rows)
    receiver = nodes["zurich"]
    direct = {row["id"]: row for row in receiver if row["kind"] == "trade" and row["feed"] == "binance"}
    public = {row["id"]: row for row in receiver if row["kind"] == "relayed_trade" and row["path"] == "public"}
    peering = {row["id"]: row for row in receiver if row["kind"] == "relayed_trade" and row["path"] == "peering"}
    matched = []
    for trade_id in sorted(direct.keys() & public.keys() & peering.keys()):
        d, w, p = direct[trade_id], public[trade_id], peering[trade_id]
        if not (d["trade_ms"] == w["trade_ms"] == p["trade_ms"] and w["send_ns"] == p["send_ns"]):
            continue
        ts = d["trade_ms"]
        matched.append([trade_id, d["receive_ns"] / 1e6 - ts, w["receive_ns"] / 1e6 - ts,
                        p["receive_ns"] / 1e6 - ts, (w["receive_ns"] - w["send_ns"]) / 1e6,
                        (p["receive_ns"] - p["send_ns"]) / 1e6,
                        (w["receive_ns"] - p["receive_ns"]) / 1e6,
                        (d["receive_ns"] - p["receive_ns"]) / 1e6])
    columns = ["trade_id", "direct_age_ms", "public_age_ms", "peering_age_ms", "public_hop_ms",
               "peering_hop_ms", "public_minus_peering_ms", "direct_minus_peering_ms"]
    write_rows(root / "matched_relay.csv", columns, matched)
    summary["relay"] = {
        "direct_count": len(direct), "public_count": len(public), "peering_count": len(peering),
        "matched_count": len(matched),
        "peering_faster_than_direct_count": sum(row[-1] > 0 for row in matched),
        "p50_p95_p99_ms": {name: quantiles([row[index] for row in matched])
                          for index, name in enumerate(columns[1:], 1)},
    }
    (root / "measurement.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    analyze(parser.parse_args().root)


if __name__ == "__main__":
    main()
