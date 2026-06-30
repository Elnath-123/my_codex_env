# From Word to World 阅读笔记

> **论文**：From Word to World: Can Large Language Models be Implicit Text-based World Models?  
> **作者**：Yixia Li, Hongru Wang, Jiahao Qiu, Zhenfei Yin, Dongdong Zhang, Cheng Qian, Zeping Li, Pony Ma, Guanhua Chen, Heng Ji  
> **发表**：arXiv 2025 / v2 2026  
> **论文文件**：[paper.pdf](paper.pdf)  
> **阅读时长**：约 25 分钟  
> **难度**：4/5，需要了解 text-based environments、world model evaluation、agent RL  
> **前置知识**：ALFWorld、TextWorld、WebShop、StableToolBench、SFT、rollout consistency

## TL;DR

这篇论文不只是说“LLM 可以模拟环境”，而是系统评估 LLM 作为 text-based world model 到底什么时候可靠。它把 world modeling 形式化为交互中的 next-state prediction，并从 fidelity/consistency、scalability/robustness、agent utility 三个层级评测。结论是：经过 dynamics-aligned SFT、足够数据和行为覆盖后，LLM 能在结构化文本环境中形成可用世界模型，但开放环境会漂移，必须靠 real observation anchoring 和多样行为覆盖缓解。

## 论文概述

**问题**：agentic RL 需要大量交互经验，真实环境难扩展。LLM world model 看似能生成 simulated experience，但缺少系统证据说明其可靠性和适用边界。

**方案**：在 text-based environments 中把 world modeling 重新定义为多轮 next-state prediction，建立三层评估框架，并测试世界模型对 agent 的实际帮助。

**主要内容**：

1. 形式化 agent 与 world model 的文本交互过程。
2. 在五个环境上评估 next-state fidelity 和 rollout consistency。
3. 分析数据规模、模型规模、OOD、mixed environments、mixed agents 的影响。
4. 测试 world model 在 action verification、synthetic trajectory generation、RL warm-start 中的效用。

## 背景与动机

experience-driven scaling 正在成为 agent learning 的关键，但真实环境有三类瓶颈：

- 不可无限扩展；
- 覆盖有限；
- 难以适配 agent 当前能力边界。

world model 的想法是：如果模型能预测 action 后的环境状态，就可以用 imagined interaction 提高数据效率。

问题是，LLM 生成的文本看似合理，不等于环境动态可靠。一个可用 world model 至少要满足：

- 单步预测准确；
- 多步 rollout 不漂移；
- 能跨环境、跨 agent 行为泛化；
- 最终能改善 agent。

这篇论文就是围绕这些要求设计评估。

## 核心方法

### Text-Based World Model 形式化

agent 用 ReAct 风格生成 reasoning 和 action：

```text
A: {S_0, (T_i, A_i, S_i)_{i=1}^{n-1}} -> (T_n, A_n)
```

world model 则根据历史和当前 action 预测 next state 和 reward：

```text
W: {S_0, (A_i, S'_i)_{i=1}^{n-1}, A_n} -> (S'_n, R'_n)
```

其中：

- `S` 是文本 observation；
- `A` 是自然语言 action；
- `R` 是二元完成/失败信号。

这样，语言模型不再只是 next-token predictor，而是 interaction protocol 下的 next-state predictor。

### 五个环境

论文选择五个 text-based environments：

- **ALFWorld**：结构化 embodied household tasks；
- **SciWorld**：科学实验/操作环境；
- **TextWorld**：文字冒险；
- **WebShop**：开放购物环境；
- **StableToolBench**：single-turn tool response environment。

前三个更结构化，后两个更开放、长尾和组合性更强。

### World Model Training

作者用 GPT-4o 收集 trajectories：

- ALFWorld / SciWorld / TextWorld：各 40K；
- WebShop：70K；
- StableToolBench：160K samples。

训练时把 trajectory 格式化为 agent actions 和 environment responses 的多轮对话，world model 学习在给定历史和当前 action 时生成下一个 environment response。

backbone 使用 Qwen2.5-7B 和 Llama-3.1-8B，并比较不同模型规模。

### Evaluation Metrics

评估分为两类。

**Fidelity**：单步 next-state prediction exact match。对于 StableToolBench 这类开放输出，还报告 word-level F1。

**Consistency**：长程 rollout 是否能迁移回真实环境：

- Real：agent 在真实环境中的 success rate；
- WM：agent 在 world model 里 rollout 的 success rate；
- W2R：把 world model 中的 actions 回放到真实环境的 success rate；
- CR = W2R / Real。

CR 高说明模拟轨迹和真实环境动态一致。

## 实验分析

### Short-Term Fidelity

prompt-based LLM 已有一定 world modeling 能力。few-shot 能提升结构化环境表现，例如 Claude-sonnet-4.5 在 SciWorld 从 zero-shot 56.83 提升到 few-shot 73.08。

但 SFT 提升更显著：

- Qwen2.5-7B SFT 在 ALFWorld 达 99.87；
- SciWorld 达 98.60；
- TextWorld 达 70.60；
- WebShop 达 79.05；
- StableToolBench EM 48.90，F1 79.15。

这说明 world modeling 需要 dynamics-aligned supervision，不能只靠大模型隐含知识。

### Long-Term Consistency

结构化环境中的 rollout consistency 较好：

- ALFWorld CR 约 0.96；
- SciWorld CR 约 0.91；
- TextWorld CR 约 0.92。

WebShop 明显更差，通常低于 0.8。原因是 search results 和商品空间开放，世界模型容易 drift。

一个重要发现是：用 real search results grounding rollout 后，WebShop consistency 可大幅提升。这说明 hybrid simulation 可能比纯 LLM rollout 更可靠。

### Data Scaling

结构化环境约 20K trajectories 就趋于饱和；开放环境需要更多数据：

- WebShop 到 70K 仍有收益；
- StableToolBench 到 160K 仍未饱和。

结论：world model 的数据需求随环境 entropy 和组合复杂度增长。

### Model Size Effects

小模型在结构化环境上已能学到规则动态；开放环境需要更大模型容量来覆盖长尾语言变化和组合 API 行为。

### OOD Generalization

在 ALFWorld 的 OOD-Seen/OOD-Unseen 中，world model success rate 接近真实环境，说明它并非只记忆 layout，而是学到可迁移 dynamics。

### Cross-Environment Mixed Training

Mix3/Mix4/Mix5 训练表明，多个环境混训能加速 learning 并提升部分环境最终准确率，尤其 TextWorld 和 WebShop。StableToolBench 因结构差异大、单轮 schema-centric，在混合中受益较少。

### Behavioral Coverage

用单一强 agent GPT-4o 采样 trajectories，会导致弱 agent 的 OOD 行为不在训练分布内。加入多 agent 行为后，GPT-4o-mini 在 SciWorld 的 consistency ratio 从 0.49 提升到 0.81。

这对 environment synthesis 很重要：训练 world model 不只要覆盖环境，还要覆盖不同策略的失败和偏离行为。

## Agent Utility

### Action Verification

在 WebShop 中 checkout 是不可逆动作。论文用 world model 作为 pre-execution verifier：在真实执行前模拟 checkout outcome，预测成功才执行。

结果所有 agent 都有提升，中等模型提升最大，例如 GPT-4-turbo 在 verification budget 2 时从 17.73 提升到 33.33。

但验证次数不是越多越好，因为反复模拟会改变轨迹上下文，引入分布偏移。

### Synthetic Trajectory Generation

作者用 world model 生成 1000 条成功轨迹，与真实轨迹训练 agent 比较。结果显示 synthetic 1K 可接近 real 1K，real+synthetic mixture 更稳定。

这证明 world model 可以部分缓解真实交互数据瓶颈。

### RL Warm-Start

论文比较：

```text
Agent-SFT -> Agent-RL
WM-SFT -> Agent-SFT -> Agent-RL
```

先让 agent 接触环境动态，再做 policy learning，可以减少错误 commonsense priors，稳定早期 RL，并提升最终成功率。

## 深度理解问答

### Q1：这篇和 Simia 最大区别是什么？

Simia 直接用 reasoning model 模拟 environment feedback 生成训练数据和 RL reward；From Word to World 更像可靠性研究：先系统评估 world model fidelity、consistency、scaling 和 utility，再说明何时能用。

### Q2：为什么 WebShop 比 ALFWorld 难？

WebShop 的 observation 来自开放商品搜索和页面内容，长尾语言变化多、结果空间大、状态部分可观察。结构化环境有固定规则和较低 entropy，更容易被模型学到。

### Q3：为什么 behavioral coverage 这么重要？

world model 不只是模拟最优 agent 的轨迹，还要能回应弱 agent、异常动作和错误路径。否则训练出的 world model 会在真实策略探索时失效。

### Q4：它对 Agent-World 有什么启发？

它提醒我们：LLM simulator 不是不能用，但必须评估 drift、覆盖、grounding 和 W2R transfer。Agent-World 选择 code/MCP sandbox，本质上是在减少这类世界模型漂移风险。

## 总结

### 价值

- 给 LLM-as-world-model 提供系统评估框架；
- 明确 fidelity、consistency、scaling、utility 四个关键问题；
- 证明 world model 可用于 action verification、synthetic data、RL warm-start；
- 指出开放环境需要 real observation anchoring 和行为多样性。

### 局限

- 主要在 text-based environments 中验证；
- WebShop/StableToolBench 已显示开放环境难度，但还不是完整真实工具生态；
- world model 输出仍可能产生分布偏移；
- 对 code/database-backed environments 的比较有限。

### 适用场景

这篇适合放在 LLM-driven world model 路线的核心位置。它不是单纯提出一个 simulator，而是告诉我们如何判断 simulator 是否可靠，以及它能以哪些方式真正帮助 agent learning。
