# GEM / Synthesizing Tool-Use Trajectories from Text 摘要

**论文**：Unlocking Implicit Experience: Synthesizing Tool-Use Trajectories from Text  
**arXiv**：2601.10355  
**详细笔记**：`paper-notes/synthesizing-tool-use-trajectories-from-text/README.md`

GEM 提出 text-to-trajectory 范式：大规模网页文本中包含隐式多步流程经验，可以被抽取成 workflow、tool schema 和多轮 tool-use trajectories。流程包括 Selection、Workflow & Tool Extraction、Trajectory Generation、Refinement/Validation，并进一步训练 Qwen3-8B Trajectory Synthesizer 降低生成成本。

论文用 Ultra-FineWeb 和 GLM-4.6 生成 10K 轨迹，fine-tune Qwen3-8B/32B 后在 BFCL V3 Multi-turn 上显著提升；Qwen3-32B-GEM 达到 44.88，超过 GPT-4.1 的 38.88。Refinement 和 LLM-based check 是关键质量控制步骤。

在这组论文中的位置：它更接近 trajectory scaling，而不是 environment scaling。
