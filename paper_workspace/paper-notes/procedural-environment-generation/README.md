# Procedural Environment Generation for Tool-Use Agents 阅读笔记

> **论文**：Procedural Environment Generation for Tool-Use Agents  
> **系统名**：RandomWorld  
> **作者**：Michael Sullivan, Mareike Hartmann, Alexander Koller  
> **发表**：EMNLP 2025  
> **论文文件**：[paper.pdf](paper.pdf)  
> **阅读时长**：约 20 分钟  
> **难度**：3/5，需要了解 tool-use datasets、SFT/RL、type system  
> **前置知识**：function calling、interactive tools、compositional tool chains

## TL;DR

RandomWorld 认为 tool-use 训练数据需要同时具备大工具集、组合性和交互性。它用类型系统程序化生成 callable tools、环境和非线性 compositional tasks，让模型可以用 SFT 或 RL 在完全交互式 synthetic tools 上训练。

## 论文概述

**问题**：现有 synthetic tool-use 数据常常非交互、非组合，难以支持 online RL。

**方案**：提出 RandomWorld，用 procedural generation 生成 interactive tools、目标状态和 compositional tool-use tasks。

**主要内容**：

1. 用 fine-grained type system 生成类型安全的工具；
2. 先生成 trajectory skeleton，再在交互中计算工具输出；
3. 用 RandomWorld 数据做 SFT/RL，提升多种 tool-use benchmark 表现。

## 背景与动机

tool-use agent 训练需要工具可调用。很多数据集虽然有 API 名称和调用序列，但工具本身不可执行。不可执行带来两个问题：

- 不能在线 RL，因为 agent 的动作没有真实反馈；
- reward 只能靠 exact match 或 LLM judge，难以评估 alternative valid paths。

另一个问题是组合性。真实任务常需要非线性工具链：先查、再转换、再聚合、再用结果调用另一个工具。单步 API call 数据训练不出这种能力。

RandomWorld 的目标是生成 virtually unlimited interactive tool environments。

## 核心方法

### 类型系统

RandomWorld 使用 fine-grained type system 定义工具输入输出。每个类型有：

- generator：生成合法值；
- recognizer：判断输入是否属于该类型。

这让自动生成工具时可以保证：

- 输入类型可检查；
- 输出类型可预测；
- 工具对相同输入返回确定输出；
- 非法输入返回错误信息。

相比直接让 LLM 写任意工具代码，类型系统降低了不可控性。

论文实际构造了 73 个 base types，包括细粒度字符串子类型等，并定义 subtype hierarchy。它还实现了三个 type constructors：

- `list: T -> T`；
- `dict: T x T -> T`；
- `union: T x T -> T`。

构造类型的 generator 和 recognizer 会根据组成类型自动递归生成。这个设计让工具空间可以无限扩展，但仍保持类型可检查。

### Tool generation

生成一个工具时，RandomWorld 采样输入/输出类型，再让 LLM 生成工具名和描述。工具的实际行为由类型系统和 sampled mapping 控制，而不是完全交给 LLM。

这样得到的工具是 callable function，可以真实返回中间结果。

具体地，一个工具会采样输入类型 `X_1...X_n` 和输出类型 `Y_1...Y_m`，LLM 只负责命名和描述。运行时：

- 合法输入会返回由输出类型 generator 生成的值；
- 相同输入始终返回相同输出；
- 类型不合法则返回错误信息。

论文还允许手写工具和合成工具混合，例如 calculator tools；也支持 dependently-typed tools，即输出类型可以依赖输入值。

### Environment generation

一个 RandomWorld environment 包含：

- tool inventory；
- goal state；
- trajectory skeleton；
- instruction；
- interactive execution mechanism。

论文强调三个属性：

1. Depth：大工具集，agent 需要选择；
2. Compositionality：任务需要非线性工具链；
3. Interactivity：中间工具输出会影响后续调用。

### Task generation

RandomWorld 先生成 trajectory skeleton，也就是一串工具调用结构，但不提前计算所有工具输出。执行时，工具根据输入产生真实输出，agent 必须用中间结果继续规划。

这和静态调用序列不同：agent 不能只背工具链，还要根据 observation 决定下一步。

轨迹 skeleton 是一个非线性 DAG。构造时，系统先采样用户输入类型作为初始变量集合，再不断选择与当前变量类型兼容的工具。工具输出类型会加入变量集合，供后续工具使用。最后一个工具的输出成为 goal state。

填充 skeleton 时，RandomWorld 才真正采样具体 tool input/output values，并把它们存进 environment。之后 LLM 根据工具描述、用户输入值和轨迹结构生成自然语言 instruction，但不能泄露工具输出。

### Distractor tools and app login

训练 prompt 中除了 gold trajectory 用到的工具，还会加入随机 distractor tools，让模型学习在更大工具集中选择。论文也设计了 app login 机制：如果工具属于某个 app，agent 可能需要先用 password-manager 获取凭证。主要实验为了简化关闭了 login，但这个设计说明 RandomWorld 可以表达更真实的工具访问条件。

## 实验分析

论文用 RandomWorld 数据对 Llama-3.1-8B-Instruct 和 Qwen2.5-7B-Instruct 做 SFT 和 GRPO/RL。训练集包含 12000 个 environments，由 556 个 tools 生成；测试集包含 276 个 environments，并使用训练中未见过的 75 个 tools。

关键结论：

- RandomWorld-tuned models 在多个 tool-use benchmark 上提升；
- 数据规模增加会继续改善表现；
- 将 RandomWorld 和其他 tool-use 数据结合能进一步提升；
- RL 在交互式工具环境中比非交互数据更有意义。

代表性结果包括：

- Llama-RW-SFT 在 RandomWorld test 上达 0.855；
- Qwen-RW-SFT 在 ToolQA easy/hard 上明显提升；
- Qwen-RW-SFT 在 NESTFUL F1 上达到较强结果；
- scalability study 显示，减少任务数量比减少工具数量更伤 RandomWorld test 表现，说明任务多样性对泛化很关键。

论文也观察到模型差异：Llama-RW-SFT 在 RandomWorld 分布上很强，但可能更容易过拟合；Qwen 在下游 benchmark 上泛化更好。

## 深度理解问答

### Q1：RandomWorld 为什么要用类型系统？

直接让 LLM 写工具容易产生不可运行、行为不一致或类型不匹配的函数。类型系统把工具行为约束在可控空间里，让生成工具既多样又可执行。

### Q2：交互性为什么重要？

如果工具不可执行，agent 只能模仿固定调用序列。交互式工具会返回中间 observation，agent 必须基于反馈调整后续动作，这才接近真实 tool use。

### Q3：RandomWorld 和后来的 AWM/Agent-World 有什么关系？

RandomWorld 是 procedural environment generation 的早期代表，强调 interactive tools 和 compositional tasks。AWM/Agent-World 进一步把状态后端扩展为数据库、MCP interface 和真实工具生态 grounding。

### Q4：RandomWorld 的 synthetic gap 在哪里？

工具和任务由类型系统生成，语义可能不如真实业务系统丰富。它训练的是抽象组合和交互能力，不一定覆盖真实 SaaS 的复杂权限、状态约束和业务规则。

另外，由于工具名称和 instruction 由 LLM 生成，可能存在轻微信息泄露。论文专门讨论了 tool name/description 对任务的提示效应，并认为结果不能完全由泄露解释，但这仍是 synthetic tool generation 需要注意的问题。

## 总结

### 价值

- 明确提出 tool-use 数据要同时 interactive 和 compositional；
- 用类型系统程序化生成 callable tools；
- 支持 SFT 和 online RL 两种训练方式。

### 局限

- 语义 realism 不如真实业务环境；
- 状态后端较抽象，不是完整数据库/服务系统；
- 工具行为受类型系统限制，复杂业务逻辑覆盖有限。
- 实验模型规模集中在 7B/8B，尚未验证更大模型；
- 数据生成受 tool/instruction LLM 质量影响。

### 适用场景

RandomWorld 适合放在 EnvScaler、ScaleEnv、AWM 之前读。它解释了为什么“可调用工具”和“组合任务”是后续 environment synthesis 的基础要求。
