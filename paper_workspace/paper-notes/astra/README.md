# ASTRA 阅读笔记

> **论文**：ASTRA: Automated Synthesis of agentic Trajectories and Reinforcement Arenas  
> **作者**：Xiaoyu Tian, Haotian Wang, Shuaiting Chen, Hao Zhou 等  
> **发表**：arXiv 2026  
> **论文文件**：[paper.pdf](paper.pdf)  
> **阅读时长**：约 22 分钟  
> **难度**：4/5，需要了解 tool-call graph、SFT、online RL、verifiable environments  
> **前置知识**：trajectory synthesis、QA decomposition、verl/GRPO、tool-use benchmark

## TL;DR

ASTRA 把 tool-agent 训练拆成两部分：用 tool-call graph 合成多轮轨迹做 SFT，用 QA-derived、code-executable、rule-verifiable environments 做 online RL。它的关键 insight 是 SFT 和 RL 不该二选一：SFT 提供广覆盖工具使用模式，RL 在可验证环境中继续提升长程决策和错误恢复。

## 论文概述

**问题**：现有 tool-agent 训练要么依赖人工，要么环境不可验证，要么只做 SFT 或只做 RL，难以稳定训练长程多轮 tool-use。

**方案**：提出 ASTRA，一个端到端自动化框架，合成 agentic trajectories 和 reinforcement arenas，并用 SFT + online RL 统一训练。

**主要内容**：

1. 基于 tool-call graph 的 trajectory synthesis pipeline，用于 SFT。
2. 基于 QA semantic topology 的 environment synthesis pipeline，用于 rule-verifiable multi-turn RL。
3. 用 F1-style trajectory-level reward 同时优化任务完成和工具调用效率。

## 背景与动机

tool-use agent 需要两类能力：

- 广泛工具使用模式：知道工具如何组合，如何根据工具反馈继续规划；
- 在线探索能力：在多轮环境里从错误中恢复，并在真实反馈下优化策略。

SFT-only 学不到在线试错；RL-only 又受限于初始模型能力，探索空间过大。ASTRA 的设计是先用合成轨迹给模型打底，再用可验证 arena 做在线强化。

## 核心方法

### 整体架构

ASTRA 有两个合成管线：

```text
Tool-call graph -> multi-turn trajectories -> SFT

QA traces -> decomposed reasoning topology
          -> code-executable environments
          -> rule-verifiable rollouts
          -> online RL
```

### SFT: Tool-chain trajectory synthesis

ASTRA 利用工具调用图的静态拓扑生成多轮轨迹。它不是随机调用工具，而是根据 tool graph 生成有结构的数据流。

#### Tool Document Collection

ASTRA 从开放 MCP registries、API platforms、内部规格和公开数据集中收集 tool documents，再统一成 OpenAI tool-calling schema。过滤规则包括：

- MCP server 至少有 3 个 tools/functions；
- tool description 足够清楚；
- schema 能可靠转换到统一格式。

过滤后保留：

- 1585 个 MCP servers；
- 19036 个 tool documents；
- 覆盖 41 个 domains。

#### Tool-Chain Construction

对每个 MCP server，ASTRA 用 LLM 共同生成：

- 一个 tool-relative task；
- 一条可能解决它的 tool-chain。

随后把多条合成 chain 聚合成 directed transition graph，再在图上做 length-bounded random walks 采样候选 chains。候选链还要通过两类验证：

- inter-tool dependency：后续工具参数能被任务或前序工具输出支持；
- task-chain coherence：任务不是无意义或和链不匹配。

#### Task Construction And Augmentation

任务来自两路：

- chain-conditioned construction：围绕已验证工具链生成任务，保证可执行；
- server-only construction：只给 server spec 生成任务，增加覆盖。

然后做 diversity、complexity、persona-conditioned augmentation，并用 question quality、scenario realism、tool-use necessity 三个分数过滤。

轨迹质量通过多个维度评估：

- Tool-response Context Understanding (TCU)：是否理解每轮工具反馈；
- Tool-response Context-conditioned Planning (TCP)：是否基于反馈规划下一步；
- Tool call status：工具调用是否成功；
- conciseness：是否避免冗余；
- final response faithfulness：最终答案是否忠实于轨迹。

这些指标聚合成 trajectory-level score，用来过滤和训练。

ASTRA 的 SFT 数据集包含 54885 条多轮会话、580983 条 messages，平均每条 10.59 messages、4.42 次工具调用，覆盖 6765 个 unique tool functions。

### RL: QA-derived reinforcement arenas

ASTRA 的 RL 环境来自 QA traces。它把 decomposed QA reasoning 转成可以执行的 Python 环境：

- 每个 sub-question / reasoning step 对应环境中的可验证子目标；
- 环境是 independent、code-executable、rule-verifiable；
- reward 来自规则和最终任务完成情况。

这种做法把抽象 QA 推理转换为 agent 可以实际操作的 arena。

#### Environment Synthesis

对一个 decomposed QA trace：

```text
tau = {(q_i, a_i, d_i)}_{i=1}^m
```

每个 triplet 表示一个 sub-question、ground-truth answer 和依赖集合。ASTRA 跳过 leaf nodes，为非叶子 sub-tasks 合成 sub-environments。

流程：

1. 用 LLM 生成 tool specification；
2. 扩展参数列表和枚举空间，提高复杂度；
3. 生成 tool invocation statement；
4. 生成 Python tool implementation；
5. 在 sandbox 中执行验证，要求结果包含目标答案 `a_i`；
6. 多次失败则重试。

#### Sub-Environment Merging

为了避免 action space 膨胀，ASTRA 识别功能相同但参数不同的 sub-questions，例如多个城市的天气查询。它把这些 sub-environments 合并成一个工具，通过扩展内部数据结构覆盖多个参数值。

RL 数据集包含 6596 个样本，覆盖 real estate、e-commerce、healthcare 等领域。平均 4.37 reasoning hops，28794 个 sub-questions 中 91.3% 需要外部工具调用。

### F1-style trajectory reward

ASTRA 不只奖励完成任务，也奖励工具使用效率。它用类似 F1 的方式平衡：

- recall：是否完成了应完成的 sub-tasks；
- precision：是否避免了冗余或无关工具调用。

最终 trajectory-level reward 是 precision 和 recall 的 harmonic mean。

论文中的定义是：

```text
r = solved_subtasks / total_subtasks
p = solved_subtasks / (tool_calls + epsilon)
reward = 2pr / (p + r)
```

直觉：只看 recall，agent 可能狂调工具直到碰到答案；只看 precision，agent 可能过于保守。F1-style reward 同时约束完成度和效率。

### Irrelevant-tool mixing

ASTRA 在训练时混入任务无关工具，迫使模型在大工具空间中筛选正确工具。这更接近真实部署：agent 很少只拿到刚好够用的工具集。

具体做法是对全局 tool pool 去重后，用 Qwen3-Embedding-8B 嵌入 tool document，再按与任务内工具的相似度划分 high/medium/low 三个 band，从每个 band 采样无关工具。这样模型既会遇到很像的干扰工具，也会遇到语义较远的工具。

### Adaptive Batch Filling

ASTRA 的 RL 基于 GRPO。若一个 group 里的所有 rollout reward 相同，advantage 为 0，就没有学习信号。ASTRA 使用 adaptive batch filling：只把 reward variance 非退化的样本放入有效 batch，保证每个优化步都有足够 learning-active samples。

## 实验分析

ASTRA 在多个 agentic tool-use benchmarks 上评估 Qwen3-14B 和 Qwen3-32B。

关键趋势：

- SFT 阶段带来稳定提升，说明 tool-chain trajectory 对基础 tool-use competence 有帮助；
- RL 阶段带来更大提升，说明可验证在线环境能进一步改善长程决策；
- irrelevant-tool mixing ablation 显示，完全去掉无关工具会让部署场景适应变差；
- reward ablation 显示，只用 recall 或 precision 都不如 F1-style reward。

论文报告的代表性结果：

- Ours-14B-SFT overall 从 44.55 提升到 50.45，RL 进一步到 57.70；
- Ours-32B-SFT overall 从 49.70 提升到 52.30，RL 进一步到 63.70；
- ACEBench overall 上，14B RL 达 68.96，32B RL 达 71.88；
- ASTRA-32B-Thinking-v1 在公开对比中多个指标达到同规模强结果。

行为分析显示，SFT 会压缩输出长度，像 demonstration-style pattern；RL 让模型重新增加探索和 reasoning，但不会退回原始模型那种过长轨迹。

## 深度理解问答

### Q1：ASTRA 为什么要同时做 SFT 和 RL？

SFT 用来提供稳定的初始工具调用能力，降低 RL 探索难度；RL 用来训练模型在环境反馈下调整策略。二者解决的问题不同，不是替代关系。

### Q2：QA traces 为什么能转成 RL environments？

QA decomposition 本身包含语义依赖：先求什么、后求什么、哪些中间结果支撑最终答案。ASTRA 把这些依赖映射成可执行环境和 verifiable sub-goals，使抽象推理变成可互动任务。

### Q3：F1-style reward 为什么比单一成功率更好？

单一成功率只看最终是否完成，无法惩罚冗余工具调用。F1-style reward 同时衡量完成度和效率，让 agent 学会“做对”也学会“少做无关动作”。

### Q4：ASTRA 在 environment synthesis 脉络中处于什么位置？

它是 trajectory scaling 和 environment scaling 的桥接工作。它既合成 SFT 轨迹，又构造 rule-verifiable arenas。和 AWM/Agent-World 相比，它更强调 SFT/RL 训练配方和 trajectory-level reward。

它的环境 grounding 来自 QA semantic topology 和 sandboxed Python tools，而不是 MCP server 的完整真实状态后端。这让它更适合构造可验证训练 arena，但和真实 SaaS/MCP 环境仍有距离。

## 总结

### 价值

- 把 tool-call graph 轨迹合成和可验证 RL arena 合并；
- 明确展示 SFT 与 RL 的互补作用；
- 用 F1-style reward 解决工具调用完成度和效率的平衡。

### 局限

- 依赖 QA decomposition 到环境的映射质量；
- 代码环境合成成本较高，论文也提出未来要先 refine/verify QA topology 再生成 code；
- arena 与真实工具生态的 grounding 不如 Agent-World；
- 多轮用户交互仍是未来扩展方向。

### 适用场景

ASTRA 适合用来理解“轨迹合成”和“环境合成”如何共同服务 agent training。它不是纯环境平台论文，而是训练体系论文。
