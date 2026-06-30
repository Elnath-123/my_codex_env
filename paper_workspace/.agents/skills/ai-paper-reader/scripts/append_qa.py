#!/usr/bin/env python3
"""向论文笔记的 qa.md 追加一条可复用的追问记录。"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, add_help=False)
    parser._positionals.title = "位置参数"
    parser._optionals.title = "可选参数"
    parser.add_argument("-h", "--help", action="help", help="显示帮助信息并退出")
    parser.add_argument("paper_dir", help="paper-notes/<slug> 目录路径")
    parser.add_argument("--question", required=True, help="问题内容")
    parser.add_argument("--answer", help="回答内容；如果省略则从标准输入读取")
    parser.add_argument(
        "--source",
        action="append",
        default=[],
        help="来源标签或来源指针。可以重复传入。",
    )
    parser.add_argument(
        "--update-main-note",
        choices=["是", "否", "yes", "no"],
        default="否",
        help="是否也需要更新主 README",
    )
    args = parser.parse_args()

    paper_dir = Path(args.paper_dir)
    qa_path = paper_dir / "qa.md"
    if not paper_dir.exists():
        parser.error(f"论文目录不存在：{paper_dir}")

    answer = args.answer if args.answer is not None else sys.stdin.read().strip()
    if not answer:
        parser.error("回答内容为空")

    if not qa_path.exists():
        qa_path.write_text("# 问答\n\n", encoding="utf-8")

    sources = args.source or ["[论文原文]", "[背景知识]", "[推断]"]
    source_lines = "\n".join(f"- {source}" for source in sources)
    entry = f"""## {date.today().isoformat()} - {args.question}

**问题**：
{args.question}

**回答**：
{answer}

**来源**：
{source_lines}

**是否需要更新主笔记**：{args.update_main_note}

"""
    with qa_path.open("a", encoding="utf-8") as handle:
        handle.write(entry)

    print(f"已追加问答到 {qa_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
