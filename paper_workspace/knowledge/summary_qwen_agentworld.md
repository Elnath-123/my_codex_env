# Qwen-AgentWorld 摘要

**论文**：Qwen-AgentWorld: Language World Models for General Agents  
**arXiv**：2606.24597  
**详细笔记**：`paper-notes/qwen-agentworld/README.md`

这篇论文训练语言世界模型预测 agent 动作后的下一条环境观测，覆盖 MCP、Search、Terminal、SWE、Android、Web、OS 七类环境。核心训练路线是 CPT 注入环境动态、SFT 激活 next-state reasoning、RL 用 rubric/rule reward 提升模拟 fidelity。

主要贡献包括 AgentWorldBench、Qwen-AgentWorld-35B-A3B/397B-A17B，以及两类应用：作为 decoupled simulator 做 Sim RL，作为 agent foundation model 的 LWM warm-up。关键结果包括 397B 在 AgentWorldBench 达到 58.71，controlled Sim RL 显著提升 MCPMark/WideSearch，LWM RL warm-up 提升 Terminal-Bench、SWE-Bench、BFCL 等任务。

在这组论文中的位置：它代表 generative world model / learned simulator 路线，与 EnvFactory 的 executable environment synthesis 互补。
