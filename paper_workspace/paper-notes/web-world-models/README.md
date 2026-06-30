# Web World Models 阅读笔记

> **论文**：Web World Models  
> **作者**：Jichen Feng, Yifan Zhang, Chenggong Zhang, Yifu Lu, Shilong Liu, Mengdi Wang  
> **机构**：Princeton University, UCLA, University of Pennsylvania  
> **发表**：arXiv 2025  
> **论文文件**：[paper.pdf](paper.pdf)  
> **阅读时长**：约 20 分钟  
> **难度**：3/5，需要了解 web stack、world models、neuro-symbolic systems  
> **前置知识**：TypeScript/React、JSON schema、procedural generation、LLM structured output

## TL;DR

Web World Models 提出一种介于传统 web app 和全生成式 world model 之间的环境范式：用普通 web code 定义世界的状态、规则和“物理”，用 LLM 生成叙事、内容和高层语义。它不是典型 agent RL 论文，更像一篇环境架构 position paper：web stack 可以成为可控、可调试、可扩展的 world model substrate。

## 论文概述

**问题**：固定数据库驱动的 web app 可控但上下文有限；全生成式 world model 开放但难控制、难调试、状态不稳定。

**方案**：提出 Web World Model，把 deterministic code layer 和 stochastic LLM imagination layer 分离。代码维护状态转移和规则，LLM 在 typed interface 内生成内容。

**主要内容**：

1. 定义 WWM 的中间位置：bounded web framework 与 unconstrained world model 之间。
2. 提出四个设计原则：separation of concerns、typed interfaces、deterministic generation、graceful degradation。
3. 实现一组示例：Infinite Travel Atlas、Galaxy Travel Atlas、AI Spire、AI Alchemy、Cosmic Voyager、WWMPedia、Bookshelf。

## 背景与动机

agent 需要持久世界来行动、记忆和学习。现有方案分成两端：

- **传统 web framework**：状态存在数据库中，接口可靠，工程工具完善，但世界范围受 schema 和已存内容限制。
- **全生成式 world model**：理论上无限开放，但模型负责生成整个世界，容易失去全局一致性和可控性。

WWM 想填补中间地带：用 web code 给世界加骨架，用 LLM 给世界补内容。

## 核心方法

### Physics vs. Imagination

WWM 把状态拆成两部分：

```text
S_t = (S_phi_t, S_psi_t)
```

- **Physics Layer (`S_phi`)**：由 deterministic code 定义，维护坐标、库存、资源、规则、状态转移。
- **Imagination Layer (`S_psi`)**：由 LLM 生成，负责描述、对话、风格、叙事和语义内容。

状态更新顺序也被固定：

```text
S_phi_{t+1} = f_code(S_phi_t, a_t)
S_psi_{t+1} ~ pi_theta(. | S_phi_{t+1})
```

这避免让 LLM 直接决定世界规则。模型可以想象，但不能破坏物理层约束。

### Typed Interfaces

WWM 用 TypeScript/JSON schema 表示 latent state。LLM 不直接输出自由文本，而是输出符合 interface 的 JSON 对象。

这有三个好处：

- 结构化输出减少格式幻觉；
- code layer 可以检查和执行；
- 状态变得可调试、可版本化、可测试。

例如 planet 必须有 biome、hazard、resource 等字段；card game 中 card 必须有 cost、type、effect code。

### Deterministic Hashing For Infinite Worlds

无限世界不能全部存在数据库里。WWM 用 coordinate/hash/seed 的方式做 just-in-time generation：

```text
location -> hash(location) -> seed -> deterministic generation
```

同一坐标再次访问，会得到同一世界状态，从而实现 object permanence。它的思路类似 procedural generation，但 LLM 被约束在固定 seed 和 typed schema 里生成内容。

### Graceful Degradation

LLM 调用昂贵且不稳定。WWM 提出 fidelity slider：

- high fidelity：实时 LLM 生成；
- medium fidelity：使用缓存内容；
- base fidelity：fallback 到模板或 deterministic generator。

因为 physics layer 由代码维护，即使 LLM 不可用，世界仍能运行，只是语义丰富度下降。

## 系统示例

### Infinite Travel Atlas

用地理坐标作为 structured state。用户点击地球上的位置，系统根据坐标和 metadata 生成稳定目的地、主题和旅行指南。

关键点：真实地理提供 grounding，LLM 提供 itinerary 和叙事。

### Galaxy Travel Atlas

把真实地理替换成科幻宇宙。代码生成 galaxy layout、star lanes、planet clusters；LLM 生成 mission brief、hazard、lore。

关键点：纯虚构世界也要有 deterministic skeleton，否则无法保持 revisitable consistency。

### AI Spire

类 Slay the Spire 游戏。TypeScript/React combat engine 维护 HP、energy、deck、status effects；LLM 生成 card/relic 的 schema-constrained specification，symbolic core 执行 effect codes。

关键点：LLM 是受限 designer，不是规则引擎。

### AI Alchemy

falling-sand/cellular automata sandbox。代码模拟重力、流动、扩散；LLM 在未知物质碰撞时生成新的 reaction outcome，并缓存规则。

关键点：开放组合和可控物理结合。

### Cosmic Voyager

WebGL 太阳系探索。代码管理 scene、camera、navigation 和渲染；LLM 生成 view-aware narration。

关键点：面向 multimodal/educational exploration，不是 tool-use RL。

### WWMPedia

把 open web 当作知识世界。代码负责 search/open/extract/render，LLM 负责基于 evidence 生成 Wikipedia-like page。

关键点：retrieval/rendering 是 physics layer，文章生成是 imagination layer。

### Bookshelf

长篇生成式阅读器。代码维护 tag、page-turn、session state、pagination；LLM 生成局部 prose。

关键点：长程生成更多是 state management 问题，而不是纯 prompt 问题。

## 实验与证据

这篇不是标准 benchmark-driven 论文，主要通过一组 demos 验证设计原则。它没有像 AWM/Agent-World 那样做 agent RL transfer，也没有大规模量化评测。

可接受的结论是：

- web stack 可以承载可持久、可调试、开放式环境；
- code/LLM 分层能减少纯生成世界的状态不一致；
- typed interfaces 和 deterministic generation 是开放环境的工程关键。

## 深度理解问答

### Q1：WWM 和 AWM 的相似点是什么？

二者都反对纯 LLM 逐步编造状态。AWM 用 SQL/MCP/code 承载 tool-use 环境；WWM 用 TypeScript/HTTP/schema 承载开放 web 世界。共同思想是：LLM 负责生成，代码负责约束。

### Q2：WWM 为什么强调 typed interfaces？

因为 typed interface 是 LLM 和 executable system 之间的契约。没有契约，LLM 生成的内容难以执行；有契约，模型输出可以被验证、缓存、复现和渲染。

### Q3：WWM 能直接用于 agent training 吗？

理论上可以，但论文没有证明。它提供的是环境 substrate，不是完整训练 pipeline。要用于 RL，还需要任务生成器、action space、reward/evaluator 和 rollout harness。

### Q4：它在 related work 脉络里属于哪条线？

它属于 LLM-driven simulation / world model 路线，但比纯 LLM simulator 更工程化。它强调 neuro-symbolic split，而不是让模型承担整个环境转移函数。

## 总结

### 价值

- 明确提出 web stack 也可以是 world model substrate；
- 把 code-defined physics 与 LLM imagination 分开；
- 用 typed interfaces 和 deterministic hashing 提供状态一致性；
- 给 Agent-World/AWM 之外的开放环境合成路线提供设计语言。

### 局限

- 缺少严格 benchmark 和 agent training 实验；
- demos 覆盖广但深度不一；
- 主要解决环境可构造性，不解决 reward/verifier；
- 对安全、权限、真实服务副作用讨论较少。

### 适用场景

Web World Models 适合放在“LLM-driven simulation / world model”路线中读。它告诉我们：开放世界不一定要全靠神经模型生成，普通 web code、typed schema 和 procedural generation 可以成为更可靠的中间层。
