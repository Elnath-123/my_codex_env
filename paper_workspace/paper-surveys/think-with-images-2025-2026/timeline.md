# 时间线

## 2025-05：爆发点

- **OpenThinkIMG / DeepEyes / GRIT / VTool-R1 / Point-RFT / Chain-of-Focus / Active-o3**
  - 改变了什么：把 TWI 从概念变成可训练的 visual tool RL / RFT 问题。
  - 为什么重要：模型不再只生成 text CoT，而是在推理中选择看哪里、怎么变换图像、如何把视觉结果写回推理。
  - 仍未解决什么：最终答案 reward 是否能保证工具调用有因果价值。

- **Thinking with Generated Images / Visual Planning / T2I-R1 / GoT-R1**
  - 改变了什么：把 visual thought 从裁剪/缩放扩展为生成草图、布局、结构图或中间图像。
  - 为什么重要：为空间、几何、路径和生成任务提供比文本更自然的推理介质。
  - 仍未解决什么：生成图是否忠实，模型是否真的读取生成图。

## 2025-06 到 2025-08：路线扩张

- **TWI survey / VGR / MINT-CoT / PyVision / WebWatcher / Thyme / Simple o3**
  - 改变了什么：方向形成 taxonomy，并扩展到程序化工具、web deep research、interleaved visual-language reasoning。
  - 为什么重要：TWI 从单图视觉推理进入 agent 和 search/browsing 任务。
  - 仍未解决什么：长轨迹、多工具、多网页的评测和复现难度快速上升。

- **MM-BrowseComp / MMSearch-Plus**
  - 改变了什么：开始专门评估 multimodal browsing agent，要求跨文本与视觉证据检索。
  - 为什么重要：避免 deep research 只变成文本搜索能力的比赛。
  - 仍未解决什么：如何稳定地构建可复现的网页视觉环境。

## 2025-09 到 2025-12：latent 与 benchmark 成型

- **Latent Visual Reasoning / Monet / ILVR**
  - 改变了什么：提出在连续 latent 中承载视觉中间态，减少显式工具和生成图成本。
  - 为什么重要：为低延迟 TWI 提供可能路径。
  - 仍未解决什么：latent 是否真的包含可用视觉证据。

- **MathCanvas / VisualToolBench / MIRA / TIR-Bench / InSight-o3**
  - 改变了什么：评测开始关注生成式 visual CoT、工具增强感知/变换、agentic TWI、generalized visual search。
  - 为什么重要：把“会输出视觉轨迹”转为“能否完成必须用视觉中间态的任务”。
  - 仍未解决什么：过程真值和工具必要性仍难标注。

## 2026-01 到 2026-03：可靠性与纠错

- **ViEBench / Reliable TWI / DRIM / See It Say It Sorted**
  - 改变了什么：评估 grounded visual evidence，研究错误视觉 CoT 的纠错和鲁棒性。
  - 为什么重要：开始把 evidence faithfulness 放到和最终准确率同等重要的位置。
  - 仍未解决什么：如何把过程可靠性纳入训练 reward。

- **AgentVista / NV-CoT / Dynamic and Precise Visual Thoughts / LanteRn**
  - 改变了什么：真实场景 benchmark、连续视觉动作、动态 visual thought 插入、结构化 latent reasoning 同时推进。
  - 为什么重要：说明路线开始追求真实复杂度与计算效率。
  - 仍未解决什么：不同 visual thought 表示之间缺少统一对比协议。

## 2026-04 到 2026-06-27：诊断、内化、低成本

- **DLR / Pearl / HyLaR / UniVLR / DeepLatent / Latent Visual States**
  - 改变了什么：latent visual reasoning 密集迭代，强调 premise-conditioned embeddings、predictive embeddings、hybrid policy、parallel latent。
  - 为什么重要：显式图像思维的高成本逼迫社区探索内化路线。
  - 仍未解决什么：latent 的可解释性和因果有效性。

- **What's Holding Back / LVR in Silence / Mechanistic Diagnostics / Do Agents Benefit / Thinking Without Images / Visual-OPSD**
  - 改变了什么：多篇论文通过 ablation、反事实和蒸馏质疑显式工具或 latent 的实际贡献。
  - 为什么重要：这是方向成熟的信号，研究焦点从“能做”转向“为什么有效、何时必要”。
  - 仍未解决什么：还没有统一的 process-faithful training objective。

- **VisualNeedle / TVI-CoT / Optical Reasoning / Gen-VCoT / IV-CoT / PointVG-R**
  - 改变了什么：继续推进 active visual search、图像作为推理媒介、RGB 中间表示、隐式视觉 CoT 与精确几何 grounding。
  - 为什么重要：说明 TWI 正在从范式概念细化为不同任务的具体表示选择。
  - 仍未解决什么：成本、证据忠实性和通用性三者仍难兼得。
