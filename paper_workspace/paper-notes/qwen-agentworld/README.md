# Qwen-AgentWorld: Language World Models for General Agents

> **论文**：Qwen-AgentWorld: Language World Models for General Agents  
> **作者**：Yuxin Zuo, Zikai Xiao, Li Sheng, Fei Huang, Jianhong Tu, Yuxuan Liu, Tianyi Tang 等  
> **发表**：arXiv 2026  
> **链接**：https://arxiv.org/pdf/2606.24597  
> **阅读时长**：约 45 分钟  
> **难度**：4/5，需要理解 tool-use agent、环境交互轨迹、RL 与 judge-based evaluation  
> **前置知识**：world model、agent trajectory、SFT/RL、MCP、Terminal/SWE/Web/GUI agent benchmark

## 快速概览

这篇论文把“世界模型”从传统 RL 里的状态转移预测，搬到语言 agent 的多域交互环境里：给定系统提示、历史观测和动作，语言世界模型要预测下一步环境观测。作者训练了 Qwen-AgentWorld-35B-A3B 和 397B-A17B，覆盖 MCP、Search、Terminal、SWE、Android、Web、OS 七类环境，并证明它既可以作为外部 simulator 训练 agent，也可以作为 agent foundation model 的 warm-up 目标。

最关键的技术点不是“又做了一个 benchmark”，而是提出一条完整路线：用 1000 万级真实环境交互轨迹做 CPT/SFT/RL 三阶段 world-model training，再用 AgentWorldBench 评估 next-observation prediction fidelity，最后把这个能力迁移到 Sim RL 和下游 agent RL。

## 论文概述

**问题**：通用 agent 的训练越来越依赖可交互环境，但真实环境昂贵、慢、不稳定，也难以制造边界场景。能不能训练一个语言模型来模拟 agent 所处环境的动态，并把这种“预测环境下一步”的能力用于 agent 训练？

**方案**：构建 Language World Model, LWM。输入是环境说明、历史轨迹和当前 action，输出是下一条环境 observation。训练上采用三阶段：

1. CPT：把大量环境动态和专业语料注入模型；
2. SFT：把 next-state prediction 激活成显式推理格式；
3. RL：用 rubric reward 与 rule-based reward 提升模拟 fidelity。

**贡献**：

1. 提出 Qwen-AgentWorld 系列语言世界模型，覆盖 7 类 agent 环境，并在 AgentWorldBench 上取得强结果。
2. 构造 AgentWorldBench：来自 5 个 frontier agent 在 9 个真实 benchmark 上的交互，包含 2,170 个评测样本，使用 5 维 grounded rubric 评价环境预测质量。
3. 展示世界模型的两种用法：作为 decoupled simulator 做 Sim RL；作为 agent foundation model 的 warm-up，使模型学会“行动前预测”。

## 背景与动机

[背景知识] 传统 model-based RL 里的 world model 学的是环境动力学，例如给定状态和动作预测下一状态。对 LLM agent 来说，环境不再只是低维状态，而可能是终端输出、网页 DOM、工具返回值、手机界面、代码仓库状态或搜索结果。agent 的每一步 action 都会让环境产生新的 observation。

当前 agent 训练有三个瓶颈：

- 真实环境调用成本高：真实 MCP/API、浏览器、终端和 GUI 环境都慢且容易受外部状态影响。
- 训练场景难控制：真实环境很难系统制造“缺参数、错误返回、权限变化、长上下文混乱”等边界情况。
- 轨迹数据只是结果，不一定让模型学会预测：普通 SFT/RL 可能模仿动作，但未必学到动作会如何改变世界。

Qwen-AgentWorld 的核心假设是：如果一个模型能可靠预测环境下一步反馈，它就可以用两种方式帮助 agent。外部地，它可以成为便宜、可控、可并行的 simulator；内部地，预测训练本身会让 agent 形成更强的行动前推演能力。

## 核心方法

### 任务形式化

语言世界模型学习：

$$
p_\theta(o_{t+1} \mid s_{\mathrm{env}}, h_{\le t}, a_t)
$$

其中：

- $s_{\mathrm{env}}$：环境说明、系统提示、工具 schema 或任务上下文；
- $h_{\le t}$：到当前为止的交互历史，包括 observation、action、tool result 等；
- $a_t$：agent 当前动作；
- $o_{t+1}$：环境在执行动作后的下一条 observation。

这和普通 tool-use agent 的区别在于：agent 学的是“该做什么动作”，LWM 学的是“这个动作做完以后世界会怎么回应”。

### 七类环境

论文覆盖 7 个 domain：MCP、Search、Terminal、SWE、Android、Web、OS。它们的 observation/action 形态不同，因此 LWM 需要统一处理文本工具结果、终端日志、代码 patch 结果、网页/GUI 状态等多种反馈。

这也是论文重要性所在：它不是只模拟某一个 sandbox，而是尝试把 agentic environment simulation 抽象成统一的语言建模问题。

### 三阶段训练

**Stage 1: CPT injects**  
持续预训练阶段注入环境世界知识和状态转移模式。数据来自 1000 万级真实环境交互轨迹，以及增强的专业语料。目标是让模型先见过足够多“动作导致观测变化”的模式。

**Stage 2: SFT activates**  
监督微调阶段把 next-observation prediction 变成显式推理格式。模型不仅输出观察结果，还通过长 chain-of-thought 组织对环境状态、动作效果和潜在错误的推断。

**Stage 3: RL sharpens**  
强化学习阶段用混合奖励修正模拟质量：开放域预测由 rubric judge 评分，部分可验证场景由 rule-based verifier 检查。论文跟踪了 Format、Factuality、Consistency、Realism、Quality 等维度，显示不同能力的收敛速度不同。

### AgentWorldBench

AgentWorldBench 的样本不是凭空写出来的，而是从 5 个 frontier model 在 9 个已有 benchmark 上的真实交互中抽取，覆盖 7 个 domain，总计 2,170 个样本。评估方式是给定真实轨迹上下文，让模型预测下一条 observation，再用 grounded rubric 与 reference 对齐评分。

这个评估比“让 judge 看起来像不像”更强一点，因为 judge 不是只评价自然性，而是参考真实环境返回的 ground truth。

### 两种应用方式

**1. 作为 decoupled simulator**  
LWM 替代真实环境返回 observation，agent 可以在模拟环境中做 RL。好处是便宜、可并行，也能加控制指令制造难例。

**2. 作为 agent foundation model warm-up**  
把 next-observation prediction 当成 agent 的预训练/热身目标。模型先学会预测动作后果，再进入具体 benchmark 的 RL 或 tool-use 训练。论文把这解释为“predict before acting”的元能力。

## 实验分析

### AgentWorldBench 主结果

在五维 rubric 均值上，Qwen-AgentWorld-397B-A17B 达到 58.71，超过对应 base Qwen3.5-397B-A17B 的 54.74，也略高于 GPT-5.4 的 58.25。35B 模型从 base 47.73 提升到 56.39，增益更大。

这说明三阶段 world-model training 对同架构 base checkpoint 有明确贡献。文本类环境上优势更稳；GUI 类环境上仍落后于 Claude Opus 系列和 GPT-5.4 等最强模型。

### Sim RL：OpenClaw

论文在 OpenClaw 上测试 OOD 环境模拟能力。OpenClaw 不在 LWM 训练分布内，任务来自真实数字工作流。用 Qwen-AgentWorld-397B-A17B 作为 simulator 做 Sim RL 后：

| 设置 | Claw-Eval | QwenClawBench |
|---|---:|---:|
| Qwen3.5-35B-A3B base | 65.4 | 47.9 |
| Sim RL w/ Qwen-AgentWorld-397B-A17B | 69.7 | 55.0 |

这支持“LWM 可以作为外部训练环境”这一主张，但也要注意：这里的 agent、simulator 和部分评测基础设施都属于 Qwen 内部生态，复现门槛较高。

### Controlled Sim RL：可控模拟比普通模拟更有用

在 Tool Decathlon 和 MCPMark 上，普通 Sim RL 不一定有收益，Tool Decathlon 甚至从 32.4 降到 31.5。加入 controlled simulation 后，Tool Decathlon 到 36.1，MCPMark 平均从 21.5 到 33.8，提升 +12.3。

这给了一个很重要的结论：模拟环境的价值不只是“便宜替代真实环境”，更在于能系统生成真实环境中低频但训练价值高的场景。

在 WideSearch 上，35B agent 的 F1 by Item 从 34.02 到 50.31，F1 by Row 从 13.72 到 24.21。较弱模型受益更大；397B base 已经很强，但仍有小幅提升。

### LWM RL warm-up

作者还把 LWM RL 当成 agent foundation model 的热身训练。对 Qwen3.5-35B-A3B-SFT，LWM RL 后在多个下游 benchmark 上提升：

| Benchmark | Base | w/ LWM RL | 增益 |
|---|---:|---:|---:|
| Terminal-Bench 2.0 | 33.25 | 39.55 | +6.30 |
| SWE-Bench Verified | 64.47 | 67.86 | +3.39 |
| SWE-Bench Pro | 42.18 | 47.42 | +5.24 |
| WideSearch F1 by Item | 33.38 | 46.17 | +12.79 |
| Claw-Eval | 53.60 | 64.88 | +11.28 |
| QwenClawBench | 39.76 | 49.43 | +9.67 |
| BFCL v4 avg | 62.29 | 71.25 | +8.96 |

最有解释力的是 Terminal-Bench case study：模型通过预测 terminal error 和系统状态，提前调整动作。这比“背 benchmark 轨迹”更接近一般性的行动前推演。

## 相关工作与脉络

这篇处在 environment scaling 和 world-model 两条线的交汇处。

- 相比 EnvFactory/EnvScaler 这类构造可执行环境的工作，Qwen-AgentWorld 更像学习一个跨环境的语言 simulator。
- 相比 GEM/TDScaling 这类轨迹合成工作，它不只是生成训练对话，而是显式学习环境状态转移。
- 相比 Scalable Environments 的 taxonomy，这篇可以看作 generative world model 路线的一次大规模实例化。
- 相比传统 model-based RL，它把 state/action/next-state 全部语言化，并将模拟质量交给 grounded judge 和 verifier。

## 深度理解问答

### Q1：语言世界模型和普通 tool-use agent 有什么根本区别？

tool-use agent 的输出是 action，例如调用哪个工具、填什么参数、执行什么命令。语言世界模型的输出是 action 之后环境会返回什么，例如 API response、terminal output、网页状态或错误信息。前者解决“我该做什么”，后者解决“做完会发生什么”。

### Q2：为什么 next-observation prediction 会帮助 agent？

因为很多 agent 失败不是不会调用工具，而是低估了动作后果。例如终端任务里，一个命令可能触发权限错误、路径错误或服务未启动；搜索任务里，一个查询可能返回噪声结果。预测训练迫使模型在行动前构造环境状态和因果链，因此下游 RL 更容易学到稳健策略。

### Q3：Sim RL 为什么需要 controlled simulation？

如果 simulator 只是模仿常见真实环境，它会重复真实数据里的分布，难以暴露罕见错误。controlled simulation 可以指定环境扰动，例如缺字段、返回歧义结果、状态不一致、长链依赖，从而把训练集中到 agent 的薄弱环节。

### Q4：AgentWorldBench 能完全证明模型会模拟真实世界吗？

不能。它证明的是在选定 7 类 agent 环境和 2,170 个 grounded 样本上，模型的下一观测预测更接近真实返回。真实环境仍有开放世界变化、外部 API 演化、GUI 视觉细节和安全约束等难点。

### Q5：这篇和 EnvFactory 的关系是什么？

EnvFactory 生成可执行工具环境，用真实代码和数据库提供稳定 rollout；Qwen-AgentWorld 学一个语言 simulator，用模型本身模拟观测。前者更可验证，后者更通用、更便宜、更可控。理想系统可能是：可执行环境产生高质量数据，语言世界模型吸收为跨域 simulator，再反过来加速 agent training。

## 总结与局限

**价值**：

- 把 world model 明确推进到多域语言 agent 环境；
- 证明环境预测能力可以外部用于 Sim RL，也可以内部作为 agent warm-up；
- 给出 AgentWorldBench，让语言环境模拟有了更系统的评价协议。

**局限**：

- 大量训练数据、内部 Qwen checkpoints 和部分评测设置复现成本高；
- judge-based fidelity 仍可能偏向语言自然性，不能完全替代真实执行；
- GUI 类环境仍不是最强；
- simulator 训练出来的错误如果被 agent RL 放大，可能形成 simulation bias；
- 论文证明了相关性和多项收益，但“预测能力如何具体转化为规划能力”仍需要更细粒度因果分析。

**一句话结论**：这篇论文的核心信号是，agent 训练不只需要更多 action trajectories，也需要模型学习环境动态；“会预测世界”正在成为通用 agent 的基础能力之一。
