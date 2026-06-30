# 开放问题

## 什么才算有效的 visual thought？

**为什么重要**：
如果中间图像、crop、tool result 或 latent token 不影响最终答案，TWI 就只是昂贵的可视化装饰。

**当前论文给出的线索**：
ViEBench、VisualNeedle、TreeBench 强调过程证据；Do Agents Benefit、What's Holding Back、Thinking Without Images、Visual-OPSD 通过反事实或蒸馏指出很多中间态的因果贡献不足。

**还缺什么证据**：
需要统一的 ablation 协议：删除、替换、污染、重排中间视觉状态，并要求模型引用答案关键证据。

**下一步可检查的候选论文**：
Reliable TWI, ViEBench, Do Agents Benefit, Visual-OPSD, LVR in Silence。

## RL reward 如何同时约束答案、证据和成本？

**为什么重要**：
最终答案 reward 容易让模型学会“看起来像工具使用”的模板；过多工具调用又会拖慢推理。

**当前论文给出的线索**：
VTool-R1、OpenThinkIMG、VisualToolAgent、IAPO、InterSketch 分别从工具选择、输入归因、步骤奖励等角度设计 reward。

**还缺什么证据**：
需要评估工具调用是否必要、是否提供了新信息、是否比 tool-free baseline 具有单位成本收益。

**下一步可检查的候选论文**：
VisualToolAgent, IAPO, Do Agents Benefit, InterSketch。

## 显式图像、程序、latent 之间能否统一？

**为什么重要**：
显式图像可解释但慢，latent 快但不透明，程序可复现但受工具库限制。真正可用的系统可能需要混合。

**当前论文给出的线索**：
ATLAS 试图统一 agentic 与 latent；Pearl 从工具轨迹学习 latent；Thinking Without Images 和 Visual-OPSD 把显式 visual thought 的能力蒸馏到更低成本路径。

**还缺什么证据**：
需要同一 benchmark 上比较 tool call、generated image、latent state、distilled no-image mode，并控制 compute budget。

**下一步可检查的候选论文**：
ATLAS, Pearl, Thinking Without Images, Visual-OPSD, DeepLatent。

## Search + image 的真正难点是什么？

**为什么重要**：
多模态 deep research 的真实挑战是网页/文档/图片/表格/地图之间的多跳证据链，而不是单图 VQA。

**当前论文给出的线索**：
WebWatcher、MM-BrowseComp、MMSearch-Plus、AgentVista 把视觉证据引入 browsing/search，并强调 provenance。

**还缺什么证据**：
需要可复现网页环境、稳定搜索快照、跨页面视觉证据标注，以及对文本捷径的系统排除。

**下一步可检查的候选论文**：
WebWatcher, MMSearch-Plus, AgentVista, MM-BrowseComp。

## Latent visual reasoning 到底学到了什么？

**为什么重要**：
latent 路线如果有效，可能成为低成本 TWI 的主流；如果只是分布正则，方向需要重新设计。

**当前论文给出的线索**：
LVR、Monet、ILVR、LanteRn、DLR、Pearl、HyLaR 推进方法；What's Holding Back、LVR in Silence、Mechanistic Diagnostics 则指出 latent token 可能不承载视觉证据。

**还缺什么证据**：
需要可解释探针、latent-to-evidence 解码、causal mediation、任务无关迁移和反事实干预。

**下一步可检查的候选论文**：
LVR, Monet, ILVR, LanteRn, Pearl, What's Holding Back, Beyond Visual Memory。

## 视觉思维的最佳粒度是什么？

**为什么重要**：
不同任务需要不同表示：几何可能要线段/坐标，OCR 要 crop，地图要路径，生成要布局，web search 要 provenance。

**当前论文给出的线索**：
NV-CoT 用连续数值动作，SpecFlow 用频域压缩，Gen-VCoT 用 RGB 中间表示，PointVG-R 强调几何 grounding，IV-CoT 用隐式结构规划。

**还缺什么证据**：
需要按任务类型建立 representation-performance-cost map。

**下一步可检查的候选论文**：
NV-CoT, SpecFlow, Gen-VCoT, PointVG-R, IV-CoT。
