# 问答

## 2026-06-27 - 为什么 task scaling 不等于 environment scaling？

**问题**：如果我在同一个工具环境里生成 10 万个任务，这不是扩展环境吗？

**回答**：按这篇论文的定义，不是。只要 action interface、transition dynamics、observation interface 和 feedback signal 没变，就仍是固定环境内的任务扩展。它可以提升目标泛化，但不直接训练跨规则集适应。

**来源**：
- [论文原文]

**是否需要更新主笔记**：否

## 2026-06-27 - 行为可区分性是什么意思？

**问题**：两个环境内部代码不同，为什么可能不算不同环境？

**回答**：如果 agent 在交互中看到的动作、观测和反馈分布完全一样，那么对 agent 学习来说它们没有实际差别。environment scaling 需要扩展 agent-facing interaction process，而不只是改变内部实现。

**来源**：
- [论文原文]
- [推断]

**是否需要更新主笔记**：否

## 2026-06-27 - 这篇和 Qwen-AgentWorld 怎么连起来？

**问题**：Qwen-AgentWorld 属于这篇 taxonomy 的哪条路线？

**回答**：Qwen-AgentWorld 更接近 generative world models：它学习用语言模型模拟多类 agent 环境的 observation dynamics。它不是程序化生成新环境，但可以作为 learned simulator 扩展 agent 的训练环境分布。

**来源**：
- [论文原文]
- [推断]

**是否需要更新主笔记**：否
