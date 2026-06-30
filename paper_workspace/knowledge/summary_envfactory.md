# EnvFactory 摘要

**论文**：EnvFactory: Scaling Tool-Use Agents via Executable Environments Synthesis and Robust RL  
**arXiv**：2605.18703  
**详细笔记**：`paper-notes/envfactory/README.md`

EnvFactory 自动生成可执行 MCP 工具环境，并基于工具依赖图合成自然多轮轨迹。EnvGen 使用 Search/Code/Test agents 构造带数据库、工具接口、状态转移和测试的环境；QueryGen 用 ToolGraph 和 topology-aware sampling 生成隐式用户意图与训练轨迹。

论文构造 85 个 verified environments、842 个工具、1,622 条 SFT 轨迹和 953 条 RL 轨迹，在 BFCL v3、MCP-Atlas、tau2-Bench、VitaBench 上提升 Qwen3 系列模型。核心信号是：可执行、可验证、有状态依赖的环境，比单纯写工具调用轨迹更适合 agentic RL。

在这组论文中的位置：它是 Scalable Environments taxonomy 下较典型的 environment scaling 系统。
