# 方法

## 问题形式化

给定文本段 $c$，生成工具集合 $\mathcal{P}$、工作流 $w$ 和多轮工具使用轨迹 $T$：

$$
c \rightarrow (w, \mathcal{P}) \rightarrow T
$$

其中：
- $c$：含多步操作流程的文本；
- $w$：抽象 workflow；
- $\mathcal{P}$：OpenAI schema 风格工具集合；
- $T$：user/assistant/tool messages 组成的轨迹。

这一步解决的问题：把非交互式文本转成 agent 可训练的交互式数据。

## 架构或算法

GEM 四阶段：

1. Selection：筛选 procedural text。
2. Extraction：抽取 workflow 和 tool schema。
3. Generation：用 GLM-4.6 生成完整轨迹。
4. Refinement：增强复杂度并验证 grounding。

另有 Trajectory Synthesizer：用 pipeline 数据训练 Qwen3-8B 端到端生成器。

## 目标函数

训练 agent 时使用标准 SFT：让模型学习生成轨迹中的 assistant messages 和 tool calls。训练 synthesizer 时同样用 SFT 学习文本到轨迹的映射。

## 训练流程

1. 从 Ultra-FineWeb 采样文本。
2. 用 classifier/Qwen3-8B 标注是否含多步流程和元信息。
3. 对保留文本抽取 workflow 和工具定义。
4. 用 GLM-4.6 生成 10K synthetic trajectories。
5. 用结构检查和 Qwen3-32B judge 去除不 grounded 样本。
6. 微调 Qwen3-8B/32B agent。
7. 用同一批数据训练 Qwen3-8B Trajectory Synthesizer。

## 推理流程

GEM-trained agent 在 benchmark 中接收用户请求，按 learned tool-use policy 调用工具。Trajectory Synthesizer 的推理流程则是输入新文本，直接输出可用于训练的轨迹。

## 复杂度与成本

主要成本来自：

- 大规模文本筛选；
- GLM-4.6 生成完整轨迹；
- Qwen3-32B hallucination/grounding check；
- 后续 agent SFT。

Synthesizer 的目的就是降低重复调用强 teacher 的成本。

## 实现细节

- 数据源：Ultra-FineWeb，另用 Wikihow 测试 synthesizer 的文本源泛化。
- 训练数据规模：10K trajectories。
- 生成模型：GLM-4.6。
- hallucination check：Qwen3-32B。
- agent backbone：Qwen3-8B、Qwen3-32B。
