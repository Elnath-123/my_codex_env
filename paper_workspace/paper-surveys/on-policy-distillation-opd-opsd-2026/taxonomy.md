# 技术路线

## 0. 统一问题表述

**核心假设**：  
OPD/OPSD 的共同形式是：先由当前或近期学生策略生成完整/部分 rollout，形成学生自己诱导的状态分布；再由 teacher、自教师、verifier、rubric、环境 hindsight 或 privileged context 在这些状态上给反馈；最后把反馈转成 token、step、trajectory、representation 或 policy-gradient-style 更新。

**典型符号**：

- `x`：prompt / 初始任务。
- `s_t = (x, y_{<t})`：学生已生成 prefix 形成的 autoregressive state。
- `pi_theta`：学生/当前 policy。
- `pi_T`：外部 teacher；OPSD 中常为同一模型在 privileged context 下的 teacher branch。
- `c+`：privileged context，例如参考答案、成功轨迹、visual crop、system policy、environment observation、memory skill。
- `D_state`：训练时实际采样到的状态分布。

关键不是某一个 KL 公式，而是四元组：

```text
state source x feedback source x reliability estimator x update router
```

## 1. State-distribution view：从 token loss 转向训练状态

**核心假设**：  
SFT、RL、OPD 的差别首先体现在 supervision 施加在哪些 state 上。SFT 通常在离线数据/teacher prefixes 上训练；RL 与 OPD 在当前 learner 的 prefix/trajectory 上训练。OPD 的收益来自把 teacher feedback 放到 learner 实际会到达的状态附近。

**典型方法**：

- 把 autoregressive prefix 视为 state。
- 比较 fixed teacher states、student-induced states、off-policy replay states。
- 分析 KL direction 与 prefix source 是否被不必要地绑定。

**代表论文**：

- `Post-Training is About States, Not Tokens: A State Distribution View of SFT, RL, and On-Policy Distillation`。
- `Decoupling KL and Trajectories: A Unified Perspective for SFT, DAgger, Offline RL, and OPD in LLM Distillation`。
- `A Formula-Driven Survey and Research Agenda for On-Policy Distillation`。

**优势**：  
提供解释力：为什么 OPD 可能超过一个 degraded teacher，为什么 SFT 会 retention loss，为什么 DAgger-style on-policy SFT 与 OPD 不是同一个东西。

**失败模式**：  
状态分布视角本身不告诉你 teacher feedback 是否可靠；如果学生 rollout 离 teacher 支持太远，on-policy 反而会把监督放在坏状态上。

**适用场景**：  
理解 post-training recipe、设计 OPD/RL/SFT 混合训练、判断是否需要 on-policy rollout。

## 2. Objective/stability：让 OPD estimator 可训练

**核心假设**：  
OPD 的 sampled-token reverse KL 或 log-ratio estimator 可能高方差、有偏、support-truncated，且会导致 length inflation、entropy collapse、KL agreement trap。稳定性不是附属工程，而是 OPD 成败的核心。

**典型方法**：

- adaptive target reformulation。
- TopK / stop-gradient surrogate。
- control variate baseline。
- trust-region / behavior blending。
- global normalization / bounded power transform。
- sign-consistency gating。
- RLVR teacher improvement 或 SFT warmup。

**代表论文**：

- `Stable On-Policy Distillation through Adaptive Target Reformulation`。
- `Demystifying OPD: Length Inflation and Stabilization Strategies`。
- `KL for a KL: OPD with Control Variate Baseline`。
- `Trust Region On-Policy Distillation`。
- `PowerOPD`。
- `SG-OPD`。
- `Stabilizing OPD for MLLM Reasoning with Global Normalization`。
- `Escaping the KL Agreement Trap in OPD`。

**优势**：  
把 OPD 从“小实验有效”推进到可重复 post-training recipe。

**失败模式**：  
不同稳定器可能互相替代，也可能只在特定 teacher/student/tokenizer/temperature 下有效；很多论文还缺少统一横向比较。

**适用场景**：  
长链推理、小模型强蒸馏、多模态 OPD、teacher-student divergence 大的场景。

## 3. Selective token / segment learning：dense signal 里只取可学部分

**核心假设**：  
OPD 的 teacher signal 在 token 之间不均匀：有些 token 是关键决策，有些只是 style/filler；有些 disagreement 可学习，有些 disagreement 来自 teacher/student support gap；越到后段 prefix 偏离越大，teacher target 越不可靠。

**典型方法**：

- token importance / rock tokens / evidence tokens。
- position-weighted OPD / IW-OPD。
- token teachability classifier。
- filter-then-reweight。
- blockwise policy-drift gating。
- path-conditioned divergence localization。
- contrastive evidence gating。

**代表论文**：

- `TIP: Token Importance in OPD`。
- `Cornerstones or Stumbling Blocks? Rock Tokens in OPD`。
- `When Are Teacher Tokens Reliable? Position-Weighted OPSD`。
- `Not All Disagreement Is Learnable: Token Teachability in OPD`。
- `On the Position Bias of OPD`。
- `Finding the Evidence: Discovering Decision-Supporting Tokens for OPD`。
- `Filter, Then Reweight`。
- `Blockwise Policy-Drift Gating`。
- `V-Zero`。

**优势**：  
直接针对 OPD 中最普遍的错觉：信号密集不代表每个 token 都应该同权训练。

**失败模式**：  
选择器可能过拟合当前 benchmark；过强筛选可能降低 exploration 和多样性。

**适用场景**：  
长推理、数学 reasoning、多模态细粒度 evidence、agent action span。

## 4. Horizon control：partial rollout、early stop 与 adaptive window

**核心假设**：  
full rollout 既贵又不一定最有用。后段 token 常处于 teacher-student gap 更大的状态，teacher supervision fidelity 会衰减；在训练预算固定时，应该把计算和梯度给更可学的 prefix/window。

**典型方法**：

- reasoning prefix distillation。
- early stopping rollout。
- adaptive windows。
- prefix-guided golden trajectory mining。
- near-future guidance。
- partial rollout 与 full rollout 混合。

**代表论文**：

- `Fast and Effective OPD from Reasoning Prefixes`。
- `Less is More: Early Stopping Rollout for OPD`。
- `ADWIN: Adaptive Windows for Horizon-Aware OPD`。
- `Are Full Rollouts Necessary for OPD?`。
- `Prefix-Guided OPD`。
- `Bridging Reasoning Trajectories via Near-Future Guidance`。

**优势**：  
降低生成成本，减少后段噪声和长度膨胀。

**失败模式**：  
如果任务的关键错误发生在后段或跨 turn 才显现，过短 horizon 会错过 credit source。

**适用场景**：  
长 CoT、预算受限 OPD、teacher API 成本高、训练 rollout 很长的任务。

## 5. OPSD：privileged self-teacher 与 self-evolution

**核心假设**：  
同一模型在 privileged context 下可以比普通 context 下更强，因此可以当自己的 teacher。privileged context 可以是答案、参考 trace、正确 sibling rollout、rubric、hindsight observation、visual crop、policy/constitution、skill memory。

**典型方法**：

- teacher branch sees `c+`，student branch 不看 `c+`。
- 在 student rollouts 上最小化 teacher/student divergence。
- 用 teacher exposure、uncertainty、position、contrastive signal 或 reward anchor 调节 teacher target。

**代表论文**：

- `Self-Distilled Reasoner`。
- `Self-Distilled RLVR`。
- `Self-Distillation Zero`。
- `PAINT`。
- `Adaptive Teacher Exposure`。
- `Respecting Self-Uncertainty`。
- `RLCSD`。
- `On-Policy Self-Distillation with Sampled Demonstrations Reduces Output Diversity`。

**优势**：  
不依赖外部大 teacher，显存/成本更低；能把 reference answer、environment feedback 或 own successful traces 转成 dense token signal。

**失败模式**：  
PI 如果是实例特异答案，student 无法在测试时恢复，只能学边际分布；sampled demonstration 可能压缩 functional diversity；teacher branch 可能泄漏答案或诱导 shortcut。

**适用场景**：  
有可验证答案/成功轨迹/反馈但没有外部 teacher 的 reasoning、long context、safety、search、agent 任务。

## 6. Context / privilege internalization

**核心假设**：  
很多能力不是“模型完全不会”，而是需要额外上下文或工具才能表现出来。OPD/OPSD 可以把训练时可用、推理时昂贵或不可用的 privilege 内化到参数里。

**典型方法**：

- context distillation：teacher 看长上下文/系统提示，student 不看。
- visual privilege：teacher 看 crop、bounding box、visual thought、positive evidence view。
- safety privilege：teacher 看 constitution/policy。
- memory privilege：teacher 看 hindsight reflection 或 skill。

**代表论文**：

- `On-Policy Context Distillation for Language Models`。
- `EDGE-OPD`。
- `When Context Returns`。
- `Constitutional On-Policy Safe Distillation`。
- `Vision-OPD`。
- `ViCuR`。
- `Visual-OPSD`。
- `Thinking Without Images`。

**优势**：  
减少推理时工具/上下文开销，把 test-time scaffold 变成 model capability。

**失败模式**：  
当 context 在推理时重新出现，模型可能发生依赖冲突；多模态里 teacher 可能借文本答案 shortcut，而不是教视觉 grounding。

**适用场景**：  
系统提示内化、安全对齐、长上下文压缩、视觉 crop/tool 内化、agent memory consolidation。

## 7. Agentic OPD/OPSD：turn、step、action、skill 级 credit assignment

**核心假设**：  
agent 训练的核心瓶颈不是最终有没有 reward，而是 reward 如何分配到中间的观察、动作、工具调用、检索、记忆读写和反思。OPD/OPSD 是把“完成后的 hindsight”转回局部 decision state 的机制。

**典型方法**：

- RL 主 objective + OPSD gated auxiliary。
- 将 trajectory 分解为 action-centered step segment。
- 用 next observation 做 local hindsight diagnosis。
- 从 completed trajectory 抽取 hierarchical skill。
- 对多轮 turn-level teacher intervention 做 curriculum。
- GUI grounding 中把坐标/box privilege 转成 token-level spatial supervision。

**代表论文**：

- `Self-Distilled Agentic Reinforcement Learning`。
- `Search-E1`。
- `StepOPSD`。
- `HERO`。
- `OPD-Evolver`。
- `SAGE-OPD`。
- `OPID`。
- `GUI-SD`。
- `GAPD`。
- `TCOD`。

**优势**：  
比纯 RLVR 更有局部 credit；比纯 SFT 更贴近 agent 自己会遇到的状态；适合成功稀少、轨迹长、工具返回复杂的任务。

**失败模式**：  
hindsight 与原 decision context 不对齐会误导 teacher；step segmentation 和 skill extraction 质量决定上限；benchmark 之间差异大。

**适用场景**：  
ALFWorld、WebShop、Search-QA、GUI grounding、task-oriented dialogue、tool-use、memory/self-evolving agent。

## 8. Multimodal、generation 与 VLA/robotics

**核心假设**：  
OPD/OPSD 不只适用于文本 token；凡是有 learner-generated trajectory 和 teacher/privileged feedback 的场景都能迁移。但多模态和行动模型需要把视觉 evidence、动作状态和连续控制结构纳入 credit。

**典型方法**：

- MLLM teacher 看 crop / visual cue / visual thought。
- VLM/VLA 用 on-policy bridge 连接 offline SFT 与 online RL。
- diffusion/flow 用 on-policy map/score distillation。
- video/interactive generation 用 improved OPD 加速。

**代表论文**：

- `Video-OPD`。
- `Vision-OPD`。
- `V-Zero`。
- `Seeing Before Reasoning / ViGOS`。
- `Visual-OPSD`。
- `Flow-OPD`。
- `AnyFlow`。
- `Data-Efficient AR-to-Diffusion LMs via OPD`。
- `VLA-OPD`。

**优势**：  
能把外部视觉操作、生成路径或行动 scaffold 内化，降低推理成本。

**失败模式**：  
多模态 teacher 很容易通过文本 shortcut 传答案；连续动作和视觉局部 evidence 的监督单元尚未统一。

**适用场景**：  
fine-grained visual reasoning、GUI/VLM grounding、video generation、image generation agents、VLA/robotics。

## 9. Systems constraints：black-box、cross-tokenizer、async 与 logit-free OPD

**核心假设**：  
真实部署中 teacher 往往是 black-box、不同 tokenizer、API 有延迟，或者不能返回 logits。OPD 如果要成为工业 post-training recipe，必须从 white-box same-tokenizer 假设中走出来。

**典型方法**：

- verbal/rubric feedback 替代 logits。
- speculative verification 做 logit-free OPD。
- cross-tokenizer alignment / lost supervision recovery。
- asynchronous generation 与 stale rollout 容忍。
- near-policy / selective packing 提升吞吐。

**代表论文**：

- `SODA`。
- `Rubric-based OPD`。
- `OmniOPD`。
- `OVD`。
- `SimCT`。
- `Breaking the Tokenizer Barrier`。
- `AsyncOPD`。
- `Near-Policy`。

**优势**：  
贴近 API teacher、异构模型蒸馏和生产训练管线。

**失败模式**：  
黑盒反馈的密度和精度有限；cross-tokenizer 的 token-level credit 容易丢失；staleness 可能重新引入 off-policy drift。

**适用场景**：  
企业模型压缩、闭源 teacher distillation、跨模型族迁移、异步大规模生成训练。
