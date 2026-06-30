#!/usr/bin/env python3
"""初始化 paper-notes/<slug> 工作区，并且不覆盖已有文件。"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path


ROOT = Path("paper-notes")


def write_if_missing(path: Path, content: str) -> bool:
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, add_help=False)
    parser._positionals.title = "位置参数"
    parser._optionals.title = "可选参数"
    parser.add_argument("-h", "--help", action="help", help="显示帮助信息并退出")
    parser.add_argument("slug", help="小写短横线格式的论文目录名")
    parser.add_argument("--root", default=str(ROOT), help="论文笔记根目录")
    parser.add_argument("--title", default="", help="论文标题")
    parser.add_argument("--url", default="", help="论文链接")
    args = parser.parse_args()

    today = date.today().isoformat()
    paper_dir = Path(args.root) / args.slug
    images_dir = paper_dir / "images"
    images_dir.mkdir(parents=True, exist_ok=True)

    title = args.title or args.slug.replace("-", " ").title()

    files = {
        "meta.yaml": f'''title: "{args.title}"
authors: []
venue: ""
year: null
url: "{args.url}"
arxiv: ""
tags: []
status: "阅读中"
created: "{today}"
updated: "{today}"
''',
        "README.md": f"""# {title}

> **论文**：
> **作者**：
> **发表**：
> **链接**：{args.url}
> **阅读时长**：
> **难度**：
> **前置知识**：

## 快速概览

## 论文概述

## 背景与动机

## 核心方法

## 实验分析

## 相关工作与脉络

## 深度理解问答

## 总结与局限
""",
        "concepts.md": "# 概念\n\n",
        "claims.md": "# 核心主张\n\n",
        "method.md": "# 方法\n\n",
        "experiments.md": "# 实验\n\n",
        "related.md": "# 相关工作\n\n",
        "qa.md": "# 问答\n\n",
    }

    created = []
    skipped = []
    for name, content in files.items():
        path = paper_dir / name
        if write_if_missing(path, content):
            created.append(str(path))
        else:
            skipped.append(str(path))

    print(f"已初始化 {paper_dir}")
    if created:
        print("已创建：")
        for path in created:
            print(f"  {path}")
    if skipped:
        print("已跳过已有文件：")
        for path in skipped:
            print(f"  {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
