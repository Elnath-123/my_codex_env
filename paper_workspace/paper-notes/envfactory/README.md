# EnvFactory: Scaling Tool-Use Agents via Executable Environments Synthesis and Robust RL

> **论文**：EnvFactory: Scaling Tool-Use Agents via Executable Environments Synthesis and Robust RL  
> **作者**：Minrui Xu, Zilin Wang, Mengyi Deng, Zhiwei Li, Zhicheng Yang, Xiao Zhu 等  
> **发表**：arXiv 2026  
> **链接**：https://arxiv.org/pdf/2605.18703  
> **阅读时长**：约 40 分钟  
> **难度**：4/5，需要理解 MCP/tool-use、可执行环境、SFT、RL 和 benchmark 评测  
> **前置知识**：tool schema、stateful database、multi-turn trajectory、RL reward、BFCL/tau2/VitaBench/MCP-Atlas

## 快速概览

EnvFactory 解决的是 tool-use agent 训练中的两个实际瓶颈：缺少可扩展、稳定、可执行的工具环境，以及缺少自然、隐式、多轮的训练轨迹。它自动从真实资源中发现场景，生成带数据库和工具接口的 MCP 环境，再通过工具依赖图和拓扑采样合成用户意图与轨迹，最后用 SFT+RL 训练 Qwen3 系列模型。

这篇的关键创新是把“环境合成”和“轨迹合成”绑在一起：不是只写工具调用对话，而是先构造能执行、能验证、能产生状态变化的环境，再从环境的工具拓扑中生成任务。论文用 85 个验证环境、842 个工具和 2,575 条训练轨迹，就在 BFCL、MCP-Atlas、tau2、VitaBench 上取得稳定提升。

## 论文概述

**问题**：Agentic RL 需要大量可 rollout 的工具环境和高质量轨迹，但真实 API 成本高且不稳定，LLM simulator 容易幻觉，简单合成轨迹又常常像“操作说明书”，不符合真实用户的隐式意图。

**方案**：EnvFactory 自动化生成 executable MCP environments，并围绕这些环境合成自然多轮工具使用轨迹。整体由两条 pipeline 组成：

1. **EnvGen**：Search Agent 找真实资源和场景，Code Agent 生成数据库、schema、工具接口和代码，Test Agent 生成测试并反馈修复。
2. **QueryGen**：从工具依赖图采样多步任务，生成自然用户意图、轨迹和验证信号，支持 SFT 与 RL。

**贡献**：

1. 构造 85 个 verified executable MCP environments，覆盖 7 个 domain 和 842 个工具。
2. 生成 1,622 条 SFT 轨迹和 953 条 RL 轨迹，共 2,575 条多轮多步训练样本。
3. 提出 topology-aware sampling 与混合 RL reward，使轨迹既符合工具依赖，又能用状态等价和轨迹一致性训练 agent。

## 背景与动机

[背景知识] tool-use agent 的训练质量取决于环境质量。一个工具调用轨迹只有在背后存在真实或可执行的状态系统时，才有稳定的反馈信号。例如“订机票”不是只调用 `search_flight` 和 `book_flight`，还涉及用户资料、库存、价格、订单状态、取消规则和错误处理。

现有环境来源大致有三类：

- **真实生产 API**：最真实，但成本高、延迟大、权限和外部状态不稳定，不适合大规模 RL。
- **LLM 模拟器**：便宜灵活，但容易幻觉状态，长链调用时一致性差。
- **合成环境**：用代码、数据库和工具 schema 重建环境，兼顾可控和可验证，但构建成本仍高。

EnvFactory 的立场是：要把合成环境自动化，让 LLM agent 自己搜索真实资料、生成环境代码、写测试、修复 bug；然后从环境拓扑中生成训练任务，而不是手写任务。

## 核心方法

### EnvGen：自动构造可执行环境

EnvGen 由三个 agent 协作：

1. **Search Agent**：提出领域场景并搜索真实资源，例如电商、金融、旅行、办公、生活、研究、工具类服务。
2. **Code Agent**：根据资源生成环境，包括数据库 schema、初始数据、MCP tool definitions、业务逻辑和文档。
3. **Test Agent**：写单元测试、检查状态转移和工具输出，把错误报告反馈给 Code Agent 迭代修复。

最终产物不是一组提示词，而是能运行的 stateful MCP environment。这里的“stateful”很重要，因为多轮 tool-use 的核心难点是动作会改变数据库或环境状态。

### ToolGraph：把工具依赖显式化

EnvFactory 为每个环境构造工具依赖图。节点是工具，边表示工具之间的参数/逻辑依赖。

依赖识别分两步：

- 语义匹配：用 embedding 模型判断一个工具输出字段是否可能作为另一个工具输入字段；
- LLM refinement：让模型判断这种匹配是否在业务逻辑上成立。

例如 `search_hotels` 输出的 `hotel_id` 可以作为 `book_hotel` 的输入；但两个字段名字相似不代表一定可连接，所以需要逻辑检查。

### Topology-aware sampling

有了 ToolGraph 后，QueryGen 不再随机拼工具，而是沿图采样可执行路径。采样时区分两类参数：

- **内部依赖参数**：来自前序工具输出，例如订单 ID、用户 ID、航班 ID。
- **外部用户参数**：必须由用户意图提供，例如预算、日期、偏好。

这一步保证生成的任务既有多步依赖，又不会要求用户显式说出所有内部 ID。最终用户请求会更自然，例如“帮我找一个下周去东京的便宜航班并预订靠窗座位”，而不是“先调用 A，再把返回的 id 传给 B”。

### RL reward

论文使用混合奖励：

$$
R = \alpha R_{\mathrm{traj}} + (1-\alpha)R_{\mathrm{state}} - \gamma P_{\mathrm{length}}
$$

其中：

- $R_{\mathrm{traj}}$：轨迹级匹配或行为一致性；
- $R_{\mathrm{state}}$：执行后环境状态是否等价或正确；
- $P_{\mathrm{length}}$：长度惩罚，避免无意义拖长对话；
- $\alpha$：轨迹奖励和状态奖励的权重。

这一步解决的问题：只看轨迹会鼓励表面模仿，只看最终状态又可能忽略过程质量。两者结合更适合多轮工具使用。

## 实验分析

### 设置

EnvFactory 构造 85 个环境，842 个工具，覆盖 commerce、finance、travel、office、lifestyle、research、utilities 七个 domain。训练数据包括 1,622 条 SFT 轨迹和 953 条 RL 轨迹。平均每个对话 4.82 轮，每轮 3.29 个步骤。

训练 backbone 是 Qwen3-1.7B、4B、8B。评测包括：

- BFCL v3 multi-turn；
- tau2-Bench；
- VitaBench；
- MCP-Atlas。

### 主结果

SFT 阶段已经带来明显提升，RL 在此基础上进一步提高：

| 模型 | Base overall | EnvFactory SFT | EnvFactory full |
|---|---:|---:|---:|
| Qwen3-1.7B | 约 14-17 区间 | 18.60 | 19.74 |
| Qwen3-4B | 24.09 | 27.29 | 30.77 |
| Qwen3-8B | 29.23 | 30.82 | 33.40 |

论文中特别强调：

- Qwen3-4B 在 BFCL multi-turn 上从 33.50 提升到 48.50；
- Qwen3-8B 在 BFCL multi-turn 上从 46.50 到 49.00；
- Qwen3-8B 在 MCP-Atlas pass rate 从 5.15 到 13.75，mean coverage 从 22.86 到 25.98；
- Qwen3-4B 在 VitaBench 从 7.67 到 16.00。

### Scaling 与效率

作者比较 50、75、85 个环境的训练结果，发现环境数量增加时 BFCL-v3 multi-turn 表现持续提升，但 75 到 85 的边际收益变小。这符合环境扩展常见规律：前期新增环境带来新的工具 schema 和状态转移，后期可能出现业务逻辑重叠。

重要的是，EnvFactory 用 85 个环境和 2,575 条任务就达到较强效果，比一些 concurrent work 使用更少环境/任务。这说明“可执行 + verified + dependency-aware”的数据密度很高。

### 消融

- **直接 RL vs SFT+RL**：直接 RL 能提升部分指标，但不如先 SFT 建立 cold-start 行为再 RL 稳定。
- **refinement**：精炼后的 query/trajectory 在 Miss-Func、Miss-Param 等需要隐式意图理解的设置上更好。
- **reward 权重**：$\alpha=0.5$ 最好，只有 state reward 或只有 trajectory reward 都会退化，说明最终状态和过程行为都重要。

### 结论边界

实验支持 EnvFactory 生成的环境和轨迹对 tool-use agent 训练有效，尤其在多轮、多工具、状态依赖任务中。但它没有完全证明这些合成环境覆盖真实工具生态的全部复杂性。MCP-Atlas 评测还因为网络问题使用了 30/36 servers 和 291/500 tasks 的子集，这一点需要注意。

## 相关工作与脉络

EnvFactory 是 environment scaling 路线中的“可执行环境工厂”。它和几篇相关论文的关系：

- 相比 Qwen-AgentWorld：EnvFactory 生成真实可执行环境；Qwen-AgentWorld 学语言世界模型模拟环境。
- 相比 GEM：EnvFactory 先造环境再造轨迹；GEM 从文本直接合成工具轨迹，更偏 trajectory scaling。
- 相比 TDScaling：EnvFactory 强调环境可执行和状态验证；TDScaling 强调有限预算下的轨迹多样性。
- 相比 Scalable Environments taxonomy：EnvFactory 更接近真正的 environment scaling，因为它改变 action interface、state transition、observation 和 verifier。

## 深度理解问答

### Q1：EnvFactory 为什么不直接从真实 API 训练？

真实 API 更真实，但 RL 需要大量 rollout。生产 API 有权限、网络、价格、速率限制和外部状态变化问题。EnvFactory 用合成 MCP 环境复制业务逻辑和状态系统，让训练稳定、可并行、可重置。

### Q2：为什么 ToolGraph 很关键？

多工具任务难点在依赖结构。随机选 5 个工具很容易得到无法执行或业务上不连贯的任务。ToolGraph 让采样沿着真实参数和逻辑依赖走，保证任务需要多步推理，同时仍可执行。

### Q3：什么叫“隐式用户意图”？

真实用户通常不会说“把上一步返回的 hotel_id 传给 book_hotel”。用户只说目标和偏好，agent 必须自己发现需要先搜索再预订。EnvFactory 的 QueryGen 会把内部依赖隐藏在环境执行中，只让用户表达自然目标。

### Q4：EnvFactory 算不算 environment scaling？

算，而且比较典型。它的产物是可重复 rollout 的 MCP environment，包含新的工具接口、数据库状态、状态转移和验证逻辑，不只是固定环境中的更多任务或轨迹。

### Q5：这篇最值得借鉴的设计是什么？

不是某个具体 benchmark 数字，而是“先构造可执行环境，再从工具拓扑生成自然任务”。这比直接让 LLM 写工具调用轨迹更可靠，因为每一步都能被环境状态约束。

## 总结与局限

**价值**：

- 给 tool-use agent 提供了一条自动化环境合成路线；
- 强调 stateful executable environment，比纯文本轨迹更可靠；
- 用 ToolGraph 把多工具依赖变成可采样结构；
- 证明少量高密度环境和轨迹也能有效训练 Qwen3 系列模型。

**局限**：

- EnvGen 依赖强 LLM 作为 Search/Code/Test agent，环境质量受模型能力影响；
- 自动生成环境仍可能遗漏真实 API 的边界行为和安全约束；
- 部分评测使用 benchmark 子集；
- 论文主要展示短期 benchmark 收益，对长期 RL 中环境偏差如何积累讨论较少。

**一句话结论**：EnvFactory 的核心贡献是把 agent 训练数据从“写轨迹”推进到“造可执行世界再采轨迹”，这是 environment scaling 走向工程基础设施的一步。
