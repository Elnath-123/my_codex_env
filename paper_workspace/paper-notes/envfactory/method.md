# 方法

## 问题形式化

目标是自动生成一组可执行工具环境 $\mathcal{E}$ 和训练轨迹 $\tau$，用于 SFT 和 RL：

$$
\mathcal{D}_{\mathrm{train}} = \{(\mathcal{E}_i, q_j, \tau_j, r_j)\}
$$

其中：
- $\mathcal{E}_i$：可执行 MCP 环境；
- $q_j$：自然用户请求；
- $\tau_j$：多轮工具使用轨迹；
- $r_j$：由轨迹匹配、状态检查和长度惩罚组成的训练信号。

这一步解决的问题：让 agent training 不再依赖昂贵真实 API 或脆弱 LLM simulator。

## 架构或算法

EnvFactory 包含两条主线：

1. **EnvGen**：自动生成 verified executable environments。
2. **QueryGen**：基于环境工具拓扑生成自然用户意图、轨迹和 RL 信号。

## 目标函数

RL reward：

$$
R = \alpha R_{\mathrm{traj}} + (1-\alpha)R_{\mathrm{state}} - \gamma P_{\mathrm{length}}
$$

其中：
- $R_{\mathrm{traj}}$：轨迹级奖励；
- $R_{\mathrm{state}}$：环境最终状态或关键状态是否正确；
- $P_{\mathrm{length}}$：长度惩罚；
- $\alpha$：平衡过程和结果。

这一步解决的问题：避免只模仿轨迹或只追最终状态造成偏差。

## 训练流程

1. Search Agent 提出并搜索真实业务资源。
2. Code Agent 生成数据库、工具 schema、环境代码和文档。
3. Test Agent 生成单元测试并反馈错误。
4. 构造 ToolGraph，识别工具间依赖。
5. Topology-aware sampling 采样多步任务路径。
6. 生成自然用户 query、SFT trajectory 和 RL trajectory。
7. 对 Qwen3 系列模型做 SFT，再用 RL 细化。

## 推理流程

训练后的 agent 在真实 benchmark 中接收用户请求，决定工具调用序列，并根据真实或 benchmark 环境返回继续对话。EnvFactory 的环境主要在训练阶段使用。

## 复杂度与成本

论文报告：

- SFT 数据生成：Qwen3-30B-A3B-Thinking-2507，2x80GB GPU，合成 1,000 条多轮轨迹约 20 GPU 小时。
- Qwen3-4B SFT：8x80GB GPU，3 epochs，约 10 GPU 小时。
- Qwen3-4B RL：8x80GB GPU，10 epochs，约 20 GPU 小时。

## 实现细节

- EnvGen 主要使用 Kimi-K2-Thinking。
- QueryGen 中 RL 轨迹用 DeepSeek-V3.2-Chat，SFT 轨迹用 Qwen3-30B-A3B-Thinking-2507。
- tau2/VitaBench 中 user/evaluator agent 使用 DeepSeek-V3.2-Chat。
- MCP-Atlas 因网络连通性只评测 30/36 servers 和 291/500 tasks。
