# 核心主张

## 主张 1：通用文本语料可以作为 tool-use trajectory 的数据源

**主张**：[论文原文] 大规模文本自然包含多步问题解决经验，可转成多轮工具使用轨迹。

**证据**：
- Ultra-FineWeb 上采样约 250,000 文本段，筛选 procedural content。
- 用合成 10K 轨迹训练后，Qwen3-8B BFCL 18.00 -> 30.25。

**解释**：文本中的 workflow 能转化成 agent 可学习的目标分解和工具组合模式。

**限制**：筛选和转换依赖 LLM，文本流程是否真实有效不一定有执行验证。

**可信度**：中-高

## 主张 2：GEM 生成的数据能提升多轮工具使用能力

**主张**：[论文原文] Qwen3-8B/32B 经 GEM 数据 fine-tuning 后在 BFCL 和 tau2 上提升。

**证据**：
- Qwen3-8B-GEM BFCL overall 30.25 vs base 18.00。
- Qwen3-32B-GEM BFCL overall 44.88 vs base 28.35。
- Qwen3-32B-GEM 超过 GPT-4.1 的 38.88。

**解释**：GEM 数据提供了有效多轮工具调用监督。

**限制**：benchmark 与生成数据之间可能共享 tool-use 格式偏好；需要更多 OOD benchmark。

**可信度**：高

## 主张 3：Refinement 和 LLM-based check 是数据质量关键

**主张**：[论文原文] refinement 和 hallucination check 都显著提升结果。

**证据**：
- Qwen3-32B w/o refinement 32.50，full GEM 44.88。
- Qwen3-8B LLM-based check 使 overall 27.38 -> 30.25。

**解释**：single-pass generation 容易产生简单或不 grounded 的轨迹，需要后处理提高复杂度和一致性。

**限制**：LLM judge 本身可能漏检或偏置。

**可信度**：高

## 主张 4：Trajectory Synthesizer 可以接近完整 pipeline 的数据质量

**主张**：[论文原文] Qwen3-8B GEM-Synthesizer 生成的数据接近 GLM-4.6 pipeline。

**证据**：
- BFCL overall：GEM-GLM 30.25，GEM-Synthesizer 28.38。
- Wikihow 文本源也达到 28.50。

**解释**：文本到轨迹的映射可以被蒸馏，从而降低持续合成成本。

**限制**：仍需 pipeline 先产生训练 synthesizer 的高质量数据。

**可信度**：中-高
