# 核心主张

## 主张 1：语言世界模型可以跨多类 agent 环境学习可用的动态模拟能力

**主张**：[论文原文] Qwen-AgentWorld 覆盖 MCP、Search、Terminal、SWE、Android、Web、OS 七个 domain，并在 AgentWorldBench 上超过多种 frontier model 与对应 Qwen base。

**证据**：
- Section 4：AgentWorldBench 主结果，397B-A17B 平均 58.71，base 397B 为 54.74。
- Section 3：1000 万级环境交互轨迹与三阶段训练流程。

**解释**：同架构 base 与 LWM 版本的差异支持“world-model training 有贡献”，不只是模型规模带来的效果。

**限制**：训练数据和部分 checkpoint 未完全开放；benchmark 仍是选定 domain 的 next-observation prediction。

**可信度**：高

## 主张 2：LWM 可以作为 decoupled simulator 支持 agentic RL

**主张**：[论文原文] 使用 Qwen-AgentWorld-397B-A17B 模拟 OpenClaw 环境做 Sim RL，可在真实评测上提升。

**证据**：
- OpenClaw：Claw-Eval 65.4 -> 69.7，QwenClawBench 47.9 -> 55.0。

**解释**：训练时没有直接使用真实 OpenClaw 环境，说明模拟轨迹能迁移到真实 OOD agent 工作流。

**限制**：收益依赖 simulator fidelity；如果模拟偏差大，可能训练出错误策略。

**可信度**：中-高

## 主张 3：可控模拟比普通模拟更能暴露 agent 弱点

**主张**：[论文原文] controlled simulation 在 Tool Decathlon、MCPMark 和 WideSearch 上带来显著收益。

**证据**：
- Tool Decathlon：base 32.4，普通 Sim RL 31.5，controlled Sim RL 36.1。
- MCPMark 平均：21.5 -> 33.8。
- WideSearch 35B：F1 by Item 34.02 -> 50.31。

**解释**：可控指令能系统制造真实环境中低频但训练价值高的状态，让 RL 更有针对性。

**限制**：控制维度由研究者设计，是否覆盖真实部署中的全部失败模式仍不确定。

**可信度**：高

## 主张 4：环境预测训练可作为通用 agent 的 warm-up

**主张**：[论文原文] LWM RL 作为 warm-up 能提升多个下游 agent benchmark。

**证据**：
- Terminal-Bench 2.0：33.25 -> 39.55。
- SWE-Bench Verified：64.47 -> 67.86。
- WideSearch F1 by Item：33.38 -> 46.17。
- BFCL v4 avg：62.29 -> 71.25。

**解释**：next-observation prediction 可能训练了行动前推演能力，使模型更会预判命令、工具和搜索动作的后果。

**限制**：还需要更多因果实验分离“环境知识”“推理格式”“RL reward”各自的贡献。

**可信度**：中-高
