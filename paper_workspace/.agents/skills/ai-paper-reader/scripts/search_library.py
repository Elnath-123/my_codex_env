#!/usr/bin/env python3
"""从 paper-library/papers.jsonl 检索相关论文。"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


ROOT = Path("paper-library")


def load_records(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    records = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = line.strip()
        if not line:
            continue
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise SystemExit(f"{path}:{line_no} 不是合法 JSON：{exc}") from exc
    return records


def tokens(text: str) -> list[str]:
    return [item.lower() for item in re.findall(r"[a-zA-Z0-9_+-]+|[\u4e00-\u9fff]{2,}", text)]


def as_text(value: Any) -> str:
    if isinstance(value, list):
        return " ".join(str(item) for item in value)
    if value is None:
        return ""
    return str(value)


def score_record(query: str, record: dict[str, Any]) -> tuple[int, list[str]]:
    query_lower = query.lower()
    query_tokens = tokens(query)
    weighted_fields = [
        ("title", 8, "标题"),
        ("summary", 5, "摘要"),
        ("topics", 7, "主题"),
        ("tasks", 6, "任务"),
        ("methods", 6, "方法"),
        ("datasets", 5, "数据集/环境"),
        ("keywords", 6, "关键词"),
        ("authors", 2, "作者"),
        ("venue", 2, "发表位置"),
        ("note_dir", 3, "笔记路径"),
        ("id", 4, "ID"),
    ]
    score = 0
    reasons: list[str] = []
    for field, weight, label in weighted_fields:
        text = as_text(record.get(field)).lower()
        if not text:
            continue
        if query_lower and query_lower in text:
            score += weight * 3
            reasons.append(f"{label}包含完整查询")
        matched = [token for token in query_tokens if token in text]
        if matched:
            score += weight * len(set(matched))
            preview = "、".join(sorted(set(matched))[:4])
            reasons.append(f"{label}匹配：{preview}")
    return score, reasons


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, add_help=False)
    parser._positionals.title = "位置参数"
    parser._optionals.title = "可选参数"
    parser.add_argument("-h", "--help", action="help", help="显示帮助信息并退出")
    parser.add_argument("query", nargs="+", help="检索问题或关键词")
    parser.add_argument("--root", default=str(ROOT), help="文献库目录")
    parser.add_argument("--limit", type=int, default=10, help="返回数量")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    path = Path(args.root) / "papers.jsonl"
    query = " ".join(args.query)
    records = load_records(path)
    scored = []
    for record in records:
        score, reasons = score_record(query, record)
        if score > 0:
            scored.append((score, reasons, record))
    scored.sort(key=lambda item: (-item[0], str(item[2].get("year") or ""), item[2].get("title") or ""))
    top = scored[: args.limit]

    if args.json:
        print(json.dumps([
            {"score": score, "reasons": reasons, "paper": record}
            for score, reasons, record in top
        ], ensure_ascii=False, indent=2))
        return 0

    if not records:
        print(f"文献库为空或不存在：{path}")
        return 0
    if not top:
        print("没有找到匹配论文。可以尝试更宽的关键词，或检查 paper-notes/ 后补充文献库索引。")
        return 0

    print(f"检索：{query}")
    print(f"索引：{path}")
    print("")
    for rank, (score, reasons, record) in enumerate(top, start=1):
        title = record.get("title") or record.get("id") or "未命名论文"
        year = record.get("year") or "年份未知"
        venue = record.get("venue") or "发表位置未知"
        status = record.get("status") or "状态未知"
        note_dir = record.get("note_dir") or "无笔记路径"
        topics = "、".join(record.get("topics") or []) or "未分类"
        methods = "、".join(record.get("methods") or []) or "未标注"
        reason_text = "；".join(dict.fromkeys(reasons)) or "关键词匹配"
        print(f"{rank}. {title} ({year}, {venue})")
        print(f"   分数：{score}；状态：{status}")
        print(f"   主题：{topics}")
        print(f"   方法：{methods}")
        print(f"   笔记：{note_dir}")
        print(f"   匹配原因：{reason_text}")
        if record.get("summary"):
            print(f"   摘要：{record['summary']}")
        print("")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
