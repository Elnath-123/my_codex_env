#!/usr/bin/env python3
"""初始化 paper-surveys/<topic-slug> 工作区，并且不覆盖已有文件。"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path


ROOT = Path("paper-surveys")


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
    parser.add_argument("slug", help="小写短横线格式的调研目录名")
    parser.add_argument("--root", default=str(ROOT), help="调研笔记根目录")
    parser.add_argument("--title", default="", help="调研标题")
    args = parser.parse_args()

    today = date.today().isoformat()
    survey_dir = Path(args.root) / args.slug
    title = args.title or args.slug.replace("-", " ").title()

    files = {
        "README.md": f"""# {title}

## 一句话定义

## 为什么这个方向重要

## 脉络总览

## 技术路线

| 路线 | 核心想法 | 代表论文 | 优势 | 局限 |
|---|---|---|---|---|

## 时间线

## 关键论文

## 主要争议

## 未解决问题

## 推荐阅读顺序
""",
        "papers.yaml": f'''topic: "{title}"
updated: "{today}"
papers: []
''',
        "timeline.md": "# 时间线\n\n",
        "taxonomy.md": "# 技术路线\n\n",
        "reading-order.md": "# 阅读顺序\n\n",
        "open-questions.md": "# 开放问题\n\n",
    }

    created = []
    skipped = []
    for name, content in files.items():
        path = survey_dir / name
        if write_if_missing(path, content):
            created.append(str(path))
        else:
            skipped.append(str(path))

    print(f"已初始化 {survey_dir}")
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
