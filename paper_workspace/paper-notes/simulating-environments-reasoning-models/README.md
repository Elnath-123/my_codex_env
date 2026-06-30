# Simulating Environments with Reasoning Models 阅读笔记

> **论文**：Simulating Environments with Reasoning Models for Agent Training  
> **系统名**：Simia-SFT / Simia-RL  
> **作者**：Yuetai Li, Huseyin A Inan, Xiang Yue, Wei-Ning Chen, Lukas Wutschitz, Janardhan Kulkarni, Radha Poovendran, Robert Sim, Saravan Rajmohan  
> **机构**：University of Washington, Microsoft, Carnegie Mellon University  
> **发表**：arXiv 2025  
> **论文文件**：[paper.pdf](paper.pdf)  
> **阅读时长**：约 25 分钟  
> **难度**：4/5，需要了解 tool-use agent、synthetic trajectory、RL on simulated environment  
> **前置知识**：SFT、GRPO、τ2-Bench、OfficeBench、AgentBench

## TL;DR

Simia 把“环境工程”替换成“reasoning model 模拟”。Simia-SFT 用少量 seed trajectories、tool specs 和格式约束，让 LLM 直接生成完整多轮 agent trajectories；Simia-RL 则让 LLM 在训练时模拟 observation 和 reward。它的实验显示小模型能从这种模拟数据中明显受益，但风险也清楚：如果 simulator 有分布偏差，训练会学到模拟器世界而不是真实环境。

## 论文概述

**问题**：为 agent training 构建大量真实/可执行环境很重、脆、不可迁移；但复杂环境中的简单任务需要大量多样经验。

**方案**：使用 reasoning models 模拟环境反馈，不依赖真实 testbed data 或 API。提出 Simia-SFT 生成 SFT trajectories，Simia-RL 在 LLM-simulated environments 上做 RL。

**主要内容**：

1. 证明 LLM 在给定 history、tool spec、reference trajectory 和 output format 时能生成 plausible environment feedback。
2. 用 pre-filtering、prompt design、LLM simulation、rule-based checks 构建 Simia-SFT。
3. 用 LLM 生成 observation 和 reward 构建 Simia-RL。
4. 在 τ2-Bench、OfficeBench、AgentBench 上验证 simulated trajectories 的训练收益。

## 背景与动机

论文区分两类任务：

- **complex-task/simple-environment**：数学、代码竞赛等，环境规则简单，核心是深推理。
- **simple-task/complex-environment**：办公室流程、购物、零售、航司等，单步推理不难，但工具、状态、边界条件很多。

LLM agent 在第二类任务上脆弱，因为需要覆盖大量环境变体。可执行环境当然可靠，但每个环境都要实现 tool interface、API、reward function 和部署逻辑，扩展成本很高。

Simia 的选择很激进：不构建真实环境，而让强 reasoning model 模拟它。

## 核心方法

### LLM As Environment Simulator

论文展示了一个例子：即使 reference trajectory 没有某个 tool response，LLM 也能根据 policy、已有 reservation 信息和 output format 构造合理 JSON response。

这个观察支撑后续两条路线：

- trajectory simulator for SFT；
- environment simulator for RL。

### Simia-SFT

Simia-SFT 是环境无关的端到端 trajectory synthesis pipeline。

#### 1. Seed Trajectory Collection

系统从小规模真实或已有数据集中取 seed trajectories。例如：

- APIGen-MT：约 5K；
- AgentTuning：668；
- OfficeBench 1-app tasks：76。

这些 seed 只提供少量示例，不要求完整环境实现。

#### 2. LLM-Based Pre-Filtering

对 seed 做三类检查：

- **Completeness Check**：任务是否完成，是否包含 task、reasoning、tool calls、environment responses；
- **Logic Check**：reasoning 和 action sequence 是否一致；
- **Format Check**：角色轮次和 JSON/tool call 格式是否正确。

失败 seed 会被丢弃。

#### 3. Prompt Design

为了避免 LLM 随意生成，prompt 会包含：

- available tool specifications；
- policy rules and constraints；
- expected input/output format；
- one seed reference trajectory。

这里的关键是用 formal tool spec 锚定 action space。

#### 4. LLM Trajectory Simulation

LLM 一次生成完整多轮轨迹，包括：

- user queries；
- agent reasoning；
- tool invocations；
- simulated environment observations；
- final response。

作者用 temperature 和多次生成扩大 diversity，把少量 seed 放大成数万条训练轨迹。

#### 5. Rule-Based Post-Process

后处理包括：

- 修复常见 JSON syntax errors；
- 检查 tool 是否存在；
- 过滤解析失败轨迹；
- 规范 Hermes XML 或 JSON tool calling 格式；
- 调整 system prompt 以适配目标部署格式。

### Simia-RL

Simia-RL 用 LLM 模拟环境 observation 和 reward。

agent 每轮输出 action，LLM simulator 根据：

- tool usage specification；
- environment feedback format；
- reference trajectory；
- interaction history；

生成 simulated tool output 或 error message。episode 结束后，LLM 根据 task objective 判断成功与否，给 reward 0/1。

这让 RL 不需要真实环境实现。论文使用 RAGEN/VeRL 做 GRPO，训练后评估在真实 benchmark 上。

## 实验分析

### 数据合成规模

作者从三类 seed 扩展：

- APIGen-MT 约 5K seed -> 90K trajectories；
- AgentTuning 668 seed -> 15K trajectories；
- OfficeBench 76 seed -> 30K samples。

synthesizer 使用 GPT-5 和 o4-mini。

### τ2-Bench

Simia-Tau(Qwen2.5-32B)：

- Airline 56.0；
- Retail 61.7；
- Average 58.9。

它超过 GPT-4o 的 54.2 average，也超过 xLAM-2-70B 的 56.3 average，接近 GPT-4.1 的 59.1。

7B/8B 模型也有明显收益：

- Simia-Tau(Qwen3-8B) average 49.3；
- Qwen3-8B baseline 23.8；
- Qwen3-8B-APIGen-MT-5k 35.7。

这说明 simulated trajectories 的规模优势大于只用真实 seed 微调。

### OfficeBench

OfficeBench 测试多 app 工作流。Simia-OB(Qwen3-8B) average 44.0，超过 GPT-4 的 31.1，也超过 Qwen3-8B-1apps-seed 的 29.6。

Simia-OB-RL(Qwen2.5-7B) average 49.6，高于 SFT-only 42.6，说明 simulated RL 还有额外收益。

### AgentBench

在 Mind2Web、OS、WebShop 上，Simia-AB(Qwen3-8B) average 42.6，接近 GPT-4 的 44.2，高于 GPT-4o 的 38.1。

WebShop 上 Qwen2.5-7B variant 达 69.2，高于 GPT-4 的 61.1。

### Simulated vs Real Seed Data

论文比较相同数据量下 real-environment seed 与 simulated data：

- 在 OfficeBench 和 AgentBench 上，simulated trajectories 可达到相近表现；
- 在 τ2-Bench 上，同量 simulated data 甚至更好；
- 随 simulated dataset 从几千扩到几万，表现继续提升。

这支持 Simia 的核心卖点：LLM simulation 的规模化优势。

### RL Case Study

OfficeBench 中，真实环境有时只返回简短失败信息，例如“创建日历事件失败”。模拟环境会生成更详细反馈，例如指出时间和午餐冲突。

这反而让 RL 更容易学习修正行为。这个结果有趣但也要谨慎：更详细的模拟反馈可能提升训练，但也可能和真实环境 observation distribution 不一致。

## 深度理解问答

### Q1：Simia 和 AWM/Agent-World 的路线差别是什么？

AWM/Agent-World 追求 executable sandbox：数据库、工具代码、MCP、verifier。Simia 追求 environment-free scaling：用强 LLM 直接模拟 observation 和 reward。前者工程成本高但 grounding 强，后者扩展快但 simulator bias 风险大。

### Q2：为什么 Simia 能工作？

许多 tool-use environments 的反馈是结构化文本/JSON，强 reasoning model 可能已经学到常见业务逻辑和格式规律。在 tool spec 和 reference trajectory 约束下，它能生成足够有用的训练信号。

### Q3：Simia 的最大风险是什么？

模型可能学习 simulator 的偏差：过于详细的错误信息、不真实的状态转移、过宽或过窄的 reward 判断。论文也承认 simulation may introduce distributional bias。

### Q4：Simia 更适合什么场景？

适合快速扩大 SFT/RL 经验数据，尤其是 tool schema 变化多但真实环境难部署的场景。对于强安全、强一致性、真实副作用明显的环境，则更适合 code/database-backed sandbox。

## 总结

### 价值

- 把 LLM-as-simulator 推到 agent training pipeline 中；
- 提供 Simia-SFT 和 Simia-RL 两套可扩展方案；
- 证明模拟轨迹在多个 benchmark 上可显著提升小模型；
- 展示 simulated feedback 可能比真实稀疏错误信息更适合训练。

### 局限

- simulator bias 难以完全量化；
- 实验 domain 有限，主要是 airline、retail、office、web/navigation；
- reward 由 LLM 判断，存在 reward hacking 风险；
- 与真实环境分布不一致时，收益可能转化失败。

### 适用场景

Simia 是 LLM-driven simulation 路线的强代表。读它时要和 From Word to World 配对：Simia 展示训练收益，From Word to World 提供判断 LLM simulator 可靠性的评估框架。
