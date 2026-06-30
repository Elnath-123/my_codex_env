# 调研产物模板

创建或大幅更新 `paper-surveys/<topic-slug>/` 时阅读本文件。

## 目录结构

```text
paper-surveys/<topic-slug>/
  README.md
  papers.yaml
  timeline.md
  taxonomy.md
  reading-order.md
  open-questions.md
```

## `README.md`

```markdown
# 调研标题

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
```

README 应该讲出一条连贯脉络，不要写成互不相干的论文摘要合集。

## `papers.yaml`

```yaml
topic: ""
updated: "YYYY-MM-DD"
papers:
  - id: ""
    title: ""
    authors: []
    year: null
    venue: ""
    url: ""
    arxiv: ""
    code: ""
    route: ""
    role: "奠基 | 转折点 | 代表作 | 近期工作 | 基线 | 批判"
    status: "略读 | 精读 | 候选"
    notes: ""
```

`route` 的名称要和 `taxonomy.md` 中的路线名称一致。

## `timeline.md`

```markdown
# 时间线

## YYYY

- **论文或事件**：
  - 改变了什么：
  - 为什么重要：
  - 仍未解决什么：
```

## `taxonomy.md`

```markdown
# 技术路线

## 路线名称

**核心假设**：

**典型方法**：

**代表论文**：

**优势**：

**失败模式**：

**适用场景**：
```

## `reading-order.md`

```markdown
# 阅读顺序

## 快速路线

1.
2.
3.

## 深入路线

1.
2.
3.

## 为什么这样排序
```

按概念依赖关系安排论文顺序。时间顺序有帮助，但不一定是最好的阅读顺序。

## `open-questions.md`

```markdown
# 开放问题

## 问题

**为什么重要**：

**当前论文给出的线索**：

**还缺什么证据**：

**下一步可检查的候选论文**：
```
