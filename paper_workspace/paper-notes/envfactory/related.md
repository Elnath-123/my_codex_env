# 相关工作

## 问题脉络

EnvFactory 处在 tool-use agent 训练基础设施方向。它试图从“收集轨迹”升级到“自动构造可执行环境 + 从环境中采样轨迹”。

## 最接近的论文

| 论文 | 问题 | 方法 | 差异 |
|---|---|---|---|
| Qwen-AgentWorld | 学习语言世界模型模拟环境 | CPT/SFT/RL 训练 LWM | EnvFactory 生成真实可执行环境，不是 learned simulator |
| Scalable Environments Drive Generalizable Agents | 定义 environment scaling | taxonomy | EnvFactory 符合其 environment scaling 定义 |
| GEM | 从文本生成工具轨迹 | text-to-trajectory | GEM 不强调可重复 rollout 环境 |
| TDScaling | 提升轨迹多样性 | Business Cluster + adaptive evolution | TDScaling 主要优化数据分布，EnvFactory 强调执行与验证 |
| EnvScaler/AWM | 合成工具环境或世界模型 | synthetic env / world model | EnvFactory 更强调从真实资源自动发现并验证 MCP 环境 |

## 这篇论文推进了什么

EnvFactory 把 tool-use agent 数据合成从“让 LLM 写对话”推进到“构造可执行业务系统”。这使训练信号更接近真实 agent 需要处理的状态变化和依赖结构。
