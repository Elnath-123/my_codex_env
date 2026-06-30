# 实验

## 数据集或环境

- **AgentWorldBench**：2,170 个 next-observation prediction 样本，来自 5 个 frontier agent 在 9 个 benchmark 上的真实交互。
- **OpenClaw**：真实数字工作流 agent 平台，用于检验 OOD 模拟迁移。
- **Tool Decathlon / MCPMark**：用于验证 controlled Sim RL 对工具环境的帮助。
- **WideSearch**：信息检索/多源搜索任务，用于测试可控模拟的搜索训练收益。
- **Terminal-Bench 2.0 / SWE-Bench / BFCL v4 / Claw-Eval / QwenClawBench**：用于评估 LWM warm-up 后的下游 agent 能力。

## 基线方法

- Frontier judge/eval 对象：GPT-5.4、Claude、Gemini、MiniMax 等。
- Qwen base checkpoints：Qwen3.5-35B-A3B、Qwen3.5-397B-A17B 等。
- Sim RL ablation：无 Sim RL、普通 Sim RL、controlled Sim RL。

## 评价指标

- AgentWorldBench：五维 rubric 均值，包含格式、事实性、一致性、真实感、整体质量。
- OpenClaw：Claw-Eval、QwenClawBench 分数。
- Tool/MCP：执行验证成功率、pass@1 或类似任务成功率。
- WideSearch：F1 by Item、F1 by Row。
- SWE/Terminal/BFCL：各 benchmark 原生指标。

## 主结果

| 实验 | 关键结果 | 说明 |
|---|---:|---|
| AgentWorldBench 397B | 54.74 -> 58.71 | 三阶段 LWM training 提升 base |
| AgentWorldBench 35B | 47.73 -> 56.39 | 小规模相对收益更大 |
| OpenClaw Sim RL | Claw-Eval +4.3, QwenClawBench +7.1 | OOD 模拟可迁移 |
| Tool Decathlon controlled | 32.4 -> 36.1 | 普通 Sim RL 反而降到 31.5 |
| MCPMark controlled | 21.5 -> 33.8 | 可控扰动收益明显 |
| WideSearch controlled 35B | 34.02 -> 50.31 F1 by Item | 搜索策略显著改善 |
| LWM RL warm-up | BFCL v4 avg 62.29 -> 71.25 | 预测训练提升下游工具能力 |

## 消融实验

- 对比 Qwen base 和 Qwen-AgentWorld：隔离三阶段 world-model training 的贡献。
- 对比普通 Sim RL 和 controlled Sim RL：证明可控难例比无控制模拟更有价值。
- 对比 Qwen3.6-Plus simulator 与 Qwen-AgentWorld simulator：证明专门 LWM 训练的重要性。

## Scaling 与敏感性分析

- 397B 模型整体更强，但 35B 的相对提升更大。
- GUI domain 上 Qwen-AgentWorld 仍不是最强，说明文本环境和 GUI 环境的模拟难度不同。
- RL 训练维度收敛不同步，format 较早收敛，consistency 需要更长训练。

## 证据实际支持了什么

实验强支持：next-observation prediction 作为训练目标可以提升环境模拟 fidelity，并且这种能力能通过 Sim RL 或 warm-up 转化为多个 agent benchmark 的收益。

实验没有完全证明：LWM 已经能可靠替代任意真实环境；也没有证明所有收益都来自“世界模型能力”而不是训练数据、推理格式和 reward 设计的共同作用。

## 缺失或薄弱的证据

- 训练数据和内部模型不易复现；
- judge-based fidelity 可能仍有偏差；
- 对 simulation bias 的长期影响讨论不够；
- 对失败案例、错误模拟如何影响 RL 的分析还可以更深入。
