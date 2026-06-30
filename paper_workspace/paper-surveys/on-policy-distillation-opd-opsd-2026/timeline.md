# 时间线

## 2025-12

- **Agentic / multimodal OPD 开始进入长轨迹场景**：
  - 代表：`GTR-Turbo: Merged Checkpoint is Secretly a Free Teacher for Agentic VLM Training`、`LiveTalk: Real-Time Multimodal Interactive Video Diffusion via Improved OPD`。
  - 改变了什么：OPD 不再只是 LLM reasoning 的 teacher-student token matching，而开始服务多轮 VLM agent、实时视频生成等需要降低推理/交互成本的任务。
  - 为什么重要：这些工作预示了 2026 年 agentic OPD 的核心问题：稀疏 reward、长轨迹、teacher feedback 成本。
  - 仍未解决什么：大多仍是任务定制 recipe，尚未抽象出统一 credit assignment 框架。

## 2026-01

- **Stable OPD 与 OPSD 的概念成型**：
  - 代表：`Stable OPD through Adaptive Target Reformulation`、`OVD: On-policy Verbal Distillation`、`Self-Distilled Reasoner`。
  - 改变了什么：`Self-Distilled Reasoner` 明确提出 OPSD：一个模型在普通 context 下做 student，在 privileged context 下做 teacher，在 student rollouts 上蒸馏。
  - 为什么重要：OPSD 把 OPD 从“需要外部强 teacher”的设定扩展为“模型可以利用答案、reference trace 或反馈教自己”。
  - 仍未解决什么：privileged information 是否真的能被无 PI 的 student 内化，还是只是答案泄漏，尚不清楚。

- **多预算/可控 reasoning 与 on-policy exploration**：
  - 代表：`ORBIT: On-policy Exploration-Exploitation for Controllable Multi-Budget Reasoning`。
  - 改变了什么：OPD/online post-training 开始关注 reasoning length、budget 和推理成本。
  - 为什么重要：后续 length inflation、pass@k、多样性问题都与 budget 控制相关。

## 2026-02

- **Context distillation 与 generalized OPD**：
  - 代表：`On-Policy Context Distillation for Language Models`、`Learning beyond Teacher: Generalized OPD with Reward Extrapolation`、`Fast and Effective OPD from Reasoning Prefixes`。
  - 改变了什么：OPD 被用于把 context/hint 内化到参数中，并开始探索是否能超过 teacher。
  - 为什么重要：OPD 的目标从“复刻 teacher”变为“在 learner state 上利用 teacher/feedback 改进 policy”。
  - 仍未解决什么：reward extrapolation 的稳定边界，以及 context 回到推理输入时的鲁棒性。

- **多模态后训练进入 OPD**：
  - 代表：`Video-OPD`。
  - 改变了什么：Temporal video grounding 等 MLLM 任务开始用 OPD 替代纯 RLVR 的稀疏 reward。
  - 为什么重要：多模态 OPD 后续会迅速发展成 evidence/crop/visual-thought internalization。

## 2026-03

- **失败模式与 empirical recipes 出现**：
  - 代表：`Entropy-Aware OPD`、`Scaling Reasoning Efficiently via Relaxed OPD`、`Revisiting OPD: Empirical Failure Modes and Simple Fixes`。
  - 改变了什么：研究重点从“OPD 有效”转向“OPD 何时不稳、为什么不稳”。
  - 为什么重要：为 4-6 月的 position bias、teacher fidelity decay、trust-region、filter/gating 铺路。

- **VLA / speech / agentic extension**：
  - 代表：`VLA-OPD`、`X-OPD`、`Nemotron-Cascade 2`。
  - 改变了什么：OPD 被接入 VLA、speech LLM、multi-domain post-training pipelines。
  - 为什么重要：说明 OPD 的抽象不是语言专属，而是 learner trajectory + privileged feedback。

## 2026-04

- **综述化：OPD 成为独立研究方向**：
  - 代表：`A Survey of OPD for LLMs`。
  - 改变了什么：OPD 被系统归纳为 objective functions、signal sources、training dynamics 三轴。
  - 为什么重要：方向开始从零散 recipe 变成有共识术语的研究版图。

- **OPSD 与 RLVR 的关系被重新审视**：
  - 代表：`Self-Distilled RLVR`、`Self-Distillation Zero`。
  - 改变了什么：纯 OPSD 的信息泄漏和长期不稳定被明确指出；更合理的路线是让 RLVR/outcome reward 锚定方向，OPSD 提供 token-level modulation。
  - 为什么重要：这直接影响 agentic 方向后来的 SDAR、StepOPSD、OPID 等设计。

- **长度、token importance、multi-turn curriculum 被提出**：
  - 代表：`Demystifying OPD`、`TIP`、`TCOD`、`OPSDL`。
  - 改变了什么：dense token supervision 被拆成位置、重要性、长上下文、多轮 turn 等不同维度。
  - 为什么重要：OPD 的优化颗粒度从整条 rollout 开始下沉到 token/turn。

## 2026-05

- **5 月成为 OPD/OPSD 爆发期**：
  - 代表：`The Many Faces of OPD`、`Uni-OPD`、`Asymmetric OPD`、`SCOPE`、`Hybrid Policy Distillation`。
  - 改变了什么：大量论文尝试统一、拆解或修补 OPD recipe。
  - 为什么重要：方向从“做一个 OPD 方法”转向“诊断 OPD 的失效边界”。

- **state distribution 与 KL/trajectory 解耦成为理论主线**：
  - 代表：`Decoupling KL and Trajectories`、`Post-Training is About States, Not Tokens`。
  - 改变了什么：SFT/RL/DAgger/OPD 可以用 prefix source 与 KL direction 两轴统一。
  - 为什么重要：解释了为什么 OPD 不是简单的 token imitation，也不是普通 RL。

- **selective OPD 成为主流修复策略**：
  - 代表：`Teacher Tokens Reliable?`、`Token Teachability`、`Early Stopping Rollout`、`ADWIN`、`Filter Then Reweight`、`Trust Region OPD`、`OPD+`。
  - 改变了什么：训练从 full-trace uniform KL 转向选择 trajectory、选择 token、选择 window、选择 teacher signal。
  - 为什么重要：这是 OPD 成熟化的标志：承认 dense supervision 里有大量不可学/不可靠成分。

- **agentic OPSD 起飞**：
  - 代表：`GUI-SD`、`Search-E1`、`Self-Distilled Agentic RL`、`StepOPSD`、`MAIGO`、`GAPD`。
  - 改变了什么：OPSD 被用于 GUI 坐标、search-augmented QA、ALFWorld/WebShop、task dialogue 等多轮环境。
  - 为什么重要：agentic 任务把 OPD 的 credit unit 从 token 推向 step/action/turn。

- **多模态 evidence internalization 成形**：
  - 代表：`Vision-OPD`、`Visual-Advantage OPD`、`Flow-OPD`。
  - 改变了什么：teacher 的 privilege 从答案/trace 扩展到 crop、visual cue、生成路径、flow map。
  - 为什么重要：多模态 OPD 开始关心“模型是否真的学会看 evidence”。

## 2026-06

- **机制诊断深入到几何、位置和证据 token**：
  - 代表：`On the Geometry of OPD`、`Dense Supervision, Sparse Updates`、`On the Position Bias of OPD`、`Finding the Evidence`。
  - 改变了什么：OPD 被分析为 parameter-space regime、subspace locking、position reliability 和 decision-support token。
  - 为什么重要：为后续设计提供诊断指标，而不是只靠 benchmark accuracy。

- **systems constraints：异构、黑盒、异步**：
  - 代表：`OmniOPD`、`Breaking the Tokenizer Barrier`、`AsyncOPD`、`Blockwise Policy-Drift Gating`。
  - 改变了什么：OPD 开始摆脱 white-box same-tokenizer 假设，并考虑 stale rollout。
  - 为什么重要：这是工业化必须跨过的门槛。

- **agentic internalization 进入 memory/skill/evolution**：
  - 代表：`HERO`、`OPD-Evolver`、`SAGE-OPD`、`OPID`。
  - 改变了什么：agentic OPD 不再只修正动作，而是学习如何利用经验、写 memory、抽取 skill、在多轮中选择 intervention。
  - 为什么重要：这把 OPD 从“训练后模型会答题”推进到“训练后 agent 会从自己的经验中演化”。

- **多模态 OPSD 强调 shortcut-resilience 与效率**：
  - 代表：`ViGOS`、`Visual-OPSD`、`V-Zero`。
  - 改变了什么：teacher privilege 必须视觉接地；visual thought/tool/crop 可以被内化，带来推理加速。
  - 为什么重要：多模态 OPSD 的意义不是省 token，而是把外部视觉操作变成内部能力。

- **OPSD 多样性风险被明确提出**：
  - 代表：`On-Policy Self-Distillation with Sampled Demonstrations Reduces Output Diversity`。
  - 改变了什么：pass@1 之外，pass@k、多样性、coverage 成为评价 OPD/OPSD 的必要指标。
  - 为什么重要：很多 OPD 方法可能提高平均正确率，却损害探索和多解覆盖。
