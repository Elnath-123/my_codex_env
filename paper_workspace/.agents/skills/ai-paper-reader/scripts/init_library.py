#!/usr/bin/env python3
"""初始化 paper-library 文献库，并且不覆盖已有文件。"""

from __future__ import annotations

import argparse
from pathlib import Path


ROOT = Path("paper-library")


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
    parser.add_argument("--root", default=str(ROOT), help="文献库目录")
    args = parser.parse_args()

    root = Path(args.root)
    files = {
        "README.md": """# 论文文献库

这里保存所有问过、读过、调研中收集到的论文索引。

## 文件说明

- `papers.jsonl`：机器可读的论文索引，每行一篇论文。
- `topics.md`：人工维护的主题分类体系。

单篇论文的详细笔记仍放在 `paper-notes/<slug>/`。
主题调研仍放在 `paper-surveys/<topic-slug>/`。
""",
        "papers.jsonl": "",
        "topics.md": """# 文献分类体系

## 主题：

**解释**：

**相关任务**：

**常见方法**：

**代表论文**：

**容易混淆的相邻主题**：
""",
    }

    created = []
    skipped = []
    for name, content in files.items():
        path = root / name
        if write_if_missing(path, content):
            created.append(str(path))
        else:
            skipped.append(str(path))

    print(f"已初始化 {root}")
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

