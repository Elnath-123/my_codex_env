#!/usr/bin/env python3
"""向 paper-library/papers.jsonl 新增或更新一篇论文记录。"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import date
from pathlib import Path
from typing import Any


ROOT = Path("paper-library")


def split_values(values: list[str]) -> list[str]:
    result: list[str] = []
    for value in values:
        for part in re.split(r"[,，]", value):
            item = part.strip()
            if item and item not in result:
                result.append(item)
    return result


def slugify(text: str) -> str:
    ascii_words = re.findall(r"[a-zA-Z0-9]+", text.lower())
    slug = "-".join(ascii_words[:8])
    if slug:
        return slug
    digest = hashlib.sha1(text.encode("utf-8")).hexdigest()[:10]
    return f"paper-{digest}"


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


def save_records(path: Path, records: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")


def normalized_title(title: str) -> str:
    return re.sub(r"\s+", " ", title.strip().lower())


def find_existing(records: list[dict[str, Any]], incoming: dict[str, Any]) -> int | None:
    for index, record in enumerate(records):
        if incoming.get("arxiv") and record.get("arxiv") == incoming["arxiv"]:
            return index
        if incoming.get("url") and record.get("url") == incoming["url"]:
            return index
        if incoming.get("id") and record.get("id") == incoming["id"]:
            return index
        if incoming.get("title") and record.get("title"):
            if normalized_title(record["title"]) == normalized_title(incoming["title"]):
                return index
    return None


def merge_record(old: dict[str, Any], incoming: dict[str, Any]) -> dict[str, Any]:
    merged = dict(old)
    list_fields = ["authors", "topics", "tasks", "methods", "datasets", "keywords", "relations"]
    for key, value in incoming.items():
        if key in list_fields:
            existing = list(merged.get(key) or [])
            for item in value or []:
                if item and item not in existing:
                    existing.append(item)
            merged[key] = existing
        elif value not in (None, "", []):
            merged[key] = value
    merged["updated"] = date.today().isoformat()
    return merged


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, add_help=False)
    parser._positionals.title = "位置参数"
    parser._optionals.title = "可选参数"
    parser.add_argument("-h", "--help", action="help", help="显示帮助信息并退出")
    parser.add_argument("--root", default=str(ROOT), help="文献库目录")
    parser.add_argument("--id", default="", help="论文唯一 ID，建议与 paper-notes 目录名一致")
    parser.add_argument("--title", default="", help="论文标题")
    parser.add_argument("--author", action="append", default=[], help="作者；可重复，也可用逗号分隔")
    parser.add_argument("--year", type=int, help="发表年份")
    parser.add_argument("--venue", default="", help="会议、期刊或发布位置")
    parser.add_argument("--url", default="", help="论文链接")
    parser.add_argument("--arxiv", default="", help="arXiv 编号")
    parser.add_argument("--code", default="", help="代码仓库链接")
    parser.add_argument("--note-dir", default="", help="对应 paper-notes/<slug> 目录")
    parser.add_argument("--source", default="", help="来源，例如 用户提供 / 调研收集 / 本地已有")
    parser.add_argument("--status", default="待补全", help="阅读状态：候选 / 略读 / 精读 / 已复核 / 待补全")
    parser.add_argument("--topic", action="append", default=[], help="主题标签；可重复，也可用逗号分隔")
    parser.add_argument("--task", action="append", default=[], help="任务标签；可重复，也可用逗号分隔")
    parser.add_argument("--method", action="append", default=[], help="方法标签；可重复，也可用逗号分隔")
    parser.add_argument("--dataset", action="append", default=[], help="数据集、benchmark 或环境；可重复")
    parser.add_argument("--keyword", action="append", default=[], help="检索关键词；可重复")
    parser.add_argument("--summary", default="", help="一句话摘要")
    parser.add_argument("--relation", action="append", default=[], help="相关论文 ID 或关系说明；可重复")
    args = parser.parse_args()

    root = Path(args.root)
    path = root / "papers.jsonl"
    paper_id = args.id or slugify(args.title or args.arxiv or args.url or "paper")
    today = date.today().isoformat()
    incoming: dict[str, Any] = {
        "id": paper_id,
        "title": args.title,
        "authors": split_values(args.author),
        "year": args.year,
        "venue": args.venue,
        "url": args.url,
        "arxiv": args.arxiv,
        "code": args.code,
        "note_dir": args.note_dir,
        "source": args.source,
        "status": args.status,
        "topics": split_values(args.topic),
        "tasks": split_values(args.task),
        "methods": split_values(args.method),
        "datasets": split_values(args.dataset),
        "keywords": split_values(args.keyword),
        "summary": args.summary,
        "relations": split_values(args.relation),
        "added": today,
        "updated": today,
    }

    records = load_records(path)
    existing_index = find_existing(records, incoming)
    if existing_index is None:
        records.append(incoming)
        action = "新增"
    else:
        records[existing_index] = merge_record(records[existing_index], incoming)
        action = "更新"
    save_records(path, records)

    print(f"已{action}论文记录：{paper_id}")
    print(f"索引文件：{path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

