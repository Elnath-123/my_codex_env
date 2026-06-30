# 阅读顺序

## 快速路线：两小时建立地图

1. `Self-Distilled Reasoner: On-Policy Self-Distillation for Large Language Models`  
   建立 OPSD 基本设定：student rollout + privileged self-teacher + per-token divergence。

2. `A Survey of On-Policy Distillation for Large Language Models`  
   快速熟悉 objective、signal source、training dynamics 三轴。

3. `The Many Faces of On-Policy Distillation: Pitfalls, Mechanisms, and Fixes`  
   理解 OPD/OPSD 不是无脑有效，尤其注意 PI 类型和 teacher-student mismatch。

4. `Post-Training is About States, Not Tokens`  
   把 OPD 从 loss recipe 提升到 state-distribution 视角。

5. `Self-Distilled Agentic Reinforcement Learning` 或 `HERO`  
   看 OPD/OPSD 如何进入 agentic multi-turn credit assignment。

## 深入路线：机制优先

1. `Decoupling KL and Trajectories`  
   先把 prefix source 与 KL direction 解耦，建立 SFT / DAgger / offline-RL-style distillation / OPD 四象限。

2. `Post-Training is About States, Not Tokens`  
   继续强化 state distribution 视角。

3. `A Formula-Driven Survey and Research Agenda for OPD`  
   用公式化 taxonomy 看 temporal credit、vocabulary routing、support choices。

4. `On the Geometry of OPD` 与 `Dense Supervision, Sparse Updates`  
   理解 OPD 在参数空间中的 subspace locking 和 sparse update。

5. `On the Position Bias of OPD`、`Not All Disagreement Is Learnable`、`Finding the Evidence`  
   进入 token/position/evidence 级 reliability。

6. `Escaping the KL Agreement Trap`、`PowerOPD`、`Trust Region OPD`、`Blockwise Policy-Drift Gating`  
   看稳定性修复路线。

## OPSD 专线

1. `Self-Distilled Reasoner`  
   OPSD 的起点。

2. `Self-Distilled RLVR`  
   读反例和修正：为什么纯 OPSD 会有 information leakage，为什么 RL reward anchor 很重要。

3. `Adaptive Teacher Exposure`、`Position-Weighted OPSD`、`RLCSD`  
   看 self-teacher signal 如何加权。

4. `On-Policy Self-Distillation with Sampled Demonstrations Reduces Output Diversity`  
   看 OPSD 的 hidden cost：pass@k 和多样性。

5. `OPSD Compresses What RLVR Teaches`、`Internalize the Temperature`  
   看 OPSD 作为 post-RL compaction / policy reheater 的定位。

## Agentic 路线

1. `Self-Distilled Agentic Reinforcement Learning`  
   学会 RL 主干 + gated OPSD auxiliary 的思路。

2. `StepOPSD`  
   关注 agent step/action segment 而不是整条字符串。

3. `HERO`  
   学习如何把 environment observation hindsight 转成局部 turn diagnosis。

4. `Search-E1`  
   看 search-augmented agent 如何用自己的 sibling successful trajectory 做 privileged context。

5. `OPD-Evolver`  
   看 memory read/use/write/maintain 如何通过 OPD 内化成 self-evolution 能力。

6. `OPID`  
   看 trajectory hindsight 如何被抽象成 hierarchical skill。

7. `GUI-SD` 与 `Trust the Right Teacher`  
   看坐标/视觉 GUI grounding 中的 spatial privileged teacher。

## Multimodal 路线

1. `Vision-OPD`  
   crop teacher -> full-image student 的 regional-to-global self-distillation。

2. `Seeing Before Reasoning / ViGOS`  
   了解多模态 OPSD 的 shortcut 问题。

3. `Visual-OPSD`  
   看 visual thought 生成路径如何蒸馏到 text pathway，并带来推理加速。

4. `V-Zero`  
   看 answer-label-free OPD 和 contrastive evidence gating。

5. `Video-OPD`、`Flow-OPD`、`AnyFlow`  
   如果关心生成模型，再看视频/flow/diffusion 里的 on-policy distillation。

## 为什么这样排序

先读 OPSD 起点，是因为 OPD/OPSD 在 2026 年的很多论文都默认读者已经知道“privileged teacher on student rollouts”这个设定。随后读 survey 和 failure paper，可以避免把 OPD 当成万能 recipe。接着读 state-distribution 与 KL/trajectory 解耦，是为了建立一个更稳的坐标系：很多争论其实不是 loss 的争论，而是 state source、feedback source 和 update router 的组合不同。最后按兴趣进入 agentic 或 multimodal，因为这两条线引入了新的 credit 单元和新的 shortcut 风险。
