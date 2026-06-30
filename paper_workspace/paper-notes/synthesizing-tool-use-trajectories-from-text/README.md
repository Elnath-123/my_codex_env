# Unlocking Implicit Experience: Synthesizing Tool-Use Trajectories from Text

> **论文**：Unlocking Implicit Experience: Synthesizing Tool-Use Trajectories from Text  
> **作者**：Zhihao Xu, Rumei Li, Jiahuan Li, Rongxiang Weng, Jingang Wang, Xunliang Cai, Xiting Wang  
> **发表**：arXiv 2026  
> **链接**：https://arxiv.org/pdf/2601.10355  
> **阅读时长**：约 35 分钟  
> **难度**：3.5/5，需要理解 tool-use trajectory、SFT、BFCL/tau2 和数据合成  
> **前置知识**：multi-turn tool-use、OpenAI tool schema、synthetic data、trajectory filtering/refinement

## 快速概览

这篇论文提出一个很直接但有启发的想法：互联网上的大量文本并不只是知识，也包含隐式的多步操作经验，例如教程、流程说明、排障步骤、业务规则。GEM 把这些文本转成多轮 tool-use 轨迹，用于训练 LLM agent。

方法上，GEM 是一个 text-to-trajectory pipeline：先筛选含多步流程的文本，再抽取 workflow 和工具定义，然后用强模型生成完整轨迹，最后通过 refinement 和 hallucination check 提升复杂度与可信度。它不主打“构造可执行环境”，而是主打从自然文本中挖掘可迁移的工具使用经验。

## 论文概述

**问题**：多轮工具使用数据很贵。现有数据往往来自真实环境、人工构造或特定 benchmark，规模有限且领域偏窄。有没有一种更通用的数据来源，能低成本生成多样的 tool-use trajectories？

**方案**：利用大规模文本语料中的隐式流程。论文认为，很多网页文本已经描述了“如何完成某件事”的步骤，这些步骤可以被抽象成工具、工作流和用户-agent 交互。

**贡献**：

1. 提出 text-to-trajectory 范式：从普通文本中合成多轮工具使用轨迹。
2. 提出 GEM 四阶段 pipeline：Selection、Extraction、Generation、Refinement。
3. 训练 Trajectory Synthesizer，把复杂多阶段 pipeline 蒸馏成端到端生成器，降低合成成本。

## 背景与动机

[背景知识] tool-use agent 需要学会三件事：理解用户目标、选择工具、在多轮中根据工具返回调整下一步。传统 SFT 数据通常来自真实交互或人工/模型构造，这会遇到规模和多样性瓶颈。

GEM 的观察是：文本语料里有大量“隐式经验”。例如一篇维修指南会说先检查电源，再重置设备，再查看错误码；一篇旅行攻略会说先查签证，再订交通，再确认酒店。这些不是工具调用格式，但包含多步 problem-solving structure。

因此，论文要做的是把文本中的 workflow 转成工具世界中的 action trajectory。它更像“经验抽取器”，而不是“环境工厂”。

## 核心方法

### Stage 1: Selection

GEM 先从 Ultra-FineWeb 中筛选含多步操作流程的文本。论文随机采样约 250,000 个文本段，先判断是否包含 multi-step operational procedures，再用 Qwen3-8B 标注 platform、domain、task category 等元信息。

这一步的作用是控制输入质量：不是所有网页文本都适合转成 tool-use trajectory，只有包含明确流程、条件或操作步骤的文本才值得进入后续阶段。

### Stage 2: Workflow & Tool Extraction

对于保留文本，模型抽取抽象 workflow，并设计对应工具集合 $\mathcal{P}$。每个工具遵循 OpenAI schema 风格，包含工具名、参数、类型和说明。

这里的关键不是简单把句子变成工具名，而是识别流程复杂度：

- 顺序依赖：先 A 再 B；
- 条件逻辑：如果 X，则执行 Y；
- 唯一性约束：例如订单 ID、用户 ID、库存状态；
- 多工具组合：一个目标可能需要多个工具协作。

### Stage 3: Trajectory Generation

论文使用强 teacher model GLM-4.6 一次性生成完整多轮轨迹，而不是用多 agent turn-by-turn simulation。生成内容包括：

- 用户请求；
- assistant 的工具选择与调用；
- tool responses；
- 多轮对话与中间推理；
- 最终回答。

这种 single-pass generation 的好处是效率高；缺点是对 teacher model 的一致性要求很高，因此需要后续 refinement 和 validation。

### Stage 4: Refinement & Validation

Refinement 负责提升轨迹复杂度和多样性。论文报告 refinement 后，平均消息数、工具数和工具调用数都显著增加：轨迹平均消息数达到 46.1，平均工具数 8.6，平均 tool calls 16.3。

Validation 包括两类：

- 结构检查：格式、schema、工具调用是否合法；
- LLM-based check：用 Qwen3-32B 检查 tool call 参数是否被上下文 grounded，避免凭空编造。

### Trajectory Synthesizer

完整 GEM pipeline 成本较高，所以作者用 pipeline 生成的数据再训练一个 Qwen3-8B Trajectory Synthesizer。这个模型学习“文本 -> 轨迹”的映射，之后可以端到端生成新轨迹。

这一步很像把数据合成流程蒸馏成一个小模型，目标是降低后续大规模合成的成本。

## 实验分析

### 设置

训练数据来自 Ultra-FineWeb。作者用 GLM-4.6 生成 10K 条 synthetic trajectories，用这些数据 fine-tune Qwen3-8B 和 Qwen3-32B。同时用同一批 10K 数据训练 Qwen3-8B Trajectory Synthesizer。

评测主要使用：

- BFCL V3 Multi-turn；
- tau2-Bench Airline/Retail。

### 主结果：BFCL

| 模型 | BFCL V3 overall |
|---|---:|
| Qwen3-8B base | 18.00 |
| Qwen3-8B-GEM | 30.25 |
| Qwen3-32B base | 28.35 |
| Qwen3-32B-GEM | 44.88 |
| GPT-4.1 | 38.88 |

结果说明 GEM 数据对 8B 和 32B 都有效。特别是 Qwen3-32B-GEM 达到 44.88，超过 GPT-4.1 的 38.88，也超过一些开源合成数据基线。

### tau2 结果

GEM 训练数据并不是 tau2 的 in-domain 数据，但在 Airline/Retail 上与 in-domain synthetic baselines 竞争甚至部分超过。论文强调这说明 text-based synthesis 具有跨域泛化价值。

例如 Qwen3-8B-GEM 在 Retail Pass@4 达到 75.44，高于 APIGEN-MT 的 69.30；Qwen3-32B-GEM 在 Retail Pass@4 达到 86.84。

### Synthesizer 结果

Qwen3-8B GEM-Synthesizer 用 Ultra-FineWeb 生成的数据训练后，BFCL overall 达到 28.38，接近 GLM-4.6 pipeline 直接生成数据的 30.25。用 Wikihow 作为文本源时也达到 28.50，说明 synthesizer 对文本源有一定泛化。

### 消融

Refinement 对效果很关键。Qwen3-32B 在 BFCL 上：

- w/o refinement：32.50；
- full GEM：44.88。

LLM-based check 也有帮助。Qwen3-8B overall 从 27.38 提升到 30.25。

## 相关工作与脉络

GEM 更像 trajectory scaling，而不是 environment scaling。它扩展的是 $p(\tau)$：从文本中合成更多工具轨迹。它可能会生成工具定义，但主要交付物不是一个可重复 rollout 的可执行环境。

和本组论文的关系：

- 对比 EnvFactory：EnvFactory 先造 executable environment，再采轨迹；GEM 先读文本经验，再合成轨迹。
- 对比 TDScaling：GEM 关注文本来源和 pipeline；TDScaling 关注多样性指标与主动演化。
- 对比 Qwen-AgentWorld：GEM 训练 agent 使用工具；Qwen-AgentWorld 训练模型预测环境反馈。
- 对比 Scalable Environments：GEM 属于 trajectory scaling 的代表案例。

## 深度理解问答

### Q1：为什么普通文本能训练工具使用？

因为很多文本隐含了“目标-步骤-条件-结果”的结构。工具使用本质上也是把目标分解成可执行步骤，并根据中间结果调整。GEM 用 LLM 把文本流程转成工具 schema 和交互轨迹。

### Q2：GEM 生成的工具是真实可执行的吗？

论文重点不在构造可重复 rollout 的环境，而是生成训练轨迹。工具遵循 schema 并经过结构/grounding 检查，但这不等于 EnvFactory 那种带数据库和状态转移的 executable environment。

### Q3：single-pass generation 会不会不可靠？

会有风险。一次性生成完整轨迹容易出现参数幻觉、状态不一致和工具返回不 grounded。因此论文加入 refinement、结构检查和 Qwen3-32B judge。实验消融显示这些步骤确实重要。

### Q4：Trajectory Synthesizer 的意义是什么？

它把昂贵 teacher pipeline 蒸馏成较小模型。如果后续要从更多文本中持续合成轨迹，synthesizer 可以显著降低成本，也更适合作为长期文献/数据 pipeline 的组件。

## 总结与局限

**价值**：

- 提出 text-to-trajectory 这个很有扩展性的视角；
- 证明通用网页文本能转化为有效多轮工具使用数据；
- refinement 和 LLM-based check 显著提升数据质量；
- Trajectory Synthesizer 让合成流程更可扩展。

**局限**：

- 主要产物是轨迹，不是可执行环境，因此状态真实性弱于 EnvFactory；
- 依赖强 teacher model，生成质量和成本受 teacher 影响；
- validation 仍主要依赖模型判断，不能完全替代真实执行；
- 10K 数据规模不算巨大，长期 scaling 行为还需要更多实验。

**一句话结论**：GEM 的核心贡献是把“文本语料”重新看作 agent 经验库；它不造世界，但能从人类写下的流程中抽取可训练的工具使用轨迹。
