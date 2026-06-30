# OPD / OPSD 调研：On-Policy Distillation 从后训练到 Agentic 任务

> **时间范围**：2025-12-01 至 2026-06-27  
> **更新日期**：2026-06-28  
> **范围说明**：覆盖 LLM post-training、reasoning/RLVR、多模态/VLM、长上下文、安全对齐、GUI/search/tool-use/multi-turn agents、VLA/robotics 与生成模型中机制相近的 OPD/OPSD 工作；只简要记录医学、电力、蛋白、金融/法律等过度垂直场景，不作为主线展开。  
> **检索方式**：以 arXiv 为主，检索 `"on-policy distillation"`、`"on-policy self-distillation"`、`"OPD" AND "distillation"`、`"OPSD"`、`"on-policy context distillation"` 等关键词，并对 title/abstract 做二次筛选。共筛到约 241 个候选，其中核心/相关 OPD、OPSD、agentic、multimodal 论文约 170 个；本笔记重点展开其中约 80 篇。

## 一句话定义

OPD 是把监督放到“当前学生策略自己访问到的状态/前缀/轨迹”上的蒸馏范式：学生先 rollout，教师或自教师在这些学生诱导的 context 上给 token、step、trajectory 或 representation 级反馈，再更新学生。OPSD 是 OPD 的自蒸馏变体：同一个模型在不同上下文角色下同时做 student 和 privileged teacher，例如 teacher 能看参考答案、成功轨迹、视觉 crop、环境 hindsight、rubric、policy/constitution、memory skill，而部署时 student 只看普通输入。

## 为什么这个方向重要

传统 SFT / sequence KD 的问题是训练状态与推理状态错位：训练时学生只看干净 teacher prefix，推理时却必须从自己的错误 prefix 继续生成。RLVR 解决 on-policy 问题，但 reward 通常稀疏，长链推理和多轮 agent 会遭遇严重 credit assignment。OPD/OPSD 的吸引力正在于它试图同时拿到两件东西：on-policy state distribution 和 dense supervision。

2026 年上半年的新变化是：大家不再把 OPD 当作“reverse KL on student rollouts”这么简单的 recipe，而是在拆开四个问题：

1. **状态从哪里来**：固定数据、teacher prefix、student prefix、recent/stale student rollout、partial rollout、multi-rollout、turn/step/action segment。
2. **反馈从哪里来**：white-box teacher logits、black-box verbal/rubric feedback、verifier/outcome reward、privileged self-teacher、visual crop、successful sibling trajectory、环境 observation hindsight、memory skill。
3. **反馈是否可靠**：teacher-student prefix gap、后段 token teacher fidelity decay、position bias、token teachability、KL agreement trap、privileged information leakage、shortcut learning、多样性坍缩。
4. **梯度怎么路由**：full-token KL、sampled-token estimator、control variate、trust region、power transform、global normalization、filter-then-reweight、token/step/turn gating、advantage shaping、representation distillation。

这使 OPD 成为一个连接 SFT、DAgger、RLVR、context distillation、agent memory/internalization 与 post-training systems 的中间层范式。

## 脉络总览

**2025-12 到 2026-01：从“on-policy KD”到明确的 OPSD。**  
早期的应用包括 agentic VLM、实时视频生成和一些机器人/控制中的 policy distillation；LLM 方向很快出现 `Stable OPD`、`OVD` 和 `Self-Distilled Reasoner`。其中 `Self-Distilled Reasoner` 基本确立了 OPSD 的标准设定：同一模型的 teacher 分支看到 verified trace / privileged information，student 分支只看问题，在 student rollouts 上做 per-token divergence。

**2026-02 到 2026-03：OPD 被接到 context distillation、prefix distillation、failure analysis 和 VLA。**  
`On-Policy Context Distillation` 把“训练时有上下文、推理时无上下文”的 internalization 问题纳入 OPD；`Fast and Effective OPD from Reasoning Prefixes`、`Relaxed OPD`、`Revisiting OPD` 等开始讨论 full rollout 是否必要、loss/teacher/entropy 如何影响稳定性。VLA-OPD、speech X-OPD 等工作说明 OPD 正在从纯文本扩展到行动/感知模型。

**2026-04：综述化与机制化。**  
`A Survey of OPD for LLMs` 给出 objective/signal/training dynamics 三轴；`Self-Distilled RLVR` 指出单纯 OPSD 可能因为 information leakage 和不对称条件导致长期训练不稳；`Rethinking OPD`、`Demystifying OPD`、`TIP`、`OPSDL`、`TCOD` 等开始将失败模式具象为长度膨胀、token importance、长上下文、多轮 temporal curriculum 等问题。

**2026-05：爆发期。**  
5 月的工作几乎把 OPD/OPSD 的问题空间拆完一遍：state distribution 视角、KL/trajectory 解耦、teacher token 可靠性、token teachability、position/early-stop/adaptive windows、black-box/logit-free/cross-tokenizer、multi-rollout、trust-region、OPD+ advantage、GUI/search/tool agents、Vision-OPD、StepOPSD、Search-E1、Self-Distilled Agentic RL 等。这个阶段的关键词是：**选择性蒸馏** 与 **credit localization**。

**2026-06：稳定性、工业约束与 agentic internalization。**  
6 月出现更多“工程可用性”和“机制诊断”工作：cross-tokenizer OPD、logit-free OmniOPD、AsyncOPD、PowerOPD、global normalization、geometry/subspace locking、position bias、blockwise policy-drift gating、evidence token discovery。Agentic 侧出现 HERO、OPD-Evolver、SAGE-OPD、OPID 等，把环境 hindsight、memory skill、multi-turn intervention 作为 privileged feedback 源。

## 技术路线

| 路线 | 核心想法 | 代表论文 | 优势 | 局限 |
|---|---|---|---|---|
| State-distribution view | 后训练不只看 token loss，而看 supervision 施加在哪些 learner-induced states 上 | `Post-Training is About States, Not Tokens`, `Decoupling KL and Trajectories`, `Formula-Driven Survey` | 统一 SFT/RL/DAgger/OPD，解释为何 OPD 可超过弱 teacher | 目前多为小规模或概念分析，缺少大规模统一 benchmark |
| 稳定 OPD objective | 降低 sampled-token OPD 的方差、偏差、长度膨胀和 KL 局部陷阱 | `Stable OPD`, `Demystifying OPD`, `KL for a KL`, `Trust Region OPD`, `PowerOPD`, `SG-OPD`, `Global Normalization` | 让 OPD 从 demo recipe 走向可训练系统 | 许多方法彼此重叠，缺少共同消融协议 |
| Selective / gated token learning | 只学习 reliable、teachable、decision-supporting、prefix-compatible 的 token/segment | `TIP`, `Rock Tokens`, `Token Teachability`, `Position Bias`, `Finding the Evidence`, `Filter Then Reweight`, `Blockwise Policy-Drift Gating` | 直接解决 dense supervision 中的“假密集”问题 | 选择器本身可能引入偏差，且任务迁移性未定 |
| Partial rollout / horizon control | 不必总是完整 rollout；用 early stop、adaptive window、prefix guidance、near-future guidance 降低成本和后段噪声 | `Are Full Rollouts Necessary?`, `Early Stopping Rollout`, `ADWIN`, `Prefix-Guided OPD`, `Near-Future Guidance` | 提升训练效率，缓解后段 teacher fidelity decay | 对长推理与 multi-turn agent 的最优 horizon 仍未知 |
| OPSD privileged self-teacher | 同一模型在 privileged context 下提供 dense target，student 在普通 context 下学习 | `Self-Distilled Reasoner`, `Self-Distilled RLVR`, `PAINT`, `Adaptive Teacher Exposure`, `RLCSD`, `On-Policy Self-Distillation with Sampled Demonstrations Reduces Output Diversity` | 降低外部 teacher 成本，可利用答案、成功轨迹、rubric、环境反馈 | 容易发生 PI leakage、边际化失败、多样性坍缩 |
| Context / privilege internalization | 把推理时昂贵或不可用的上下文、工具、视觉 crop、system prompt、policy/rubric 内化到参数 | `On-Policy Context Distillation`, `EDGE-OPD`, `When Context Returns`, `Vision-OPD`, `Visual-OPSD`, `Constitutional OP Safe Distillation` | 让 test-time 不再依赖外部 hint/tool/crop，同时保持 on-policy | 可能学 shortcut；context 一旦回到 prompt，模型可能退化或依赖冲突 |
| Agentic OPD/OPSD | 用 step/turn/action/memory/skill 作为 credit 单元，解决多轮 agent 的稀疏 reward | `Self-Distilled Agentic RL`, `Search-E1`, `StepOPSD`, `HERO`, `OPD-Evolver`, `SAGE-OPD`, `OPID`, `GUI-SD` | 和 RLVR 互补，尤其适合长轨迹、工具调用、GUI、search agent | 需要环境日志、turn segmentation、hindsight 构造，benchmark 分散 |
| Multimodal / generative / VLA | 将 OPD/OPSD 用于 VLM/MLLM、视频、diffusion/flow、AR-to-DLM、VLA/robotics | `Video-OPD`, `Vision-OPD`, `V-Zero`, `ViGOS`, `Visual-OPSD`, `Flow-OPD`, `AnyFlow`, `VLA-OPD` | 把“看 crop / 生成 visual thought / 操作工具”的能力蒸馏成普通推理 | 视觉 evidence 的 privileged teacher 很容易给文本 shortcut |
| Systems constraints | OPD 不再默认 white-box 同 tokenizer：black-box、verbal/rubric、logit-free、cross-tokenizer、async/stale rollout | `SODA`, `Rubric-based OPD`, `OmniOPD`, `Breaking the Tokenizer Barrier`, `AsyncOPD`, `Near-Policy` | 接近真实工业部署条件 | 黑盒反馈精度、staleness 容忍度和分布漂移边界还不清楚 |

## 关键 insight

**1. OPD 的本质是 state distribution，不是 token loss。**  
`Post-Training is About States, Not Tokens` 明确把 SFT 看成 fixed dataset state fitting，把 RL 看成 reward-guided on-policy learning，把 OPD 看成 teacher-guided on-policy learning。这个视角解释了为什么 OPD 有时可以超过 teacher：不是学生神秘地“学会更多”，而是 teacher 的监督被施加到了 student 自己能到达的局部状态上，训练状态更贴近推理状态。

**2. Dense supervision 不等于可靠 supervision。**  
2026 年大部分机制论文都在修正这个误区。后段 token 的 teacher feedback 往往变差；某些 token disagreement 不可学习；KL agreement 可能只是在坏 prefix 上“局部同意”；prefix failure 会让 dense token loss 把概率推向不该推的区域。于是位置加权、teachability、evidence token、filter-then-reweight、blockwise gating、early stop/adaptive window 变成主线。

**3. OPSD 的成败取决于 privileged information 的类型。**  
`The Many Faces of OPD` 和 `Self-Distilled RLVR` 都指出：如果 PI 是共享 latent rule（系统提示、安全原则、风格规范、视觉区域选择策略、工具使用 skill），OPSD 更可能内化；如果 PI 是每道题的实例特异答案/完整推理，student 在无 PI 测试时可能只学到边际分布，甚至产生 information leakage 或训练坍缩。后续的 adaptive teacher exposure、rubric-conditioned、hindsight diagnosis、skill extraction 本质上都在让 PI 更“可内化”。

**4. RLVR 与 OPD/OPSD 正在合流，而不是互相替代。**  
早期叙事常把 OPD 当作 RLVR 替代品：不用 sparse reward，也不用高方差 policy gradient。但 2026 年的 agentic 工作更保守也更成熟：保留 RL/outcome reward 作为环境锚点，让 OPSD 做 dense shaping 或 gated auxiliary。`Self-Distilled Agentic RL`、`RLSD`、`StepOPSD`、`OPID` 都是这个方向。

**5. Agentic OPD 的单位从 token 变成 turn/step/action/skill。**  
普通 reasoning 里一个 rollout 是一串 token；agentic setting 里一个 rollout 是观察、动作、工具返回、状态转移、记忆读写的交错序列。直接对整条字符串做 KL 会掩盖因果结构。因此 StepOPSD 用 action-centered step segment，HERO 用 next observation hindsight，OPID 用 hierarchical skill，OPD-Evolver 用 memory read/use/write/maintain 四类能力。

**6. Multimodal OPD 的难点是避免视觉 shortcut。**  
Vision-OPD 通过 crop teacher 内化细粒度视觉证据，Visual-OPSD 把视觉 thought 的知识蒸馏进 text pathway，V-Zero 甚至不使用 answer label，而用 positive/negative evidence view 的 contrastive gate。但 ViGOS 等论文提醒：如果 privileged teacher 主要靠文本答案给信号，MLLM 可能绕过图像，形成 shortcut。因此多模态 OPD 的核心不只是 dense token signal，而是 evidence-grounded teacher construction。

**7. 评价指标必须包含多样性、校准和 pass@k。**  
`On-Policy Self-Distillation with Sampled Demonstrations Reduces Output Diversity` 说明 OPSD 可以提高 pass@1，却让 pass@k 曲线变平。`Illusion of Certainty` 等校准论文也提醒 OPD 可能提升能力但损害不确定性表达。只报平均准确率会高估 OPD/OPSD 的收益。

## 关键论文

**地图与综述**

- `A Survey of On-Policy Distillation for Large Language Models`：按 objective、signal source、training dynamics 组织 OPD。
- `A Brief Overview: On-Policy Self-Distillation in LLMs`：简要定义 OPSD，并强调外部 teacher 成本与显存优势。
- `A Formula-Driven Survey and Research Agenda for OPD`：把 OPD 写成 feedback-to-update 问题，区分 temporal credit、vocabulary routing、support choices。

**机制与理论**

- `Decoupling KL and Trajectories`：把 prefix source 与 KL direction 解耦，得到 SFT、DAgger-style on-policy SFT、offline-RL-style distillation、OPD 四象限。
- `Post-Training is About States, Not Tokens`：提出 state-distribution view，是理解 OPD 的关键。
- `On the Geometry of OPD` / `Dense Supervision, Sparse Updates`：说明 OPD 在参数空间里不是简单介于 SFT 与 RLVR，而有低维 subspace locking 和 sparse update 特征。
- `On the Position Bias of OPD`：证明 token 位置的 teacher reliability 不均匀，前段通常更有价值。

**失败模式与修复**

- `The Many Faces of OPD`：系统比较 OPD/OPSD 什么时候有效、什么时候失效。
- `Demystifying OPD`：关注 length inflation。
- `Your Teacher Can't Help You Here`：提出 supervision fidelity decay。
- `Escaping the KL Agreement Trap`：指出低 KL 不一定代表 teacher 正在提供有效方向。
- `Not All Disagreement Is Learnable`：提出 token teachability。
- `Filter, Then Reweight`、`Blockwise Policy-Drift Gating`、`PowerOPD`、`Trust Region OPD`、`OmniOPD`：分别从筛选、drift gating、bounded transform、trust region、logit-free verification 修复训练不稳。

**OPSD 与 self-evolution**

- `Self-Distilled Reasoner`：OPSD 的代表性起点。
- `Self-Distilled RLVR`：指出纯 OPSD 的 information leakage 风险，主张把 self-distillation 作为 RLVR 的 token-level modulation。
- `Adaptive Teacher Exposure`、`Respecting Self-Uncertainty`、`Position-Weighted OPSD`、`RLCSD`：都在解决 privileged teacher 信号如何加权。
- `On-Policy Self-Distillation with Sampled Demonstrations Reduces Output Diversity`：提出 pass@1/pass@k 和多样性视角。

**Agentic 与多模态**

- `Self-Distilled Agentic RL`：把 OPSD 作为 gated auxiliary objective 接到 agent RL。
- `Search-E1`：GRPO 与 OPSD 交替，让 search-augmented agent 用自己的 sibling successful trajectory 做 privileged context。
- `StepOPSD`：把 agent trajectory 切成 action-centered step segment。
- `HERO`：用 environment observation hindsight 对每个 turn 做局部诊断。
- `OPD-Evolver`：把 memory-based self-evolution 的读、用、写、维护能力蒸馏进 policy。
- `OPID`：从 on-policy trajectories 中抽取 hierarchical skills。
- `GUI-SD`：GUI grounding 的 OPSD，teacher 用 bounding box/Gaussian spatial privilege。
- `Vision-OPD`、`ViGOS`、`Visual-OPSD`、`V-Zero`：多模态视觉推理的 OPD/OPSD 代表。

## 主要争议

**OPSD 是否真的能替代 RLVR？**  
现在更强的结论是：不能简单替代。OPSD 在 shared rule / context internalization / skill internalization 中很强，但在纯数学答案 PI 上可能不稳。更可靠的路线是 RLVR 提供 environment anchor，OPSD 提供 dense local shaping。

**OPD 是 imitation 还是 RL？**  
形式上很多 OPD loss 是 KL / distillation；但在 student-sampled tokens 上的 reverse KL 可以被写成带 dense log-ratio reward 的 policy-gradient-like objective。2026 年的共识正在变成：它是 imitation、RL 与 DAgger 之间的混合范式，关键区别在 state distribution 和 feedback routing。

**full rollout 是否必要？**  
越来越多证据指向“不一定”。长 rollout 后段可能噪声大、成本高、teacher fidelity decay。partial rollout、early stop、adaptive window、prefix-guided mining 往往更高效。但 agentic 任务里某些失败只在后段出现，过早截断会漏掉长期 credit。

**OPD 是否会损害 diversity/calibration？**  
会。OPSD sampled demonstration 的 PCMI-like 倾斜会放大已有高概率 mode；某些 OPD recipe 会带来过度确定、长度异常、pass@k 下降。因此今后 OPD 论文只报 pass@1 已经不够。

## 未解决问题

1. OPD/OPSD 的统一 benchmark 仍缺失，尤其缺少同时覆盖 reasoning、multi-turn agent、GUI、search、VLM、long-context 的标准协议。
2. Teacher feedback 的可靠性缺少可迁移诊断；position bias、teachability、evidence token、KL trap 是否能统一成一个可计算指标仍未定。
3. OPSD 中什么样的 privileged information 可被内化，什么样只会造成 leakage，目前主要靠经验判断。
4. 多模态 OPD 如何证明模型真的学会看图，而不是学到 answer-conditioned shortcut。
5. Agentic OPD 如何选择 credit 单元：token、step、turn、tool call、observation transition、memory write、skill。
6. Async/stale rollout、cross-tokenizer、black-box teacher 和 logit-free OPD 的误差边界还很弱。
7. 如何同时优化 pass@1、pass@k、多样性、calibration、长度、成本和 retention。

## 推荐阅读顺序

先读 `Self-Distilled Reasoner` 和 `A Survey of OPD for LLMs` 建立范式；然后读 `Decoupling KL and Trajectories` 与 `Post-Training is About States, Not Tokens`，把 OPD 放进 SFT/RL/DAgger 的统一坐标；再读 `The Many Faces of OPD`、`Self-Distilled RLVR`、`Position Bias`、`Token Teachability`、`KL Agreement Trap` 理解失败模式；最后按兴趣进入 agentic 线的 `Self-Distilled Agentic RL`、`StepOPSD`、`HERO`、`OPD-Evolver`、`OPID`，或多模态线的 `Vision-OPD`、`ViGOS`、`Visual-OPSD`、`V-Zero`。

## 资料来源

主要来源为 arXiv 摘要页与 PDF 正文，代表链接：

- https://arxiv.org/abs/2604.00626
- https://arxiv.org/abs/2605.18141
- https://arxiv.org/abs/2606.22793
- https://arxiv.org/abs/2601.18734
- https://arxiv.org/abs/2604.03128
- https://arxiv.org/abs/2605.11182
- https://arxiv.org/abs/2605.16826
- https://arxiv.org/abs/2605.22731
- https://arxiv.org/abs/2606.07082
- https://arxiv.org/abs/2606.22600
- https://arxiv.org/abs/2605.15155
- https://arxiv.org/abs/2606.11559
- https://arxiv.org/abs/2606.17628
- https://arxiv.org/abs/2606.26790
