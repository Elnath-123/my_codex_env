# 问答

## 2026-06-27 - GEM 是 environment scaling 吗？

**问题**：GEM 也会生成工具定义，为什么不算 environment scaling？

**回答**：按 Scalable Environments 的定义，environment scaling 的主要产物应是可重复 rollout 的 executable rule-set。GEM 的主要产物是训练轨迹；工具定义服务于轨迹生成，但论文没有强调可运行状态系统、reset、transition 和 verifier。因此更准确地说是 trajectory scaling。

**来源**：
- [论文原文]
- [背景知识]
- [推断]

**是否需要更新主笔记**：否

## 2026-06-27 - 文本里的流程如何变成工具？

**问题**：一段普通文本没有 API，模型怎么知道该设计什么工具？

**回答**：GEM 让 LLM 从文本中抽象出操作步骤，再为这些步骤设计 OpenAI schema 风格工具。比如“查库存、比较价格、下单”可以被映射成 `search_items`、`compare_prices`、`place_order`。这是一种合成工具世界，不一定对应真实 API。

**来源**：
- [论文原文]
- [推断]

**是否需要更新主笔记**：否

## 2026-06-27 - GEM 的最大风险是什么？

**问题**：如果用 GEM 数据训练 agent，最需要担心什么？

**回答**：最大风险是生成轨迹看起来合理但没有真实执行约束，导致工具返回、参数和状态变化不 grounded。论文用结构检查和 LLM judge 缓解，但仍不如可执行环境验证强。

**来源**：
- [论文原文]
- [推断]

**是否需要更新主笔记**：否
