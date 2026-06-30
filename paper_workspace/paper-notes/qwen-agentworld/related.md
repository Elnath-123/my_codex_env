# 相关工作

## 问题脉络

Qwen-AgentWorld 位于三条线的交叉处：

1. **model-based RL / world model**：学习环境动态并辅助 planning 或 policy learning。
2. **LLM agent training**：通过 SFT/RL 提升 tool-use、terminal、SWE、web/search 能力。
3. **environment scaling**：构造或模拟更多可交互环境，降低真实环境训练成本。

## 最接近的论文

| 论文 | 问题 | 方法 | 差异 |
|---|---|---|---|
| Scalable Environments Drive Generalizable Agents | 什么才算 environment scaling | taxonomy / position paper | Qwen-AgentWorld 是 generative world model 路线实例 |
| EnvFactory | 自动构造可执行工具环境并训练 agent | EnvGen + ToolGraph + SFT/RL | EnvFactory 强调 executable environment；Qwen-AgentWorld 强调 learned simulator |
| GEM | 从文本合成工具使用轨迹 | text-to-trajectory pipeline | GEM 主要扩 trajectory，不学习环境动态 |
| TDScaling | 提高代码 agent 轨迹多样性 | Business Cluster + blueprint + adaptive evolution | TDScaling 优化轨迹分布；Qwen-AgentWorld 学环境反馈分布 |
| ECHO | 让 terminal agents 学环境预测辅助目标 | RL 中加入 observation prediction loss | Qwen-AgentWorld 更系统，覆盖多域并训练原生 LWM |

## 这篇论文推进了什么

它把“agent 需要世界模型”从直觉推进到可训练、可评估、可迁移的系统：有数据、有模型、有 benchmark，也有下游 Sim RL 和 warm-up 结果。它也暗示后续 agent pipeline 可能分成三层：可执行环境产生真实交互，语言世界模型吸收环境动态，agent policy 在真实与模拟混合环境中学习。
