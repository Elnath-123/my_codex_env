# 问答

## 2026-06-27 - LWM 和可执行环境哪个更重要？

**问题**：如果 EnvFactory 这种可执行环境更可靠，为什么还需要 Qwen-AgentWorld 这种语言 simulator？

**回答**：两者解决的约束不同。可执行环境强在准确、可验证、可重复 rollout；语言 simulator 强在便宜、跨域、可控生成难例。真实系统里更可能是互补关系：可执行环境提供高可信轨迹和 verifier，LWM 学习其中的动态并承担大规模模拟与 controlled perturbation。

**来源**：
- [论文原文]
- [推断]

**是否需要更新主笔记**：否

## 2026-06-27 - 为什么普通 Sim RL 有时会变差？

**问题**：Tool Decathlon 上普通 Sim RL 从 32.4 掉到 31.5，这说明模拟训练不可靠吗？

**回答**：它说明“无控制地多模拟”不必然有益。模拟器如果生成的是分布偏差样本、过于容易的样本，或在关键工具反馈上不够 grounded，RL 可能强化错误动作。controlled Sim RL 的收益说明 simulator 需要被当作训练数据生成器来设计，而不是简单替代真实环境。

**来源**：
- [论文原文]
- [推断]

**是否需要更新主笔记**：否

## 2026-06-27 - LWM warm-up 为什么能提升 SWE-Bench？

**问题**：SWE-Bench 是代码修复任务，为什么预测环境 observation 会有帮助？

**回答**：SWE agent 需要预判命令、测试、文件编辑和错误日志的后果。LWM warm-up 强化了“动作会如何改变仓库/终端状态”的内部模型，因此可能提升调试、测试选择和错误修复策略。论文的结果支持这个推断，但还没有完全分解具体机制。

**来源**：
- [论文原文]
- [推断]

**是否需要更新主笔记**：否

## 2026-06-27 - Controlled Sim RL 到底怎么做？

**问题**：Qwen-AgentWorld 里的 Controlled Sim RL 是什么流程，为什么普通 Sim RL 不够？

**回答**：Controlled Sim RL 把 Qwen-AgentWorld 当作环境 simulator，但不让它自由发挥，而是在 simulator prompt 里加入 initial state、hidden environment summary 和 controllable simulation instructions。agent 每一步产生工具调用或搜索动作，world model 按这些控制指令返回 observation，RL 再根据 verifier/rubric 更新 agent。控制指令会定向制造训练价值高的场景，例如 API 间歇错误、分页结果、缺失中间信息、批处理部分失败，或搜索场景中故意只给不完整 snippet，迫使 agent 多轮查询和抽取页面。这样做是因为无控制模拟容易太噪、太简单或不 grounded；真实环境又不容易稳定地产生这些薄弱点。论文中普通 Sim RL 在 Tool Decathlon 上从 32.4 降到 31.5，而 controlled Sim RL 提升到 36.1，并把 MCPMark 平均从 21.5 提到 33.8。

**来源**：
- [论文原文]
- [推断]

**是否需要更新主笔记**：否
