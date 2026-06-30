# TDScaling 摘要

**论文**：Beyond Quantity: Trajectory Diversity Scaling for Code Agents  
**arXiv**：2602.03219  
**详细笔记**：`paper-notes/trajectory-diversity-scaling-for-code-agents/README.md`

TDScaling 认为 code/tool-use agent 的数据瓶颈不是轨迹数量，而是轨迹多样性。它从 MCP tool definitions 构造 Business Clusters，用 BlueprintAgent 和多 agent pipeline 生成轨迹，再用 domain entropy、reasoning mode entropy 和 cumulative action complexity 主动引导数据往长尾与高复杂度区域扩展。

关键结果：Qwen3-Coder-30B 在 BFCL 上从 29.41 提升到 36.66，仅用 500 samples；5,000 samples 达到 40.44。代码任务 overall 从 30.99 提升到 34.99。Code Tool 作为 regularizer 缓解 tool tuning 对 coding proficiency 的负迁移。

在这组论文中的位置：它是 trajectory synthesis 中强调 diversity scaling 的代表，和 GEM 的 text-to-trajectory 形成互补。
