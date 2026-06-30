# 核心主张

## 主张 1：自动构造 verified executable environments 可以缓解 Agentic RL 的环境瓶颈

**主张**：[论文原文] EnvFactory 自动构造 85 个 verified MCP environments 和 842 个工具，覆盖 7 个 domain。

**证据**：
- 数据统计：85 environments、842 tools、1,622 SFT trajectories、953 RL trajectories。
- EnvGen 使用 Search/Code/Test agents 生成和验证环境。

**解释**：论文不只是生成文本样本，而是生成可运行环境，能提供状态变化和验证信号。

**限制**：环境仍是合成的，真实 API 的长尾异常和权限约束可能缺失。

**可信度**：高

## 主张 2：Topology-aware trajectory synthesis 比随机或过度指定的轨迹更适合 tool-use training

**主张**：[论文原文] ToolGraph 和 topology-aware sampling 能生成自然、隐式、多步的用户任务。

**证据**：
- Query refinement 在 Miss-Func、Miss-Param 等设置上提升。
- Qwen3-4B 在 BFCL multi-turn 从 33.50 提升到 48.50。

**解释**：工具依赖图把任务的可执行性和多步结构约束住，避免 LLM 随机拼接工具。

**限制**：论文没有提供足够多人工质检样本来展示自然性分布。

**可信度**：中-高

## 主张 3：SFT cold-start 加 RL 比直接 RL 更稳健

**主张**：[论文原文] SFT 提供基础工具行为，RL 进一步增强互动式 benchmark。

**证据**：
- Qwen3-4B overall：SFT 27.29，full 30.77。
- Qwen3-8B overall：SFT 30.82，full 33.40。

**解释**：多工具 RL 的探索空间大，先用 SFT 学会基本工具调用格式和流程，再用 RL 调整状态目标更稳定。

**限制**：直接 RL 在部分指标上也能提升；最优策略可能与模型规模和 reward 设计相关。

**可信度**：高

## 主张 4：状态奖励和轨迹奖励需要平衡

**主张**：[论文原文] $\alpha=0.5$ 表现最好，只用状态或只用轨迹都会退化。

**证据**：
- Reward weighting ablation：$\alpha \in \{0,0.3,0.5,0.7,1.0\}$，$\alpha=0.5$ BFCL peak 41.38%。

**解释**：多轮工具任务既要求最终状态正确，也要求过程合理、可解释、符合用户意图。

**限制**：最优 $\alpha$ 可能依赖 benchmark 和模型。

**可信度**：中-高
