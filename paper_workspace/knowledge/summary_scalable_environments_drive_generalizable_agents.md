# Scalable Environments Drive Generalizable Agents 摘要

**论文**：Scalable Environments Drive Generalizable Agents  
**arXiv**：2605.18181  
**详细笔记**：`paper-notes/scalable-environments-drive-generalizable-agents/README.md`

这是一篇 position/taxonomy paper，核心贡献是把环境定义成 executable rule set：

$$
\mathcal{E}=(\mathcal{S},\mathcal{A},T,\mathcal{O},\Omega,\mathcal{Y})
$$

并区分三种 scaling：trajectory scaling 扩展 $p(\tau\mid\mathcal{E},x)$，task scaling 扩展 $p(x\mid\mathcal{E})$，environment scaling 扩展 $p(\mathcal{E})$。真正的环境扩展要求 action interface、transition、observation 或 feedback 等 agent 可感知规则发生变化。

在这组论文中的位置：它是阅读 EnvFactory、Qwen-AgentWorld、GEM、TDScaling 的分类尺子。
