# 文献管理模板

登记、归类或检索文献时阅读本文件。

## 目录结构

```text
paper-library/
  README.md
  papers.jsonl
  topics.md
```

`paper-library/` 是全局索引；`paper-notes/` 保存单篇论文笔记；`paper-surveys/` 保存主题调研。

## `papers.jsonl`

每行是一篇论文的 JSON 对象。使用 JSONL 是为了让脚本可以不依赖额外 YAML 库完成增删改查。

推荐字段：

```json
{
  "id": "envscaler",
  "title": "",
  "authors": [],
  "year": null,
  "venue": "",
  "url": "",
  "arxiv": "",
  "code": "",
  "note_dir": "paper-notes/envscaler",
  "source": "用户提供 / 调研收集 / 本地已有",
  "status": "候选",
  "topics": [],
  "tasks": [],
  "methods": [],
  "datasets": [],
  "keywords": [],
  "summary": "",
  "relations": [],
  "added": "YYYY-MM-DD",
  "updated": "YYYY-MM-DD"
}
```

`status` 建议使用：

- `候选`：调研中发现，但还没认真读。
- `略读`：已经粗略看过摘要、方法或结论。
- `精读`：已经生成较完整笔记。
- `已复核`：笔记和分类已经检查过。
- `待补全`：已知道这篇论文存在，但元信息还不完整。

## 分类字段

分类要服务检索。优先填这些字段：

- `topics`：研究主题，例如 `agent-environment-synthesis`、`world-model`、`rl-generalization`。
- `tasks`：解决的任务，例如 `environment-generation`、`curriculum-learning`、`agent-training`。
- `methods`：方法关键词，例如 `procedural-generation`、`llm-as-generator`、`self-play`、`scaling-law`。
- `datasets`：数据集、benchmark、环境或实验平台。
- `keywords`：其他便于检索的别名、术语、缩写。

不要只写过宽标签，例如 `AI`、`LLM`、`RL`。如果必须写宽标签，要同时写更细标签。

## 登记规则

每当用户问到一篇具体论文时：

1. 判断是否已有记录。
2. 没有记录时，新增一条，哪怕只有标题或 URL。
3. 如果同时创建了 `paper-notes/<slug>/`，把 `note_dir` 填上。
4. 如果阅读过程中发现更准确的主题、方法或数据集，更新分类字段。
5. 如果论文来自调研清单但尚未精读，`status` 标成 `候选` 或 `略读`。

去重优先级：

1. `arxiv`
2. `url`
3. `id`
4. 标题归一化后的近似匹配

## 检索规则

用户提出检索请求时：

1. 先运行：

```bash
python .agents/skills/ai-paper-reader/scripts/search_library.py "用户问题"
```

2. 根据返回的 top 结果读取对应笔记目录，必要时补充细节。
3. 回答中给出：
   - 论文标题和年份/发表地。
   - 为什么匹配用户问题。
   - 主题、任务、方法标签。
   - 笔记路径。
   - 当前阅读状态。

如果检索结果明显漏掉某篇已知论文，应直接检查 `paper-notes/` 和 `paper-surveys/`，并补充文献库索引。

## 同步已有笔记

如果工作区里已经有 `paper-notes/`，先运行：

```bash
python .agents/skills/ai-paper-reader/scripts/sync_notes_to_library.py
```

该脚本会扫描 `paper-notes/*/README.md`，抽取标题和笔记路径，写入 `paper-library/papers.jsonl`。自动分类只是粗分类，后续精读或检索时应继续修正。

## `topics.md`

用于维护用户自己的分类体系。推荐格式：

```markdown
# 文献分类体系

## 主题：agent-environment-synthesis

**解释**：

**相关任务**：
- environment-generation
- curriculum-learning

**常见方法**：
- procedural-generation
- llm-as-generator

**代表论文**：
- 

**容易混淆的相邻主题**：
- 
```

主题分类可以持续演化。发现标签太粗、太碎或重叠严重时，优先合并和重命名。
