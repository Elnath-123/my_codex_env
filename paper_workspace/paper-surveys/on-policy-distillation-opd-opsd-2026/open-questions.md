# 开放问题

## 1. Privileged information 到底什么时候可内化？

**为什么重要**：  
OPSD 的核心是 teacher 比 student 多看了 `c+`。如果 `c+` 是共享规则，student 可能学到规则；如果 `c+` 是每题唯一答案，student 可能只学到边际平均或泄漏模式。

**当前论文给出的线索**：  
`The Many Faces of OPD` 认为 OPSD 在 system prompt / alignment preference 等 shared latent rule 上更有效，在数学答案 PI 上可能失效。`Self-Distilled RLVR` 认为纯 privileged teacher 会带来 information leakage，建议让 environment reward 锚定方向。`Vision-OPD` 和 `HERO` 提示 crop/observation hindsight 这种局部证据更容易转成可学能力。

**还缺什么证据**：  
需要把 PI 分成 rule、answer、trace、evidence、diagnosis、skill、policy、memory 等类型，做横向 controlled benchmark。

**下一步可检查的候选论文**：  
`Adaptive Teacher Exposure`、`EDGE-OPD`、`When Context Returns`、`Constitutional OP Safe Distillation`、`OPID`。

## 2. OPD 的 teacher reliability 能否统一诊断？

**为什么重要**：  
position bias、supervision fidelity decay、KL agreement trap、token teachability、evidence token 目前像是多个独立发现，但它们都在问同一件事：teacher 在当前 student state 上给的信号是否值得学。

**当前论文给出的线索**：  
`On the Position Bias of OPD` 用 accumulated discrepancy 解释后段 token 可靠性下降；`Token Teachability` 区分可学与不可学 disagreement；`Escaping the KL Agreement Trap` 指出低 KL 可能是假安全；`Finding the Evidence` 把 decision-supporting token 与 ordinary token 分开。

**还缺什么证据**：  
缺一个同时预测 accuracy gain、length、pass@k、calibration 和 retention 的 reliability metric。

**下一步可检查的候选论文**：  
`Filter Then Reweight`、`Blockwise Policy-Drift Gating`、`PowerOPD`、`Dense Supervision Sparse Updates`。

## 3. RLVR + OPSD 的最优耦合方式是什么？

**为什么重要**：  
纯 RLVR 稀疏，纯 OPSD 可能 leakage 或 shortcut。主流方向正在变成“RL 提供环境锚点，OPSD 提供 dense shaping”，但如何耦合仍未定。

**当前论文给出的线索**：  
`Self-Distilled RLVR` 把 self-distillation 用作 token-level modulation；`Self-Distilled Agentic RL` 用 bounded sigmoid gate 作为 auxiliary objective；`StepOPSD` 把 distillation signal 注入 GRPO advantage shaping；`OPID` 以 outcome RL 为主，skill self-distillation 为辅助。

**还缺什么证据**：  
需要比较 additive loss、advantage shaping、reward shaping、gating、teacher exposure schedule、alternating GRPO/OPSD 等耦合方式。

**下一步可检查的候选论文**：  
`Search-E1`、`SDAR`、`StepOPSD`、`OPID`、`RLCSD`、`Self-Distilled Policy Gradient`。

## 4. Agentic OPD 的正确 credit 单元是什么？

**为什么重要**：  
agent trajectory 不是纯文本。一个错误可能来自观察理解、工具选择、动作参数、记忆检索、环境反馈解释或后续修正失败。整条字符串级 KL 会把这些结构抹平。

**当前论文给出的线索**：  
`StepOPSD` 用 action-centered step segment；`HERO` 用 next observation hindsight 生成 turn-level diagnosis；`OPD-Evolver` 把能力拆成 memory read/use/write/maintain；`OPID` 抽取 episode-level 与 step-level skill。

**还缺什么证据**：  
缺跨环境比较：ALFWorld、WebShop、Search-QA、GUI、browser、code agent、robotics 中 credit 单元是否一致。

**下一步可检查的候选论文**：  
`SAGE-OPD`、`TCOD`、`GAPD`、`GUI-SD`、`OPD-Evolver`。

## 5. Multimodal OPD 如何避免 shortcut？

**为什么重要**：  
MLLM teacher 如果看到答案、caption 或 reference target，可能用文本捷径给 token target，而不是教 student 关注图像 evidence。这样 benchmark accuracy 可能涨，但 grounding 没有变好。

**当前论文给出的线索**：  
`Vision-OPD` 用 evidence-centered crop；`ViGOS` 先监督 image-only perception，再监督 reasoning；`V-Zero` 用 positive/negative evidence view 做 contrastive gate；`Visual-OPSD` 通过 visual thought pathway 迁移知识但也做 noise control。

**还缺什么证据**：  
需要更多反事实视觉评估：遮挡 evidence、替换 crop、counterfactual image、same evidence different answer、answer-only teacher ablation。

**下一步可检查的候选论文**：  
`ViCuR`、`Visual-OPSD`、`V-Zero`、`Seeing Before Reasoning`、`Decomposed OPD for Vision-Language Reasoning`。

## 6. OPD/OPSD 如何同时保持 pass@1、pass@k、多样性与校准？

**为什么重要**：  
OPD/OPSD 很容易优化平均正确率，但实际推理系统常需要多样候选、uncertainty calibration 和 robust reranking。

**当前论文给出的线索**：  
`On-Policy Self-Distillation with Sampled Demonstrations Reduces Output Diversity` 显示 OPSD 会让 pass@k 曲线变平；`The Illusion of Certainty` 关注 capability 与 calibration 的解耦；`Internalize the Temperature` 将 OPSD 当作 policy reheater。

**还缺什么证据**：  
需要把 pass@k、self-consistency、candidate diversity、calibration error、entropy、length 一起报。

**下一步可检查的候选论文**：  
`Internalize the Temperature`、`Illusion of Certainty`、`Decoupling KL and Trajectories`、`On-Policy Self-Distillation with Sampled Demonstrations Reduces Output Diversity`。

## 7. Cross-tokenizer、black-box、async OPD 的误差边界在哪里？

**为什么重要**：  
工业场景常常无法拿到 teacher logits，teacher/student tokenizer 也不同，rollout 生成和训练可能异步。OPD 要落地，必须处理这些现实约束。

**当前论文给出的线索**：  
`SODA` 和 `Rubric-based OPD` 用 black-box/verbal/rubric signal；`OmniOPD` 用 speculative verification 做 logit-free OPD；`SimCT` 和 `Breaking the Tokenizer Barrier` 处理 cross-tokenizer；`AsyncOPD` 研究 stale rollout。

**还缺什么证据**：  
缺统一的 staleness、tokenization mismatch、feedback coarseness 的误差分析，以及它们和 teacher reliability 的交互。

**下一步可检查的候选论文**：  
`OmniOPD`、`AsyncOPD`、`Breaking the Tokenizer Barrier`、`SimCT`、`Near-Policy`。

## 8. OPD 的参数空间几何能否指导训练控制？

**为什么重要**：  
如果 OPD 确实有 subspace locking 或 sparse update 特征，那么训练监控可以不只看 loss/accuracy，而看更新子空间、rank、drift 和 objective composition。

**当前论文给出的线索**：  
`On the Geometry of OPD` 认为 OPD 进入低维 locked subspace，且 objective composition 比 token thinning 更能改变几何；`Dense Supervision Sparse Updates` 关注 dense supervision 下的 sparse parameter update。

**还缺什么证据**：  
需要在不同模型规模、teacher gap、RL/OPD mixture、agentic trajectory 上验证几何诊断是否可预测训练崩溃。

**下一步可检查的候选论文**：  
`On the Geometry of OPD`、`Dense Supervision Sparse Updates`、`Learning to Foresee`、`Stage-1 Controls the Entropy Regime`。
