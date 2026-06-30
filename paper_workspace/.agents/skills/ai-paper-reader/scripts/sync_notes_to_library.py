#!/usr/bin/env python3
"""扫描 paper-notes/*/README.md，并同步到 paper-library/papers.jsonl。"""

from __future__ import annotations

import argparse
import json
import re
from datetime import date
from pathlib import Path
from typing import Any


NOTES_ROOT = Path("paper-notes")
LIBRARY_ROOT = Path("paper-library")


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


def first_title(readme: Path, fallback: str) -> str:
    text = readme.read_text(encoding="utf-8", errors="replace")
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip() or fallback
    for line in text.splitlines():
        match = re.search(r"\*\*论文\*\*[:：]\s*(.+)", line)
        if match:
            return match.group(1).strip() or fallback
    return fallback


def merge_list(existing: list[str], incoming: list[str]) -> list[str]:
    result = list(existing)
    for item in incoming:
        if item and item not in result:
            result.append(item)
    return result


def infer_labels(slug: str, title: str) -> dict[str, list[str]]:
    text = f"{slug} {title}".lower()
    topics: list[str] = []
    tasks: list[str] = []
    methods: list[str] = []
    keywords = [part for part in re.split(r"[-_\s]+", slug) if part]

    if any(term in text for term in ["environment", "env", "world", "simworld"]):
        topics.append("agent-environment-synthesis")
        tasks.append("environment-generation")
    if "scal" in text:
        topics.append("environment-scaling")
        methods.append("scaling")
    if "world-model" in text or "world model" in text:
        topics.append("world-model")
        methods.append("world-model")
    if "agent" in text:
        topics.append("agent-training")
    if "web" in text:
        topics.append("web-agent")
    if "procedural" in text:
        methods.append("procedural-generation")
    if "reason" in text:
        tasks.append("reasoning")

    return {
        "topics": merge_list([], topics),
        "tasks": merge_list([], tasks),
        "methods": merge_list([], methods),
        "keywords": merge_list([], keywords),
    }


def find_existing(records: list[dict[str, Any]], paper_id: str, note_dir: str, title: str) -> int | None:
    title_norm = re.sub(r"\s+", " ", title.strip().lower())
    for index, record in enumerate(records):
        if record.get("id") == paper_id:
            return index
        if record.get("note_dir") == note_dir:
            return index
        if title_norm and re.sub(r"\s+", " ", str(record.get("title", "")).strip().lower()) == title_norm:
            return index
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, add_help=False)
    parser._positionals.title = "位置参数"
    parser._optionals.title = "可选参数"
    parser.add_argument("-h", "--help", action="help", help="显示帮助信息并退出")
    parser.add_argument("--notes-root", default=str(NOTES_ROOT), help="论文笔记根目录")
    parser.add_argument("--library-root", default=str(LIBRARY_ROOT), help="文献库目录")
    args = parser.parse_args()

    notes_root = Path(args.notes_root)
    library_root = Path(args.library_root)
    index_path = library_root / "papers.jsonl"
    records = load_records(index_path)
    today = date.today().isoformat()
    added = 0
    updated = 0

    for readme in sorted(notes_root.glob("*/README.md")):
        paper_dir = readme.parent
        slug = paper_dir.name
        title = first_title(readme, slug.replace("-", " ").title())
        note_dir = str(paper_dir)
        labels = infer_labels(slug, title)
        text_len = len(readme.read_text(encoding="utf-8", errors="replace"))
        status = "精读" if text_len > 2500 else "略读"
        incoming: dict[str, Any] = {
            "id": slug,
            "title": title,
            "authors": [],
            "year": None,
            "venue": "",
            "url": "",
            "arxiv": "",
            "code": "",
            "note_dir": note_dir,
            "source": "本地已有",
            "status": status,
            "topics": labels["topics"],
            "tasks": labels["tasks"],
            "methods": labels["methods"],
            "datasets": [],
            "keywords": labels["keywords"],
            "summary": "",
            "relations": [],
            "added": today,
            "updated": today,
        }
        existing_index = find_existing(records, slug, note_dir, title)
        if existing_index is None:
            records.append(incoming)
            added += 1
            continue

        record = records[existing_index]
        for key in ["topics", "tasks", "methods", "datasets", "keywords", "relations"]:
            record[key] = merge_list(list(record.get(key) or []), list(incoming.get(key) or []))
        for key in ["title", "note_dir", "source", "status"]:
            if incoming.get(key) and not record.get(key):
                record[key] = incoming[key]
        record["updated"] = today
        records[existing_index] = record
        updated += 1

    save_records(index_path, records)
    print(f"同步完成：新增 {added} 条，更新 {updated} 条")
    print(f"索引文件：{index_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
