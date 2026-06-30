# Scalable Environments Drive Generalizable Agents 阅读笔记

> **论文**：Scalable Environments Drive Generalizable Agents  
> **作者**：Jiayi Zhang, Fanqi Kong, Guibin Zhang, Maojia Song 等  
> **发表**：arXiv 2026  
> **论文文件**：[paper.pdf](paper.pdf)  
> **阅读时长**：约 18 分钟  
> **难度**：3/5，需要了解 LLM agents、tool-use、RL 与 benchmark 评测  
> **前置知识**：POMDP、agent trajectory、task distribution、environment / simulator 区分

## TL;DR

这篇 position paper 解决的是概念混乱：很多工作都自称 environment scaling，但有些只是多采 trajectory，有些只是多造 task。论文把环境定义成可执行规则集，并用 trajectory scaling、task scaling、environment scaling 三分法说明：真正的环境扩展必须改变 agent 可感知的动作接口、状态转移、观测或反馈信号。

## 论文概述

**问题**：agent 领域把 trajectory、task、environment 三种不同扩展混在一起，导致方法比较和泛化讨论失真。

**方案**：把环境形式化为 executable rule-set，并以“主要交付物”和“规则集是否改变”为判别标准，建立环境扩展 taxonomy。

**主要内容**：

1. 定义 trajectory scaling、task scaling、environment scaling 的边界。
2. 提出 programmatic generators 与 generative world models 两种环境扩展范式。
3. 给出环境套件的评估标准：executability、signals、coverage、complexity、efficiency。

## 背景与动机

LLM agent 的能力不再只取决于语言建模，也取决于它能否在不同世界中行动。一个能在固定 browser benchmark 中完成任务的 agent，不一定能迁移到数据库、CRM、代码仓库或金融分析工具，因为这些环境的接口、状态对象、反馈方式都不同。

论文指出，当前“environment scaling”一词被过度泛化：

- 在固定 benchmark 中采更多成功/失败轨迹；
- 在固定工具接口中生成更多用户任务；
- 真正构造新的可交互环境；
- 用 world model 生成开放世界。

这些做法都能增加经验，但它们训练出的泛化能力不同。前两者主要改善固定规则内的表现；只有第三类才直接训练跨规则集适应。

## 核心方法

### 环境作为可执行规则集

论文把环境写成：

$$
\mathcal{E}=(\mathcal{S}, \mathcal{A}, T, \mathcal{O}, \Omega, \mathcal{Y})
$$

各项含义：

- $\mathcal{S}$：状态空间，例如数据库、文件系统、网页 DOM、物理世界状态；
- $\mathcal{A}$：动作接口，例如 tool schema、browser primitive、API endpoint；
- $T$：状态转移函数，动作执行后环境如何变化；
- $\mathcal{O}$：观测空间；
- $\Omega$：观测生成接口，状态如何转成 agent 可见反馈；
- $\mathcal{Y}$：环境信号，例如 reward、verifier、unit test、judge。

这个定义的好处是把“环境”从自然语言描述拉回可执行对象。只有当这些可执行规则发生变化，agent 面对的世界才真的变了。

### 三种 scaling 的边界

#### Trajectory scaling

扩展的是：

$$
p(\tau \mid \mathcal{E}, x)
$$

环境和任务基本固定，只是收集、筛选或合成更多 interaction traces。典型交付物是 trajectory buffer：成功 demonstrations、失败尝试、self-correction traces。

直觉：同一个游戏同一关，多打几遍，积累更多打法。

#### Task scaling

扩展的是：

$$
p(x \mid \mathcal{E})
$$

环境规则固定，只生成更多目标、约束和初始条件。典型交付物是更大的 task suite。

直觉：同一个 CRM 系统里，多生成“查询客户”“更新地址”“生成账单”等任务，但工具接口和状态转移逻辑不变。

#### Environment scaling

扩展的是：

$$
p(\mathcal{E})
$$

动作接口、状态转移、观测机制或反馈信号发生 agent 可感知变化。典型交付物是新的 interactable environment instance 或 generator。

直觉：从 CRM 系统切到 GitHub repository management，再切到金融报表环境。agent 需要重新理解可用动作、状态对象和反馈结构。

![taxonomy](images/fig1_method_taxonomy.png)

**图示内容**：论文把 trajectory、task、environment 三种扩展放在同一张图中。  
**关键信息**：三种扩展可以嵌套，但判别时要看主要交付物，以及 executable rule-set 是否变化。  
**与正文对应**：Section 3 的 taxonomy。

### 行为可区分性

论文还给出一个更严格的直觉：两个环境即便内部代码不同，如果 agent 在可观察交互中无法区分它们，那它们对 agent 来说不构成有效的环境扩展。

形式上，令 $z_t=(o_t,a_t,y_t)$ 表示一条可观察交互记录，定义行为距离：

$$
d_{\mathrm{beh}}(E,E';H,\Pi)=
\sup_{\pi\in\Pi}
D(P(z_{1:H}\mid \pi,E),P(z_{1:H}\mid \pi,E'))
$$

如果这个距离为 0，说明在给定 horizon 和 probing policy 下，两个环境对 agent 不可区分。environment scaling 应该扩展 behaviorally distinct interaction processes。

### 两条环境构造范式

#### Programmatic generators

Programmatic generator 显式生成可执行规则：

$$
\mathcal{E}=g_\theta(z)
$$

其中 $z$ 控制 layout、entities、objectives、constraints 等。优点是：

- 可复现：同一 seed 能重新生成同一环境；
- 可验证：unit tests、invariants、reward checks 可以直接跑；
- 可控：可以单独改变 action interface、transition、observation 或 feedback；
- 适合 curriculum：按复杂度、branching factor、feedback sparsity 调难度。

局限是语义丰富度可能不足。如果世界只是程序化规则，内容容易模板化。

#### Generative world models

Generative world model 从 prompt 生成 interactive world：

$$
\mathcal{E}\sim p_\phi(\mathcal{E}\mid u)
$$

它更开放，能覆盖更多视觉、物理、叙事和社会场景。但问题是 validity、controllability、consistency、verifiability 更难保证。

论文的判断不是二选一，而是互补：programmatic generators 提供可验证规则 scaffold，world models 提供语义和开放性。

## 实验与证据

这篇是 position/taxonomy paper，不做大规模训练实验。它的证据形式是概念归纳和方法分类，而不是 benchmark 数字。

读这篇时不要按“方法是否 SOTA”来评价，而要看它是否提供了可操作的分类标准。它最有用的地方是给后续论文定位：

- Simia 更接近 trajectory / simulated experience scaling；
- InfiniteWeb 处于 task scaling 和 environment scaling 边界；
- EnvScaler、ScaleEnv、AWM、Agent-World 更接近真正的 environment scaling；
- Agent-World 还进一步把 environment scaling 接到 self-evolving curriculum。

## 深度理解问答

### Q1：为什么“多任务”不一定是环境扩展？

因为任务目标变了，不代表规则变了。同一套 API 下生成更多目标，agent 仍然面对相同 action schema、相同 transition、相同 observation 格式和相同 verifier。这训练的是固定规则下的目标泛化，而不是跨规则适应。

### Q2：为什么 environment scaling 比 task scaling 更难？

task scaling 可以只生成自然语言目标和答案；environment scaling 必须生成可重复 rollout 的规则系统。这个系统要能运行、能 reset、能暴露动作、能返回观测，还要能给可靠信号。任何一个环节不稳定，RL 都会学到错误偏差。

### Q3：Programmatic generator 会不会太“假”？

会。这是论文承认的主要风险。解决方向不是放弃程序化，而是在可验证 scaffold 里引入丰富内容变量。例如 Web World Models 让 code 管状态和规则，让 LLM 生成内容和叙事。Agent-World 则用真实 MCP metadata 和 web-mined databases 给程序环境增加 grounding。

### Q4：这篇论文对读 Agent-World 有什么帮助？

它提供了判断 Agent-World 的标准。Agent-World 不只是 task scaling，因为它生成了数据库、工具接口、状态转移和 verifier；也不只是 one-shot environment scaling，因为它用诊断闭环持续刷新任务和环境。用这篇的术语说，Agent-World 把 $p(\mathcal{E})$ 作为训练基础设施，并把环境变成 adaptation curriculum。

## 总结

### 价值

- 给 environment scaling 建立清晰边界；
- 解释为什么固定环境中的 task/trajectory 增长不足以训练 general agents；
- 把 programmatic generators 和 generative world models 放进同一框架。

### 局限

- 缺少直接实验验证；
- 对复杂真实工具生态中的安全、权限和不可逆动作讨论较少；
- taxonomy 很适合研究定位，但不能替代具体系统里的工程验证。

### 适用场景

这篇适合作为读 EnvScaler、ScaleEnv、AWM、Agent-World 的第一篇。先有这把尺子，再读具体系统，才能看清它们到底是在扩 task、扩 trajectory，还是扩真正的 executable environment distribution。
