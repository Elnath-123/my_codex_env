# 问答

## 2026-06-27 - EnvFactory 和 GEM 的区别是什么？

**问题**：两者都合成 tool-use trajectory，为什么 EnvFactory 更像 environment scaling？

**回答**：GEM 的主要输入是文本语料，输出是工具定义和训练轨迹，重点是挖掘文本中的隐式流程。EnvFactory 的主要产物是可执行 MCP 环境，轨迹是从环境和 ToolGraph 中采样出来的。按 Scalable Environments 的 taxonomy，EnvFactory 改变了 action interface、state transition 和 verifier，因此更接近 environment scaling。

**来源**：
- [论文原文]
- [背景知识]
- [推断]

**是否需要更新主笔记**：否

## 2026-06-27 - 为什么需要状态奖励？

**问题**：SFT 轨迹已经告诉模型怎么调用工具，RL 里为什么还要检查 state？

**回答**：多轮工具任务的目标常常是改变环境状态，例如完成订单、更新记录、取消预订。轨迹表面相似不代表最终状态正确；反过来，只看最终状态又可能让模型走不自然路径。混合 reward 同时约束过程和结果。

**来源**：
- [论文原文]

**是否需要更新主笔记**：否

## 2026-06-27 - 85 个环境为什么能有效？

**问题**：85 个环境看起来不多，为什么能超过更大规模的基线？

**回答**：论文的解释是数据密度高：每个环境是 verified、stateful、dependency-aware 的，轨迹沿 ToolGraph 采样，因此每条样本包含更多有效结构。数量不是唯一变量，环境可执行性和工具依赖覆盖更关键。

**来源**：
- [论文原文]
- [推断]

**是否需要更新主笔记**：否
