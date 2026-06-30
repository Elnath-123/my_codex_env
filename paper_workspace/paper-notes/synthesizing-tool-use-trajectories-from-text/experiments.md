# 实验

## 数据集或环境

- Ultra-FineWeb：主要文本来源。
- Wikihow：用于测试 synthesizer 文本源迁移。
- 10K synthetic trajectories。
- BFCL V3 Multi-turn。
- tau2-Bench Airline/Retail。

## 基线方法

- Qwen3-8B / Qwen3-32B base。
- APIGEN-MT、TOUCAN、MUA 等开源工具数据/模型基线。
- GPT-4.1、DeepSeek-V3.2-Exp 等强模型对照。
- GEM-GLM vs GEM-Synthesizer。

## 评价指标

- BFCL V3 Multi-turn overall accuracy 及 Base/Miss Param/Miss Func/Long Context 子类。
- tau2 Airline/Retail Pass@1/Pass@4。

## 主结果

| 模型 | BFCL overall |
|---|---:|
| Qwen3-8B | 18.00 |
| Qwen3-8B-GEM | 30.25 |
| Qwen3-32B | 28.35 |
| Qwen3-32B-GEM | 44.88 |
| GPT-4.1 | 38.88 |

tau2 上，GEM 使用 out-of-domain 文本合成数据，但 Retail/ Airline 结果接近或部分超过 in-domain 合成数据。

## 消融实验

- **w/o refinement**：Qwen3-32B BFCL overall 32.50，full GEM 44.88。
- **w/o LLM-based check**：Qwen3-8B overall 27.38，full 30.25。
- **Synthesizer vs GLM pipeline**：GEM-Synthesizer 28.38，GLM pipeline 30.25。

## Scaling 与敏感性分析

论文主要展示 10K 轨迹规模，没有系统给出更大数据量的 scaling curve。它的 scaling 论点更多来自数据源可扩展性和 Synthesizer 降成本，而不是实验上的多规模曲线。

## 证据实际支持了什么

实验支持：从文本中合成的工具轨迹能显著提升多轮 function calling 和部分对话式工具 benchmark；refinement 和 grounding check 是关键质量控制步骤。

## 缺失或薄弱的证据

- 缺少真实执行环境验证；
- 缺少大规模数据 scaling 曲线；
- 对筛选阶段命中率和错误类型分析不够细；
- 轨迹质量仍依赖 teacher model 和 judge model。
