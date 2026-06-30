# 概念

## Text-to-Trajectory

**一句话定义**：把自然文本中的多步流程转成多轮工具使用轨迹。

**为什么这篇论文需要它**：这是 GEM 的核心范式，试图从大规模文本语料中挖掘 agent 训练数据。

**直觉解释**：一篇教程里写的“先做 A，再做 B，如果失败就做 C”，可以变成 agent 的工具调用脚本和对话。

**技术细节**：输入文本段，输出 workflow、tool schema、user-agent messages、tool calls 和 tool responses。

**常见误解**：它不等同于构造可执行环境；重点是轨迹数据。

## Implicit Experience

**一句话定义**：文本中未以工具调用形式表达、但包含问题解决流程的经验。

**为什么这篇论文需要它**：论文的核心假设是大规模网页文本天然包含可迁移的多步操作知识。

**直觉解释**：人类写下的攻略、说明书、教程和 FAQ，都是没有显式工具 API 的经验轨迹。

**技术细节**：GEM 先筛选 procedural content，再抽取 workflow 和 tools。

**常见误解**：不是所有知识性文本都有 implicit experience；需要多步操作结构。

## Trajectory Refinement

**一句话定义**：对初始合成轨迹进行复杂度、多样性和一致性增强。

**为什么这篇论文需要它**：消融显示 refinement 对最终性能影响很大。

**技术细节**：refinement 后平均消息数、工具数、tool calls 都上升，例如平均 tool calls 达到 16.3。

**常见误解**：refinement 不是简单变长，而是增加有效多步依赖和更自然的交互复杂度。

## Trajectory Synthesizer

**一句话定义**：通过 SFT 学会从文本直接生成工具轨迹的小型生成器。

**为什么这篇论文需要它**：完整 GEM pipeline 依赖强 teacher model，成本较高。

**技术细节**：作者用 10K pipeline-generated trajectories 训练 Qwen3-8B synthesizer。

**常见误解**：Synthesizer 不是被训练来执行工具，而是生成训练数据。
