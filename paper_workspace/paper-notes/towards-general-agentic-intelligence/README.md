# Towards General Agentic Intelligence via Environment Scaling 阅读笔记

> **论文**：Towards General Agentic Intelligence via Environment Scaling  
> **系统名**：AgentScaler  
> **作者**：Runnan Fang, Shihao Cai, Baixuan Li, Jialong Wu, Guangyu Li, Wenbiao Yin, Xinyu Wang, Xiaobin Wang, Liangcai Su, Zhen Zhang, Shibin Wu, Zhengwei Tao, Yong Jiang, Pengjun Xie, Fei Huang, Jingren Zhou  
> **机构**：Tongyi Lab, Alibaba Group  
> **发表**：arXiv 2025  
> **论文文件**：[paper.pdf](paper.pdf)  
> **阅读时长**：约 25 分钟  
> **难度**：4/5，需要了解 function calling、tool graph、database-backed environment、agent SFT  
> **前置知识**：tool-use agent、graph clustering、Louvain、τ-bench、ACEBench

## TL;DR

AgentScaler 把大量 API 先组织成领域工具图，再为每个领域生成数据库 schema 和可执行 Python tool code，最后用模拟用户-代理交互收集 trajectories 做两阶段 SFT。它的核心 insight 是：function calling 能力来自“多样环境中的交互经验”，而环境可以被抽象成 read/write database。和 AWM/Agent-World 相比，它更偏 SFT 数据生产和 tool graph scaling，还没有把 RL/self-evolution 放到主流程里。

## 论文概述

**问题**：agentic data 稀缺，已有 synthetic trajectory 方法常常依赖手工环境，难以规模化覆盖真实 API 的多样性。

**方案**：提出系统化 environment scaling pipeline：收集 30000+ APIs，构造 tool dependency graph，聚类成 1000+ domains，再为每个 domain 生成 database schema、tool code、初始状态、工具序列和 user intent。

**主要内容**：

1. 将 function call 解释成对环境数据库的 read/write 操作。
2. 用 graph clustering 将工具空间分解为 domain environments。
3. 用 programmatic materialization 把工具实现为可执行代码。
4. 用 simulated human-agent interplay 收集 trajectories。
5. 训练 AgentScaler-4B/8B/30B-A3B，在 τ-bench、τ2-Bench、ACEBench 上取得较强结果。

## 背景与动机

function calling 让 LLM agent 能连接现实世界，但训练这种能力需要 agent 自己在环境中执行动作、收到反馈、修正策略。只靠静态 function-call pairs，很难训练出多轮任务能力。

已有 synthetic agentic data 主要有两类：

- reverse paradigm：从 assistant function call 反推 user query，轨迹自然性有限；
- forward simulated interplay：先有 user intent，再模拟 user-agent interaction，但环境本身常常需要人工构建。

AgentScaler 的判断是：真正的瓶颈在环境，而不是单条 trajectory。要让 agent 泛化到更多工具，就要扩展环境多样性。

## 核心方法

### Read/Write Database 抽象

论文把任意 function call 写成对底层环境数据库 $D$ 的操作：

```text
API(func, alpha) = op(func)(alpha; D)
op(func) in {read, write}
```

read-type tools 查询状态，write-type tools 改变状态。一个 domain 内的工具通常共享结构相近的数据库 schema。

因此，环境构建问题变成：

1. 把工具集合划分成 domains；
2. 为每个 domain 生成 database schema；
3. 将工具实现成对该 schema 的 read/write code。

这个抽象和 AWM 的 SQL/MCP 环境有相似思想，只是 AgentScaler 从大规模 API graph 出发，而不是从应用 scenario 出发。

### Environment Automatic Build

#### Scenario Collection

作者从 ToolBench、API-Gen 和内部 tool repository 收集 30000+ APIs，过滤低质量 API，并改写描述以补充 input-output specifications。

这个步骤形成基础 API pool。

#### Tool Dependency Graph Modeling

每个 tool 是图节点，边表示两个工具的参数可组合关系。初始边由参数 embedding 相似度决定：

```text
edge(i, j) exists if sim(phi(params_i), phi(params_j)) > threshold
```

然后用 Louvain community detection 做 domain partitioning，得到 1000+ domains。对于同一 domain 内的工具，作者再用 LLM 细化工具依赖关系，弥补纯向量匹配只看局部参数的问题。

#### Function Schema Programmatic Materialization

对每个 domain：

1. 根据工具参数生成 domain-specific database schema；
2. 将每个 tool formalize 成 Python code；
3. 让 tool 对 database schema 做 read/write；
4. 由此得到可执行 offline environment。

作者提到，在 τ-bench 的 domain 上人工检查时，生成的数据库结构和官方实现具有较高一致性。

### Agentic Task Construction

任务构建不是单独生成 user prompt，而是围绕 domain tool graph 构造完整可验证轨迹：

1. 根据 database schema 初始化环境状态；
2. 在工具依赖图上采样逻辑连贯的 tool sequence；
3. 为每一步生成参数；
4. 实际调用 tool code，更新数据库；
5. 得到 final environment state；
6. 将工具序列和状态变化整合成 user intent。

这样每个任务都有两类 gold signal：

- final database state；
- tool sequence and arguments。

### Human-Agent Interplay

给定 agentic task 后，系统会模拟 user 和 agent 之间的多轮交互。user 按 overall intent 逐步提出需求，agent 使用 domain tools 完成任务。

每条 completed interaction trace 构成 agent experience。

### Trajectory Filtering

论文提出三阶段 funnel filtering：

1. **Validity control**：过滤格式不合法、重复 reasoning、角色交替错误的轨迹。
2. **Environment state alignment**：保留 final database state 与 gold state 对齐的轨迹。
3. **Function calling exact match**：严格检查 tool sequence 和 arguments 是否与 intent 匹配。

这里有个很实用的设计：作者不直接过滤中间 tool error。只要最终完成任务，保留带错误恢复的轨迹可以提升模型鲁棒性。

### Agentic Experience Learning

训练时只对 assistant 生成的 tool calls 和 natural-language responses 计算 loss；human instruction 和 tool responses 只作为上下文，不参与监督。

两阶段训练：

- Stage 1：general domains，学习基础 tool calling 和 user interaction 能力；
- Stage 2：vertical domains，学习特定领域的工具选择、参数化和响应风格。

## 实验分析

### Benchmarks

作者在三个 benchmark 上评估：

- τ-bench：retail、airline；
- τ2-Bench：retail、airline、telecom；
- ACEBench-en：Normal、Special、Agent、Overall。

### 主结果

AgentScaler 系列基于 Qwen3：

- AgentScaler-4B；
- AgentScaler-8B；
- AgentScaler-30B-A3B。

关键结果：

- AgentScaler-30B-A3B 在多个指标上超过 Qwen3-Thinking-30B-A3B baseline；
- 在 τ2-Bench telecom 上从 26.3 提升到 55.3；
- ACEBench-en Agent subset 从 42.8 提升到 60.0；
- Overall 达到 75.7，接近部分闭源和 trillion-scale 开源模型。

这说明环境构建和经验数据对 tool-use 能力有明显增益。

### Two-Stage Ablation

论文在 ACEBench-en 上比较 Stage 1 和 Stage 2。Stage 1 已能显著改善 Normal、Agent、Overall，Stage 2 进一步提升 Agent subset 和 overall。

这支持作者的设计：先做通用 tool-use foundation，再做 domain specialization。

### OOD Generalization

在 ACEBench-zh 上，AgentScaler-30B-A3B overall 达到 81.5，高于 Qwen3-Thinking-30B-A3B 的 74.2。AgentScaler-4B 在 Agent subset 从 6.7 提升到 38.4。

这说明英文/训练环境里的 agentic experience 对中文 tool-use 任务有一定迁移。

### Long-Horizon Tool Calling

作者分析 τ-bench 中 tool call count 和 accuracy 的关系，发现工具调用步数越长，准确率越低。AgentScaler 也无法彻底摆脱这个趋势。

这点和 Agent-World/AWM 的动机相连：环境 scaling 有效，但长程交互、状态保持和错误恢复仍然是下一阶段瓶颈。

## 深度理解问答

### Q1：为什么 AgentScaler 从 API graph 出发，而不是从任务出发？

它想解决的是 tool-space 覆盖。真实 API 数量庞大，如果先写任务，容易局限在少数人工想得到的 workflow。先构建工具图可以发现潜在组合关系，再从 domain graph 中采样任务。

### Q2：database abstraction 的意义是什么？

它把 tool response grounding 到状态读写上。没有数据库，tool output 只能由 LLM 编造；有数据库后，write action 可以产生可验证状态变化，final state 也能用于过滤轨迹。

### Q3：AgentScaler 和 EnvScaler 的区别是什么？

EnvScaler 更强调从 topic/task pool 生成 environment skeleton 和 scenarios；AgentScaler 更强调从大规模 API pool 构建 tool dependency graph，再自动聚类成 domains。两者都属于 programmatic synthesis，但入口不同。

### Q4：为什么这篇仍然不是完整 RL environment scaling？

它主要用合成环境生产 SFT trajectories，论文未来工作才提到在模拟环境上集成 RL。环境能执行，但训练目标仍以 supervised fine-tuning 为主。

## 总结

### 价值

- 明确提出 environment scaling 是 general agentic intelligence 的关键路径；
- 用 30000+ API graph 和 1000+ domains 展示工具环境规模化构建；
- 将 tool calls grounded 到 database state；
- 证明两阶段 agent experience learning 能显著提升 function calling。

### 局限

- 主训练是 SFT，没有充分利用在线 RL；
- 质量依赖 LLM 生成 schema/code/intent 的可靠性；
- tool graph 的参数相似度和 LLM dependency refinement 可能引入偏差；
- 与真实 MCP/真实应用数据的 grounding 不如 Agent-World。

### 适用场景

这篇适合作为 environment scaling 的基础动机与中间系统来读。它连接了早期 tool-use data synthesis 和后来的 AWM/Agent-World：从“合成轨迹”走向“合成可执行数据库环境”，但还没有走到 self-evolving RL substrate。
