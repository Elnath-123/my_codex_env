# AutoForge 阅读笔记

> **论文**：AutoForge: Automated Environment Synthesis for Agentic Reinforcement Learning  
> **作者**：Shihao Cai, Runnan Fang, Jialong Wu, Baixuan Li 等  
> **发表**：arXiv 2025  
> **论文文件**：[paper.pdf](paper.pdf)  
> **阅读时长**：约 20 分钟  
> **难度**：4/5，需要了解 agentic RL、simulated users、GRPO  
> **前置知识**：TauBench、VitaBench、environment-level advantage estimation

## TL;DR

AutoForge 自动合成 simulated environments 和高难、可验证任务，并提出 ERPO，把 GRPO 的优势估计从 sample/group 层面提升到 environment 层面。它关注的不只是“能造环境”，还包括 simulated user 不稳定、环境异质性和多环境 RL 稳定性。

## 论文概述

**问题**：用模拟环境做 agentic RL 成本低、可扩展，但现有环境合成半自动、任务难度不足，且 simulated users 的错误会污染训练。

**方案**：AutoForge 自动生成 mock environments 和 high-difficulty tasks，并提出 Environment-level Relative Policy Optimization (ERPO)。

**主要内容**：

1. 自动化 environment build 与 task generation；
2. 任务以 final environment state 为基础做验证；
3. ERPO 在环境层面做 advantage estimation，缓解 simulated user instability。

## 背景与动机

真实环境中的 RL 训练成本高。模拟环境提供了一条更便宜的路径，但存在两个问题：

- 环境和任务质量不足，agent 很快学完或学不到复杂策略；
- simulated user 可能犯错，导致 agent 被错误奖励或惩罚。

AutoForge 的核心切入点是：环境合成和 RL 算法必须一起设计。如果环境异质且用户模拟不稳定，普通 GRPO 的 group-level advantage 可能会受到环境差异干扰。

## 核心方法

### 整体框架

AutoForge 包含：

```text
environment description
  -> environment build
  -> task generation
  -> simulated user interaction
  -> final state verification
  -> ERPO training
```

### Environment Build

AutoForge 将合成环境定义为：

```text
E = (S, F)
```

其中 `S` 是环境状态，`F` 是可作用在状态上的 operation function set。为了让状态既确定又可扩展，论文把 `S` 记录成 key-value database：

```text
S = [(K_1, V_1), (K_2, V_2), ..., (K_n, V_n)]
```

环境合成分两步：

1. **State Structure Generation**：先让 LLM 根据 tool descriptions 生成属性名 `K_i`，但暂时不生成具体值。
2. **Function Set Generation**：再根据 state structure 和 tool descriptions 生成 Python tool code。

具体值 `V_i` 延后到 task generation 阶段生成，这样任务、初始状态和最终状态更容易保持一致。

环境不只是工具列表，还要包含：

- 初始状态；
- 用户目标；
- 可执行工具；
- 状态更新逻辑；
- 最终验证条件。

### Task Generation

任务生成以环境为蓝图，目标是产生 high-difficulty but easily verifiable tasks。任务不能只是单步查询，而要要求 agent 多轮交互、跟踪状态，并完成复杂目标。

奖励基于 final environment state，而不是单纯最终文本答案。这减少了 judge 对表述的敏感性。

#### Tool-Sequence Generation

AutoForge 先构造 tool graph：每个 tool 是节点，如果 LLM 判断一个 tool 的输出可作为另一个 tool 的输入，就加入有向边。随后在图上 random walk 得到大量 tool sequences。

为了让任务更难，论文继续做三种增强：

- **Tool Sequence Merging**：合并两条工具链，同时用 LLM 删除重复工具；
- **Reasoning Node Integration**：在工具链中插入需要推理的节点，例如从价格列表计算总价；
- **Reasoning Edge Integration**：把工具和 reasoning nodes 组织成 DAG，显式表示依赖。

这个 DAG 是后续任务生成和最终状态计算的蓝图。

#### Initial/Final State

给定 DAG 后，AutoForge：

1. 生成初始环境状态 `S_k`；
2. 根据 DAG 拓扑顺序填充工具参数并执行；
3. 得到 golden final state `S*_k`；
4. 用 `S_k` 和 `S*_k` 反向 refine 用户任务。

最终一条训练样本是：

```text
D_k = (Q_k, S_k, S*_k, F)
```

这个设计避免把唯一 gold tool sequence 当成奖励，因为一个任务可能有多条有效工具路径。

### ERPO: Environment-level Relative Policy Optimization

AutoForge 在 GRPO 基础上提出 ERPO。

普通 GRPO 在一组 rollout 中计算相对优势，但如果同一 batch 混合不同环境，环境本身难度差异会影响 advantage。ERPO 将 advantage normalization 调整到 environment level，让同一环境内的 rollout 更可比较。

直觉：不要把简单环境里的高 reward 和困难环境里的低 reward 直接混在一起归一化，否则 agent 会偏向容易环境。

### Simulated user robustness

论文特别关注 simulated user 质量。弱 simulated user 会产生错误交互，导致 agent failure 其实不是 policy 错，而是 user simulator 错。AutoForge 设计环境级估计来降低这类噪声影响。

具体机制是 **MEU: Masking Out Erroneous User Behaviors**。如果 rollout 中 user agent 返回幻觉信息、遗漏任务中已有信息，导致任务本来无法完成，系统用 LLM 识别这类轨迹，并将其从 advantage/loss 计算中 mask 掉。

### Interleaved Thinking

Qwen3 类模型在新用户轮次到来时可能丢弃上一轮 reasoning。AutoForge 认为多轮 agent 任务需要保留前序分析和计划，因此在训练和推理中保留 prior-turn thinking content，让模型能在后续决策中回看之前的任务分析。

## 实验分析

AutoForge 在 TauBench、Tau2-Bench、VitaBench 上评估，并用 ACEBench-zh 做 out-of-domain generalization。实现上使用 Qwen3-Thinking-235B-A22B 合成环境，生成 10 个 virtual environments、1078 个高难任务；训练 backbone 是 Qwen3-Thinking-30B-A3B。

AutoForge-30B-A3B 在主表中达到：

- τ-bench retail / airline：73.1 / 56.5；
- τ2-Bench retail / airline / telecom：74.8 / 62.0 / 76.3；
- VitaBench delivery / in-store / OTA / cross-domain：46.0 / 54.5 / 24.0 / 17.5。

相较 Qwen3-Thinking-30B-A3B，在 τ2-Bench telecom 上从 26.3 提升到 76.3，是最显著的改进之一。

几个重要结论：

- AutoForge-SFT 和 AutoForge-RL 都能提升模型；
- RL 版本在多数场景下更强，说明环境交互提供了额外训练信号；
- stronger simulated user 可以释放更高上限；
- ERPO 的 reward curve 比没有 environment-level advantage estimation 更稳定。
- MEU 能让训练曲线更稳，避免 user simulator 错误惩罚 agent 正确动作；
- interleaved thinking 能提升多轮任务决策，因为模型可以复用前序计划。

## 深度理解问答

### Q1：AutoForge 为什么强调 simulated user？

很多 agent benchmark 是用户和 agent 多轮对话。如果 simulated user 误导 agent，最终失败不能完全归因于 agent。训练时如果不处理这种噪声，policy 会学到错误信号。

### Q2：ERPO 和 GRPO 的区别是什么？

GRPO 在 group 内做相对优势；ERPO 把相对估计调整到 environment level。这样可以减少不同环境难度差异造成的 advantage 偏移。

更细一点说，AutoForge 的 batch 中一个 environment 下有多个 questions，每个 question 又采样多条 trajectories。ERPO 的标准差归一化跨同一 environment 内的所有有效 trajectories，而不是只在单个 question group 内估计。

### Q3：AutoForge 和 EnvScaler/AWM 的差别是什么？

EnvScaler/AWM 更强调 programmatic tool environment 的合成和执行；AutoForge 更强调 simulated environment + simulated user 下的 RL 稳定性，尤其是 environment-level advantage estimation。

### Q4：AutoForge 的主要风险是什么？

它仍然依赖 simulated user 和 mock environment。即使任务可验证，交互过程中的用户反馈质量仍会影响训练。真实工具生态 grounding 不如 Agent-World。

## 总结

### 价值

- 把环境合成和 RL 算法稳定性放在一起考虑；
- 提出 environment-level advantage estimation；
- 强调 simulated user 错误对 agentic RL 的影响。

### 局限

- 真实服务和真实 MCP metadata grounding 较弱；
- 只合成 10 个 virtual environments，环境规模还不大；
- ERPO 主要解决 outcome-based reward 下的稳定性，过程级 reward 仍可探索；
- simulated user 质量仍是上限因素。

### 适用场景

AutoForge 适合读来理解“合成环境中的 RL 稳定性”问题。它和 AWM/Agent-World 的关注点互补：前者更偏 RL algorithm，后者更偏 executable environment substrate。
