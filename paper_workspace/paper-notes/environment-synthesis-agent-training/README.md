# 从任务合成到世界合成：Environment Synthesis for Agent Training 文献脉络

> **主线论文**：Agent-World: Scaling Real-World Environment Synthesis for Evolving General Agent Intelligence  
> **补充论文**：Scalable Environments Drive Generalizable Agents；Agent World Model: Infinity Synthetic Environments for Agentic Reinforcement Learning  
> **关联范围**：Agent-World 5.1 节 `Scalable Environment Synthesis for Agent Training` 中提到的工作  
> **阅读时长**：约 35-45 分钟  
> **难度**：4/5，需要了解 LLM agents、tool use、RLVR/GRPO、MCP 或 function calling 基础  
> **阅读目标**：不是逐篇 bibliography 摘要，而是梳理“环境合成如何成为 agent 训练基础设施”这条技术线

## TL;DR

Agent 训练正在从“收集更多 tool-use 轨迹”转向“构造更多可执行环境”。2605.18181 给出概念边界：只有动作接口、状态转移、观测或反馈规则发生变化，才算真正的 environment scaling；AWM 证明 code-driven + SQL-backed + MCP-style synthetic environments 可以规模化做 RL；Agent-World 进一步把环境合成锚到真实 MCP/server metadata 和 web-mined databases，并用 diagnosis + targeted synthesis + continual RL 形成自进化训练闭环。

## 论文概览

**问题**：LLM agents 需要在 stateful、multi-tool、long-horizon 环境中学习，但真实服务不可随便访问，手工 sandbox 太贵，LLM 模拟环境又容易幻觉、状态不一致、奖励不可靠。

**路线**：领域正在形成三条互补路径：用 LLM 做 world/simulator，用程序合成 executable sandbox，用真实工具生态 metadata 和 web data 做 grounded environment discovery。

**这组论文的关键分工**：

1. `Scalable Environments Drive Generalizable Agents` 定义什么叫 environment scaling，避免把 task/trajectory scaling 混进来。
2. `Agent World Model` 把环境合成拆成 scenario、task、database、MCP interface、verification，证明 synthetic executable environments 能训练出跨 benchmark 泛化。
3. `Agent-World` 在 AWM/EnvScaler/ScaleEnv 的基础上，加上真实 MCP metadata、web-mined database、tool graph/programmatic task synthesis，以及 self-evolving arena。

## 1. 论文名单：按 Agent-World 原文逻辑

Agent-World 5.1 节的论证顺序很短，但信息密度很高。它先说 agent training 从 imitation learning 转向 self-exploration 和 evolution，环境变成训练基础设施；再把自动扩展环境分成两类：LLM-driven simulation 和 programmatic environment synthesis；最后补上 web/multimodal 与 asynchronous temporal dynamics，并说明 Agent-World 和这些工作的差异。

### 基础动机 / Survey / Infrastructure

| 论文 | 位置 |
|---|---|
| [ARE: Scaling Up Agent Environments and Evaluations](https://arxiv.org/abs/2509.17158) | 环境和评测基础设施，强调异步动态、噪声、多 agent、时间约束 |
| [Towards General Agentic Intelligence via Environment Scaling](https://arxiv.org/abs/2509.13311) | 早期把 function-calling generalization 和环境多样性绑定 |
| [Environment Scaling for Interactive Agentic Experience Collection: A Survey](https://arxiv.org/abs/2511.09586) | 用 Generation-Execution-Feedback loop 组织环境如何生产经验 |
| [Scalable Environments Drive Generalizable Agents](https://arxiv.org/abs/2605.18181) | 给 trajectory/task/environment scaling 划边界 |

### LLM-driven Simulation / World Model

| 论文 | 位置 |
|---|---|
| [Web World Models](https://arxiv.org/abs/2512.23676) | web code 承担 state/physics，LLM 承担内容和高层语义 |
| [From Word to World](https://arxiv.org/abs/2512.18832) | 检验 LLM 是否能作为 text-based world model |
| [Simulating Environments with Reasoning Models for Agent Training](https://arxiv.org/abs/2511.01824) | 用 reasoning model 模拟环境反馈，做 Simia-SFT / Simia-RL |
| [SimWorld](https://arxiv.org/abs/2512.01078) | Unreal Engine 5 上的物理/社会开放模拟器 |

### Programmatic / Executable Environment Synthesis

| 论文 | 位置 |
|---|---|
| [AutoForge](https://arxiv.org/abs/2512.22857) | 自动生成模拟环境和高难、可验证任务，并提出 environment-level RL |
| [EnvScaler](https://arxiv.org/abs/2601.05808) | programmatic synthesis 生成 tool-interactive environments |
| [Procedural Environment Generation for Tool-Use Agents](https://aclanthology.org/2025.emnlp-main.936/) | RandomWorld，程序化生成 interactive tools 和 compositional tool-use data |
| [ASTRA](https://arxiv.org/abs/2601.21558) | tool-call graph 轨迹合成 + code-executable reinforcement arenas |
| [ScaleEnv](https://arxiv.org/abs/2602.06820) | 从零构建 interactive environments，用 procedural testing 和 executable verification 保证可靠性 |
| [Agent World Model](https://arxiv.org/abs/2602.10090) | code-driven、SQL-backed、MCP-style synthetic environments |

### Web / GUI / Multimodal / Temporal Dynamics

| 论文 | 位置 |
|---|---|
| [InfiniteWeb](https://arxiv.org/abs/2601.04126) | functional web environments，用于 GUI agent training |
| [ARE](https://arxiv.org/abs/2509.17158) | asynchronous temporal dynamics，让环境更接近真实部署 |

### 当前主线论文

| 论文 | 位置 |
|---|---|
| [Agent-World](https://arxiv.org/abs/2604.18292) | real MCP metadata + web-mined databases + executable tools + self-evolving training arena |

## 2. 背景：为什么“环境”突然变成瓶颈

Tool-use agent 的训练数据过去有三种常见来源。

第一种是静态轨迹：给定 API 文档、任务、示例调用，让模型模仿正确调用顺序。这种数据能教会模型“格式”和“常见调用模板”，但 agent 没有机会探索错误动作的后果，也看不到真实状态转移。

第二种是真实 API 或 benchmark 环境：例如真实 web、软件工程仓库、MCP servers、TauBench 类 stateful task。它们最接近部署，但训练成本很高：访问受限、状态难 reset、大规模 RL 会反复写坏系统状态，还可能触发权限、付费、速率限制等工程问题。

第三种是 LLM-simulated environment：让模型扮演环境，给 tool response 或 state transition。这种方式扩展快，但最大问题是环境反馈本身不可靠。agent 做错一步，simulator 可能自圆其说；数据库状态是否真的更新、reward 是否严格对应任务完成，都很难保证。

因此，新的问题不是“还缺多少 task”，而是：

> 能否以较低成本生成大量可执行、可重置、可并行、有状态、有可靠 reward 的环境，让 agent 在其中真的行动、犯错、观察、学习？

这就是 Agent-World related work 所说的 `Scalable Environment Synthesis for Agent Training`。

## 3. 概念框架：Trajectory、Task、Environment 不要混用

2605.18181 最有用的地方，是把这个领域的词拆干净。它把环境写成一个可执行规则集：

$$
\mathcal{E}=(\mathcal{S}, \mathcal{A}, T, \mathcal{O}, \Omega, \mathcal{Y})
$$

其中：

- $\mathcal{S}$：状态空间，例如数据库、文件系统、网页 DOM、用户记录；
- $\mathcal{A}$：动作接口，例如工具 schema、浏览器动作、MCP callable tools；
- $T$：状态转移，动作执行后状态如何变化；
- $\mathcal{O}$：观测空间，agent 能看到什么；
- $\Omega$：观测接口，状态如何转成 tool response / page observation；
- $\mathcal{Y}$：反馈信号，例如 verifier、reward、judge、unit test。

在这个定义下，三种 scaling 的差别很清楚。

### Trajectory scaling

扩展的是：

$$
p(\tau \mid \mathcal{E}, x)
$$

环境 $\mathcal{E}$ 和任务 $x$ 基本不变，只是收集更多成功/失败轨迹、重采样、过滤、模拟更多 attempts。它改善的是固定规则下的 policy competence。

典型例子：在同一个工具接口和同一批任务上，用 execution feedback 或 LLM simulator 生成更多 rollouts。

### Task scaling

扩展的是：

$$
p(x \mid \mathcal{E})
$$

环境规则不变，换更多目标、约束、初始条件。例如同一个网站/工具系统里生成更多用户任务：查订单、改地址、取消订阅、汇总账单。它改善的是同一规则集内的 task generalization。

### Environment scaling

扩展的是：

$$
p(\mathcal{E})
$$

动作接口、状态转移、观测或反馈规则发生了 agent 可感知的变化。比如从 CRM 环境换到金融报表环境，不只是任务描述变了，工具 schema、数据库表结构、状态更新逻辑、reward verifier 都变了。

这一区分能解释为什么很多“看起来很大的 synthetic data pipeline”不一定是 environment scaling。如果它只生成更多任务或轨迹，但 agent 面对的可执行规则没变，它仍然不是严格意义上的 environment scaling。

![Scalable environment taxonomy](images/fig1_method_taxonomy.png)

**图示内容**：2605.18181 的 taxonomy 图，把 trajectory、task、environment 三种 scaling 放进同一张图里。  
**关键信息**：越往 environment scaling 走，越接近“跨规则集适应”；同时也越需要 executability、verifiability、coverage、complexity 和 efficiency 这些环境级指标。  
**与正文对应**：这张图可以作为读后面所有系统论文的坐标系。

## 4. 第一条路线：LLM-driven simulation / world model

LLM-driven simulation 的直觉很自然：既然 LLM 已经有世界知识和推理能力，能不能让它模拟环境反馈？这样就不需要真的写数据库、服务端代码、浏览器状态和 reward verifier。

### Simia：用 reasoning model 模拟环境反馈

Simia 这条线把环境实现成本降到最低。它做两件事：

1. `Simia-SFT`：从少量 seed trajectories 出发，用 reasoning model 扩增出更多轨迹；
2. `Simia-RL`：不实现真实 testbed，而是让 LLM-simulated feedback 作为 RL 环境反馈。

这条路线适合快速探索“agent 是否能从模拟经验中获益”。它的问题也很直接：reward 和 transition 由模型生成，模型本身可能不稳定。对于需要严格状态一致性的任务，例如“先创建订单，再用 order_id 查详情，再写入日历”，LLM simulator 很可能在某些边界情况下编出自洽但错误的反馈。

### From Word to World：LLM 能不能做 text world model

这篇不是简单宣称 LLM 是 world model，而是把问题拆成三层：

- fidelity / consistency：能不能维持一致状态；
- scalability / robustness：数据和模型规模变大后是否稳定；
- agent utility：它产生的模拟经验是否真的帮助 agent，例如 action verification、synthetic trajectory generation、RL warm-start。

它给 LLM world model 路线设了一条底线：生成文本像环境还不够，必须证明它对 agent learning 有用。

### Web World Models：code 和 LLM 的中间路线

Web World Models 走的是折中方案。world state 和 physics 放在 web code 里，LLM 负责生成语义内容、叙事和高层决策。这样比纯 LLM simulator 更一致，比传统固定 web app 更开放。

这条路线对 Agent-World/AWM 的启发是：环境不必完全由 LLM“口述”；规则和状态最好落在可执行 substrate 上，LLM 更适合承担内容扩展、语义丰富和规划辅助。

### 这条路线的边界

LLM-driven simulation 最适合低成本覆盖大量场景、做 early-stage data augmentation 或 world-model research。它不太适合直接承担高 stakes RL reward，因为 RL 会放大 reward 噪声。环境反馈一旦可被 agent exploiting，训练会很快学到 simulator artifact，而不是部署所需能力。

## 5. 第二条路线：Programmatic / executable environment synthesis

Programmatic synthesis 的基本取舍是：

> 用更多工程结构换取可执行性、可复现性、状态一致性和更可靠的 reward。

这一类方法通常让 LLM 生成环境代码、工具 schema、数据库、任务和 verifier；真正交互时，agent 调的是代码，不是让 LLM 现场编环境反馈。

### EnvScaler：从 skeleton 到 scenarios

EnvScaler 的问题设定很清楚：真实系统访问受限，LLM-simulated environments 不可靠，人工 sandbox 不可扩展。

它把合成拆成两个组件：

- `SkelBuilder`：做 topic mining、logic modeling、quality evaluation，生成 environment skeleton；
- `ScenGenerator`：为每个环境生成多个 task scenarios 和 rule-based trajectory validation functions。

它的规模是 191 environments 和约 7K scenarios，并用于 SFT 和 RL。Agent-World 把 EnvScaler 作为直接 baseline：它确实能带来 programmatic environment scaling 的收益，但在 GitHub、Notion、MCP-Mark 这类更贴近真实状态和工具生态的环境上，增益不够稳定。

### ScaleEnv：从零构造 interactive environments

ScaleEnv 的关键词是 `from scratch`。它不满足于扩展已有环境或已有任务，而是直接合成 fully interactive environments 和 verifiable tasks。

两个关键机制：

- procedural testing：验证环境本身能不能稳定执行；
- tool dependency graph expansion + executable action verification：保证任务完整、可解，而不是生成一个看似复杂但无解的任务。

ScaleEnv 对这个领域的价值在于，它开始把“环境数量”当成实验变量，去观察环境规模和 unseen multi-turn tool-use benchmark 泛化之间的关系。

### ASTRA：trajectory synthesis 和 reinforcement arena 合并

ASTRA 的切入点是：只合成轨迹不够，只造环境也不够，二者要连起来。

它有两个互补组件：

- 基于 tool-call graph 的静态拓扑合成 structurally grounded trajectories；
- 把 decomposed QA traces 转成 code-executable、rule-verifiable reinforcement arenas。

训练上采用 SFT + online RL。这样前者给 agent 广泛 tool-use competence，后者给 agent 长程多轮可验证训练场。

### AutoForge：环境难度和 RL 稳定性

AutoForge 关注两个容易被忽略的问题：

1. 自动合成的环境和任务是否足够难；
2. 在异构模拟环境中 RL 是否稳定。

它提出自动化 pipeline 生成 simulated environments 和 high-difficulty but easily verifiable tasks，并引入 environment-level RL，在环境层面做 advantage estimation，以缓解 simulated user instability 和环境异质性带来的训练波动。

### RandomWorld / Procedural Environment Generation

RandomWorld 更早地指出：tool-use 训练数据不能只是静态 API 调用样本。它程序化生成 interactive tools 和 compositional tool-use data，再用于 SFT/RL。

它在脉络中的位置像一个前置节点：把“工具调用数据”推进到“交互式工具环境”，但还没有 AWM/Agent-World 这种大规模 SQL/MCP/真实生态 grounding。

## 6. Agent World Model：像造软件一样造 agent 环境

AWM 是这条 programmatic synthesis 路线里很关键的一篇，因为它把“环境合成”具体化成一个软件工程 pipeline。

![AWM pipeline](images/fig2_method_awm_pipeline.png)

**图示内容**：AWM 从 scenario synthesis 出发，逐步生成 tasks、database、interface、verification，再用于 multi-turn RL。  
**关键信息**：环境不是一段 prompt，而是 code-driven、SQL-backed、MCP-exposed 的可执行系统。  
**与正文对应**：下面的 pipeline 逐步拆开这张图。

### 6.1 AWM 解决的问题

AWM 不满足于“让 LLM 模拟 tool response”。它认为 agentic RL 需要大量稳定环境，每个环境都能：

- reset / restart；
- 并行开多个 isolated instances；
- 支持多轮 tool interaction；
- 有数据库状态可读写；
- 有 reward/verifier 可以检查任务是否完成。

真实环境太贵，LLM 模拟不可靠，所以 AWM 选择 code-driven synthetic environments。

### 6.2 Pipeline：scenario -> task -> database -> interface -> verification

AWM 从 100 个 popular domain names 出发，生成 1000 个 stateful application scenarios，例如 shopping、social media、finance、travel、workflow、user management。

#### Step 1: Scenario generation

它筛掉纯内容网站，保留需要 CRUD 操作的 stateful applications。原因很实际：如果一个环境只是静态网页，agent 最多做检索；真正训练 state tracking 和 tool orchestration，需要 create/read/update/delete 这类状态变化。

#### Step 2: Task generation

每个 scenario 生成 10 个任务，总计 10000 tasks。任务遵守两个原则：

- API-solvability：避免必须点 UI 的任务；
- post-authentication context：默认登录已完成，聚焦深层功能而不是认证流程。

这一步很像软件需求文档：任务不是训练数据终点，而是后面数据库 schema 和 API endpoint 的需求来源。

#### Step 3: Database synthesis

AWM 用 SQLite 作为环境 state backend。LLM 根据 scenario 和 tasks 推断表、字段、关系、约束，再生成 sample data，保证任务从初始状态 $s_0$ 可执行。

这一步的关键不是“有数据库”本身，而是数据库定义了环境状态空间 $\mathcal{S}_E$。如果任务要求“取消某个订单并退款”，那么订单表、支付记录、用户余额、状态枚举都要支持这个动作链。

#### Step 4: MCP interface synthesis

agent 不能直接操作数据库，否则环境 abstraction 被破坏。AWM 生成 Python interface layer，并通过 MCP 暴露工具。每个 endpoint 是一个 tool call：

```text
agent action -> MCP tool -> Python function -> SQLite read/write -> observation
```

在 POMDP 视角下：

- database 是状态空间 $\mathcal{S}_{E_i}$；
- interface 定义动作空间 $\mathcal{A}_{E_i}$ 和观测空间 $\mathcal{O}_{E_i}$；
- tool code 实现转移函数 $T_{E_i}$；
- verifier 定义任务奖励 $R_\tau$。

#### Step 5: Verification synthesis

AWM 的 verifier 不是只看最终文本答案，而是比较执行前后的数据库状态，并抽取 task-relevant signals。最终 judge 是 code-augmented LLM-as-a-Judge：代码给结构化证据，LLM 结合 trajectory 上下文做最终判定。

返回类型包括：

- `Completed`
- `Partially Completed`
- `Agent Error`
- `Environment Error`

这个设计承认自动合成环境会有 bug。纯 code verifier 可能太脆，纯 LLM judge 又不 grounding；两者结合是折中。

### 6.3 AWM 的训练细节

AWM 用 GRPO 训练 multi-turn tool-use agents。它还提出 history-aware training：如果推理时 agent framework 会截断历史，训练时也应该用相同 truncation，否则训练和推理的 history distribution 不一致。

奖励由两层组成：

```text
step-level format reward:
  工具调用格式错误 -> early termination + negative reward

task-level outcome reward:
  Completed -> 1.0
  Partially Completed -> 0.1
  otherwise -> 0.0
```

训练实际使用 526 个 environments / 3315 tasks；每步 batch size 64、16 rollouts，即 1024 isolated environment instances。

### 6.4 实验读法

AWM 在 BFCLv3、TauBench、MCP-Universe 上测试 out-of-distribution generalization。它不针对这些 benchmark 合成专门环境，目的是看 synthetic environments 能不能迁移。

几个关键数字：

- 8B 模型在 BFCLv3 overall 从 53.83 提升到 65.94；
- 14B 模型在 BFCLv3 overall 从 61.25 提升到 70.18；
- MCP-Universe 上 8B 从 6.70 提升到 11.17，14B 从 8.38 提升到 12.29；
- TauBench 上表现不是全线胜过 EnvScaler，说明 AWM 不是所有 domain 都占优，特别是对话式、多轮用户交互场景仍有 gap。

AWM 的 scaling curve 显示，10 个环境会过拟合，100 个环境开始显著提升，526 个环境继续涨。这支持“环境数量本身是有效 scaling axis”。

![AWM scaling](images/fig6_result_awm_scaling.png)

### 6.5 AWM 的局限

AWM 的 limitation 部分其实很诚实：

- 合成流程是固定的，还没有 self-evolving；
- 主要靠 runtime error self-correction，对语义 bug 的主动检测不足；
- 自动合成环境仍然有 bug，论文报告约 4% RL rollouts hit runtime errors；
- post-authentication 假设让 access control 行为没有被训练；
- finance/healthcare 等敏感场景即使没有真实个人数据，也不能直接等价于安全部署。

这正好给 Agent-World 留出了空间：如何让环境不是一次性生成，而是随 agent 弱点持续进化？

## 7. Agent-World：从 synthetic software 到 real-world tool ecosystem

Agent-World 可以看作 AWM 之后的下一步：不仅要造可执行环境，还要让环境更贴近真实 MCP/tool ecosystem，并把环境变成自进化训练 arena。

### 7.1 形式化：agent-tool-database interaction

Agent-World 把多环境交互建模为 POMDP：

$$
(U, S, A, O, P)
$$

其中全局状态被拆成：

$$
S = S_E \times S_H
$$

- $S_E$：外部环境状态，例如数据库、文件、服务；
- $S_H$：对话历史和上下文；
- 每个环境写成 $e=(\mathcal{D}, \mathcal{F})$，数据库 $\mathcal{D}$ 承载状态，工具集 $\mathcal{F}$ 提供读写接口。

这和 AWM 的思路一致，但 Agent-World 更强调多环境 ecosystem，以及真实 MCP server metadata 作为环境发现入口。

### 7.2 Agentic Environment-Task Discovery

![Agent-World discovery](images/fig3_method_agent_world_discovery.png)

**图示内容**：Agent-World 的环境-任务发现流程。  
**关键信息**：从真实环境主题出发，挖数据库、生成工具、验证工具、构造 taxonomy，再合成 verifiable tasks。  
**与正文对应**：这张图对应 Agent-World 方法部分的 Environment Theme Collection、Database Mining、Tool Interface Generation 和 Task Synthesis。

#### Environment Theme Collection

Agent-World 的环境主题来自三类源：

1. Smithery MCP servers：读取真实 MCP server specifications，里面有 source-data description 和 standardized tool definitions；
2. Tool documentations：从开源 tool-use 场景中提取 tool-definition docs，再反推出 environment topics；
3. Industrial PRDs：产品需求文档天然包含行业背景、业务流程和系统接口。

这一步是 Agent-World 和 AWM 的关键差异。AWM 从 scenario names 出发合成 synthetic apps；Agent-World 则试图把主题锚到真实 MCP/tool ecosystem。

#### Agentic Database Mining

给定 topic $m$，Agent-World 不直接让 LLM 编数据库，而是让 deep-research agent $\mathcal{G}$ 用 search、browser、code compiler、OS tools 从 web 挖 topic-aligned databases：

$$
\mathcal{D}(m)=\mathcal{G}(m;\pi_\theta,\mathcal{T})
$$

然后通过 database complexification 迭代扩展：

$$
\mathcal{D}^{(n+1)}(m)=\phi(\mathcal{D}^{(n)}(m), m, \mathcal{T})
$$

直觉上，AWM 的数据库更像“根据需求生成的初始状态”；Agent-World 的数据库更像“围绕真实主题挖出来再复杂化的环境底座”。这会让文件类型、表结构、实体关系更贴近真实 workspace。

#### Tool Interface Generation and Verification

Agent-World 用 coding agent $\psi$ 生成候选工具和测试集：

$$
\{(\hat f,\hat{\mathcal C}_{\hat f})\}
=\psi(m,\mathcal D^{(N)}(m);\pi_\theta,\hat{\mathcal T})
$$

每个工具要通过三个过滤条件：

- Python compiler 可以编译；
- 对应测试集准确率大于 0.5；
- 环境至少保留一个 valid tool 和一个 valid test case。

保留下来的工具集记为 $\mathcal{F}(m)$，环境 ecosystem 是：

$$
\mathcal E=\{(\mathcal D^{(N)}(m),\mathcal F(m)) \mid m\in\mathcal M\}
$$

这一步把“LLM 生成工具”变成“LLM 生成后必须执行验证”。没有 execution gate，环境合成会很快变成漂亮但不可用的 API 幻觉。

#### Environment Taxonomy

Agent-World 对 thousands of environment themes 做 hierarchical clustering，得到 50 个 second-tier labels，再由标注者合并成 20 个 first-tier types，形成 20 一级类、50 二级类、2000+ 三级主题。

taxonomy 的作用不是展示好看，而是后面的 arena construction 需要 stratified sampling。没有 taxonomy，self-evolving 诊断很容易偏到少数高频环境。

### 7.3 Verifiable Task Synthesis

Agent-World 的任务合成分两条路径。

#### Graph-based task synthesis

适合线性或近线性的工具依赖，例如：

```text
search customer -> get order -> update shipment -> verify notification
```

它先构造 tool graph：

- strong dependency：后一个工具严格依赖前一个工具输出；
- weak dependency：后一个工具可以用前一个输出，也可以从别处获得；
- independent edge：无直接依赖，作为 fallback 保证图连通。

然后在图上 random walk 得到 tool-call sequence，填充参数，sandbox 执行得到 trace 和 final result，再让 LLM 把内部工具链改写成自然用户任务。为了防止泄漏，任务描述不能暴露 tool names 或 database schema。

难度扩展方式包括：

- 增加 random walk 最大步数；
- 提高 weak/independent edge 采样概率；
- 改写任务描述，隐藏执行逻辑。

#### Programmatic task synthesis

适合非线性任务，例如条件分支、循环、聚合、跨数据库过滤排序。

流程是：

1. LLM 生成复杂 task query；
2. LLM 作为 solver 生成 end-to-end Python solution code；
3. sandbox 执行，报错则 ReAct loop 修复；
4. 执行成功得到 ground-truth answer；
5. 再生成 verification script $V_{code}(a,a^*)$，检查候选答案和数据库状态是否满足约束。

这条路径的重要性在于：真实工具任务不总是简单链式调用，很多任务本质上是“调用工具后做程序化分析”。只靠 tool graph 会低估复杂度。

### 7.4 Continuous Self-Evolving Agent Training

![Agent-World self-evolving training](images/fig4_method_agent_world_self_evolving.png)

**图示内容**：Agent-World 的自进化训练框架。  
**关键信息**：训练不是一次性跑完，而是评估、诊断、定向合成、继续 RL 的闭环。  
**与正文对应**：这张图对应 Multi-Environment Agent RL 和 Self-Evolving Agent Arena。

训练 rollout 是三方闭环：

```text
LLM policy -> tool interface/runtime -> database state -> structured observation -> LLM policy
```

reward 分两类：

- graph-based tasks：用 rubric-conditioned LLM-as-judge 检查 schema matching、fact checking 等 criteria；
- programmatic tasks：执行验证脚本 $V_{code}$，检查答案或数据库状态。

策略更新采用 GRPO：

$$
J_{\text{GRPO}}(\theta)
=
\mathbb{E}
\left[
\frac{1}{G}\sum_i
\frac{1}{|y_i|}\sum_t
\min(r_{i,t}(\theta)\hat A_{i,t},
\text{clip}(r_{i,t}(\theta),1-\epsilon,1+\epsilon)\hat A_{i,t})
-\beta D_{KL}(\pi_\theta || \pi_{ref})
\right]
$$

这里的重点不是 GRPO 公式本身，而是 advantage 来自可执行环境 reward。没有可靠 reward，RL 只是把 simulator 的偏差放大。

### 7.5 Self-evolving loop：Agent-World 相对 AWM 的关键新增

AWM 的环境生成基本是一轮 pipeline。Agent-World 把环境 ecosystem 变成 diagnostic arena：

```text
policy pi_r
  -> held-out arena fresh tasks
  -> agent-tool-database rollouts
  -> diagnosis agent analyzes failure traces
  -> weak environments + generation guidelines
  -> targeted task synthesis / database complexification
  -> continue GRPO
  -> policy pi_{r+1}
```

诊断 agent 的输入包括：

- per-task failure traces；
- tool logs、intermediate observations、validator feedback；
- 按环境和 taxonomy category 统计的错误分布；
- tool schemas 和 database descriptions。

输出是：

- weak environments 排名；
- 每个环境的 task-generation guidelines，例如错误工具使用、状态更新错误、长链规划失败。

这比“多生成一些任务”更强。它让环境合成围绕当前 policy 的短板展开，形成 curriculum。

### 7.6 Agent-World 的实验读法

Agent-World 报告了 1978 个过滤后环境、19822 个 distinct tools。每个环境平均超过 10 个工具，任务至少 7 轮交互，平均超过 20 轮。

主结果表里：

- Agent-World-8B：MCP-Mark avg 8.9，BFCL V4 avg 51.4，Tau2-Bench avg 61.8；
- Agent-World-14B：MCP-Mark avg 13.3，BFCL V4 avg 55.8，Tau2-Bench avg 65.4；
- EnvScaler-8B：MCP-Mark avg 5.6，BFCL V4 avg 47.6，Tau2-Bench avg 37.9；
- AWM-14B：MCP-Mark avg 5.1，BFCL V4 avg 42.4，Tau2-Bench avg 39.0。

环境规模分析里，训练环境从 0、10、100、500、1000 到 1978 增加，四个代表 domain 平均分从 18.4% 到 38.5%，提升 20.1 点。10 到 100、100 到 500 的收益最大，500 到 2000 仍有正收益但边际变小。

self-evolving 分析里：

| Model / Round | Tau2-Bench | BFCL-V4 | MCP-Mark(Postgres) |
|---|---:|---:|---:|
| Agent-World-14B base | 60.2 | 52.4 | 29.5 |
| +1 round | 63.5 | 54.9 | 36.3 |
| +2 rounds | 65.4 | 55.8 | 38.1 |
| EnvScaler-8B base | 37.9 | 47.6 | 9.5 |
| +1 round | 40.2 | 49.1 | 13.9 |
| +2 rounds | 41.6 | 50.0 | 15.1 |

这张表说明 self-evolving loop 不只是 Agent-World 初始化有效，对 EnvScaler 这种已有 baseline 也能继续榨出提升。最大收益出现在 MCP-Mark，因为它更依赖真实 MCP server 交互、状态跟踪和复杂工具链。

![Agent-World statistics](images/fig5_result_agent_world_stats.png)

## 8. 横向对比：这些论文到底差在哪里

| 论文 | 主要交付物 | 环境是否可执行 | 状态后端 | 反馈/奖励 | 适合回答的问题 |
|---|---|---|---|---|---|
| Simia | simulated feedback / trajectories | 否，主要靠 LLM 模拟 | LLM latent state | LLM feedback | 模拟经验能否低成本训练 agent |
| From Word to World | text world model 评估框架 | 部分，text env 设定 | text latent state | fidelity / utility eval | LLM 能否当 world model |
| Web World Models | web-code world substrate | 是 | web code / app state | 取决于具体 world | code + LLM 如何结合开放世界 |
| EnvScaler | programmatic tool environments | 是 | programmatic skeleton | rule-based validator | 如何规模化 tool-interactive sandbox |
| ScaleEnv | from-scratch interactive envs | 是 | synthesized tool/runtime | executable verification | 环境数量和泛化能力关系 |
| AWM | 1000 SQL-backed MCP envs | 是 | SQLite | code-augmented judge | 合成软件式环境能否训练 RL agent |
| Agent-World | MCP-grounded evolving arena | 是 | web-mined DB + tools | rubric / code verifier / diagnosis | 真实工具生态 + 自进化训练如何闭环 |

这张表可以看出领域的重心转移：

1. 从“生成文本反馈”转向“生成可执行系统”；
2. 从“给任务配轨迹”转向“给 agent 一个可反复交互的世界”；
3. 从“固定 synthetic corpus”转向“根据 agent failure 动态刷新环境任务”。

## 9. 领域发展趋势

### 趋势一：从 data scaling 到 world distribution scaling

LLM 预训练时代的 scaling 主要是 token、参数、compute。Agent 训练里的 scaling 变量变了：agent 不是只预测下一个 token，而是在环境里采取动作、改变状态、观察反馈。

因此更关键的分布不只是文本分布，而是：

$$
p(\mathcal{E}),\quad p(x \mid \mathcal{E}),\quad p(\tau \mid \mathcal{E}, x)
$$

2605.18181 的价值就在这里：它把“扩任务”和“扩环境”拆开，让后续工作可以明确自己到底在 scale 什么。

### 趋势二：verifiability 正在压过纯开放性

LLM simulator 的开放性很好，但 RL 训练更需要稳定 reward。只要 reward 有系统性偏差，policy 就会学会 exploit。

所以 programmatic environment synthesis 的吸引力来自：

- transition 是代码执行出来的；
- state 在数据库或文件系统里；
- verifier 可以读取状态差异；
- task 可以被重复执行、reset、并行 rollout。

这也是 AWM 和 Agent-World 都走 database-backed / executable tools 的原因。

### 趋势三：MCP 让环境合成有了统一接口

MCP 的作用不只是“多一个工具协议”。它让不同工具环境能以统一方式暴露给 agent：

```text
list tools -> inspect schema -> call tool -> receive structured observation
```

AWM 用 MCP-style interface 暴露 synthetic tools；Agent-World 进一步从 Smithery MCP servers 读取真实 specifications，把环境主题和工具 schema 锚到现有生态。

如果未来 agent 训练要覆盖真实 SaaS、数据库、文件系统、浏览器、代码仓库，类似 MCP 的统一接口几乎是基础设施级前提。

### 趋势四：任务难度从“长链调用”走向“程序化控制流”

早期 tool-use task 往往是链式调用：A 输出给 B，B 输出给 C。Agent-World 的 programmatic task synthesis 说明这不够。真实任务经常需要：

- 条件分支；
- 循环尝试；
- 多表/多文件聚合；
- 排序、过滤、统计；
- 根据中间结果选择下一组工具。

因此，environment synthesis 不能只生成 tool graph，还要能生成 solution code 和 verification code。

### 趋势五：self-evolving arena 是下一阶段主战场

AWM 的 limitation 已经指出 fixed pipeline 的天花板。Agent-World 给出的答案是 self-evolving arena。

这个方向的本质是把环境从“训练数据来源”升级成“诊断系统”：

- 环境暴露 agent 当前弱点；
- diagnosis agent 把弱点结构化；
- synthesis pipeline 生成针对性新任务；
- RL 更新后再测。

这很像人类学习：不是随机刷题，而是通过错题定位知识盲区，再做专项练习。

## 10. 深度理解 Q&A

### Q1：为什么多生成任务不等于 environment scaling？

因为任务变化不一定改变 agent 面对的可执行规则。假设同一个 CRM 系统里生成 10000 个任务：查客户、改地址、创建发票、关闭工单。动作接口、数据库 schema、状态转移、观测格式、reward verifier 都没变，这更像 task scaling。

environment scaling 要求规则本身变化。例如从 CRM 切到 GitHub repository management，工具 schema、状态对象、错误模式、权限逻辑、反馈结构都变了。agent 需要重新理解环境 affordance，而不是只换一个目标。

### Q2：为什么 LLM simulator 不够？

LLM simulator 的问题不是“完全没用”，而是它承担不了强 reward substrate。

在 RL 中，policy 会不断寻找提高 reward 的行为。如果 simulator 对状态转移的实现不严格，agent 可能学到 simulator 的漏洞。例如工具明明没有成功写入数据库，simulator 却在下一轮反馈里默认已经成功；或者 agent 给出模糊答案，LLM judge 因为上下文合理就判通过。

Code/database-backed environment 把关键事实落在外部状态里。订单有没有创建、文件有没有更新、数据库字段有没有变化，可以通过程序检查，而不是只靠语言判断。

### Q3：为什么 AWM 要先生成 task 再生成 database 和 tool？

这很像软件工程：需求先行。任务描述了用户会做什么，数据库和 API 要服务这些需求。

如果先凭空生成数据库，很容易生成大量无关表和字段，后面的任务不一定可解。AWM 先生成 task，再让 database schema、sample data、interface endpoint 都围绕 task 可执行性展开，能提高 end-to-end consistency。

### Q4：Agent-World 相比 AWM 的关键进步是什么？

AWM 的亮点是 code-driven + SQL-backed + MCP-style synthetic environments。Agent-World 的进步主要有两点。

第一，grounding 更强。AWM 从 scenario names 出发造 synthetic apps；Agent-World 从 Smithery MCP servers、tool docs、industrial PRDs、web mining 出发，让环境主题、工具、数据库更贴近真实工具生态。

第二，训练是闭环。AWM 主要是一轮生成环境后训练；Agent-World 用 arena 诊断当前 policy 的弱点，再定向合成任务和扩展数据库，继续 RL。

### Q5：为什么 Agent-World 要同时有 graph-based 和 programmatic task synthesis？

因为两者覆盖的任务结构不同。

Graph-based synthesis 擅长生成顺序依赖清楚的工具链，例如“先查用户，再查订单，再更新物流”。它能通过 tool graph 控制调用路径长度和依赖强弱。

Programmatic synthesis 擅长生成更复杂的控制流，例如“遍历所有候选订单，筛选金额超过阈值且过去 30 天状态变化异常的记录，再按地区聚合”。这种任务需要循环、条件、聚合、排序，单纯 random walk 很难表达。

两者合起来，任务分布才不只停留在长链调用，而能覆盖更真实的数据处理和决策流程。

### Q6：为什么 self-evolving loop 对 MCP-Mark 提升最大？

MCP-Mark 更依赖真实 MCP server 交互、状态跟踪和工具链组合。普通 environment scaling 可能让模型学到一些通用 tool-use pattern，但 MCP-Mark 的错误经常是环境特异性的：某个 server 的 schema 理解错、某种状态更新顺序错、某个 observation 字段误读。

self-evolving loop 的诊断输入正好包含 tool logs、intermediate observations、validator feedback 和 environment metadata。它能把失败定位到具体环境和具体能力缺口，再生成针对性训练任务。所以它在 MCP-Mark(Postgres) 上从 29.5 到 38.1 的提升，比 BFCL 和 Tau2 更明显。

### Q7：这些 synthetic environments 会不会让 agent 学到假世界？

会，这是这条路线必须正视的风险。合成环境如果和真实工具生态差异太大，agent 可能学会 synthetic artifacts。

应对方式有三类：

- 更强 grounding：Agent-World 用真实 MCP metadata、tool docs、web-mined databases；
- 更强 validation：编译、单测、sandbox execution、database-state verifier；
- 更强评测：必须在 held-out real-world-like benchmarks 上测，而不是只测同源 synthetic tasks。

即使这样，synthetic-to-real gap 也不会消失。它更像可控训练场，不是部署环境的完全替身。

### Q8：这个方向和传统 benchmark 有什么关系？

benchmark 仍然需要，但角色变了。

过去 benchmark 是主要环境来源；现在 benchmark 更像外部分布测试。训练环境可以通过 synthesis 大量扩展，benchmark 用来检查 agent 是否真的学到跨环境策略，而不是记住训练环境。

ARE/Gaia2 这类工作扩展的是评测基础设施；AWM/Agent-World 扩展的是训练 substrate。未来两者可能合并：同一个 environment platform 同时支持 training、diagnosis、evaluation 和 curriculum generation。

## 11. 推荐阅读顺序

1. 先读 [Scalable Environments Drive Generalizable Agents](https://arxiv.org/abs/2605.18181)。它解决概念问题：什么才算 environment scaling。
2. 再读 [Environment Scaling for Interactive Agentic Experience Collection](https://arxiv.org/abs/2511.09586)。它用 GEF loop 解释环境如何生产经验。
3. 接着读 [EnvScaler](https://arxiv.org/abs/2601.05808)、[ScaleEnv](https://arxiv.org/abs/2602.06820)、[RandomWorld](https://aclanthology.org/2025.emnlp-main.936/)。这一组理解 programmatic synthesis 的基本形态。
4. 然后读 [Agent World Model](https://arxiv.org/abs/2602.10090)。这是 code/database/MCP-style environments 的清晰系统论文。
5. 再读 [ASTRA](https://arxiv.org/abs/2601.21558) 和 [AutoForge](https://arxiv.org/abs/2512.22857)。这一组看 trajectory、arena、RL stability 怎么结合。
6. 补读 [Simia](https://arxiv.org/abs/2511.01824)、[From Word to World](https://arxiv.org/abs/2512.18832)、[Web World Models](https://arxiv.org/abs/2512.23676)。理解 LLM/world-model simulation 的价值和边界。
7. 最后读 [Agent-World](https://arxiv.org/abs/2604.18292)。它把前面的环境合成、真实工具生态、任务验证、诊断和 continual RL 串成闭环。

## 12. 总结与判断

### 这条线真正解决的问题

LLM agents 的难点不只是“知道工具怎么调用”，而是在多环境、多状态、多工具、多轮反馈中学会可靠行动。静态轨迹能教格式，benchmark 能测能力，但都不够支撑大规模 RL。environment synthesis 的目标，是制造足够多、足够真实、可执行、可验证、可重置的训练世界。

### 当前最稳的技术路线

短期看，programmatic / database-backed / MCP-style environments 最稳。原因不是它最开放，而是它能给 RL 提供稳定 state transition 和 reward signal。AWM 已经证明这条路能规模化；Agent-World 进一步说明，如果把真实 MCP metadata 和 web-mined data 接进来，泛化和 realism 还能继续提升。

### 最大未解问题

1. 合成环境的 semantic bug 仍难彻底发现；
2. verifier 可能不完整，尤其复杂业务状态和安全约束；
3. synthetic-to-real gap 仍存在；
4. self-evolving loop 依赖 diagnosis agent，本身也可能误诊；
5. 训练出更强 tool-use agent 的同时，也会增加错误状态变更、越权调用、不可逆操作等安全风险。

### 对领域发展的判断

下一阶段的竞争点不会只是“谁生成更多任务”，而是：

- 谁能生成更真实的 executable rule-set；
- 谁能证明 reward/verifier 可靠；
- 谁能让环境覆盖真实工具生态；
- 谁能把 agent failure 自动转化成下一轮 curriculum；
- 谁能在 synthetic training 和 real-world deployment 之间建立可信评测链。

Agent-World 的价值就在这里：它把 environment synthesis 从一次性数据生产，推进到可诊断、可刷新、可持续训练的 arena。
