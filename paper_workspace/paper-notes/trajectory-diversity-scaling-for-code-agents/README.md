# Beyond Quantity: Trajectory Diversity Scaling for Code Agents

> **论文**：Beyond Quantity: Trajectory Diversity Scaling for Code Agents  
> **作者**：Guhong Chen, Chenghao Sun, Cheng Fu, Qiyao Wang, Zhihong Huang, Chaopeng Wei 等  
> **发表**：arXiv 2026  
> **链接**：https://arxiv.org/pdf/2602.03219  
> **阅读时长**：约 40 分钟  
> **难度**：4/5，需要理解 MCP、code agent、合成轨迹、数据多样性指标和 benchmark  
> **前置知识**：tool-use SFT、MCP server、function calling、代码代理评测、entropy/complexity metrics

## 快速概览

TDScaling 的核心观点是：对 code/tool-use agent 来说，继续堆更多同质合成轨迹会很快撞到瓶颈，真正决定收益的是轨迹多样性。论文提出一个 diversity-first 数据合成框架，用 Business Cluster 保留真实 MCP 服务的逻辑结构，用 BlueprintAgent 生成场景蓝图，用多 agent 生成轨迹，并用 domain entropy、reasoning mode entropy 和 cumulative action complexity 主动引导数据往长尾和高复杂度区域扩展。

它和 GEM/EnvFactory 的区别在于：TDScaling 不把重点放在“从哪里来数据”或“环境是否可执行”，而是把“数据分布是否足够多样”作为第一优化目标。实验显示，在只有 500 条样本时，Qwen3-Coder-30B 的 BFCL multi-turn 就从 29.41 提升到 36.66；扩到 5,000 条后达到 40.44，并且代码任务整体也提升而不是被 tool tuning 拖垮。

## 论文概述

**问题**：MCP 让 code LLM 逐渐变成 tool-interactive agent，但现有合成数据往往同质、低复杂度、重复工具组合，数量增加后收益递减甚至负迁移。特别是纯 tool-use tuning 可能损害模型原有代码能力。

**方案**：提出 TDScaling，一套以轨迹多样性为目标的数据合成框架。它通过真实 MCP tool definitions 构造 Business Clusters，再用 blueprint-driven multi-agent pipeline 生成高复杂度、多领域、多推理模式的轨迹，并用 Code Tool 保持程序化推理能力。

**贡献**：

1. 将 trajectory diversity 定义为 code agent 数据 scaling 的核心变量，而不是只看样本数量。
2. 提出 Business Cluster sampling、BlueprintAgent、多 agent execution、Dynamic Schema Locking、Adaptive Evolution 和 Code Tool regularizer。
3. 在 BFCL、tau2、RebenchT、CodeCI、BIRD 上展示 tool-use 与 coding proficiency 的共同提升。

## 背景与动机

[背景知识] code agent 不只是写代码，还要调用工具、读 API 文档、处理结构化数据、运行脚本、修复 CI、查询数据库等。MCP 把这些能力标准化成 server/tool definitions，但也带来训练数据问题：工具太多，组合空间巨大，随机采样容易生成低价值重复样本。

数量 scaling 的问题在于：如果 10,000 条轨迹都集中在相似 domain、相似工具组合、相似推理模式，模型很快学会表面格式，之后新增数据只是在重复。更糟的是，纯工具调用数据可能让 code model 减少程序化推理，造成代码 benchmark 下降。

TDScaling 的回答是：训练预算固定时，应优先增加结构多样性。多样性包括三个层次：

- 覆盖更多业务/工具域；
- 覆盖更多推理模式；
- 覆盖更复杂的长链动作结构。

## 核心方法

### 1. Tool-Space Construction via Business Clusters

TDScaling 从 30,000 个 MCP-compliant tool definitions 出发，把每个 MCP server 当作一个 Business Cluster $\mathcal{B}$。这样做的原因是：真实 MCP server 内部的工具通常围绕一个服务或业务域组织，天然包含逻辑依赖。

与把所有工具打散成 API endpoint 相比，Business Cluster 能保留真实服务结构。例如一个 project management server 里的 `create_task`、`assign_user`、`update_status`、`list_comments` 之间有业务关联，不应该被随机拆散。

论文从原始工具池中选择 6,944 个 high-quality Business Clusters，用贪心策略最大化功能覆盖并减少冗余。

### 2. BlueprintAgent

对每个选中 cluster，BlueprintAgent 生成场景蓝图：

$$
\mathcal{S}_{bp} = (g_i, P_i, C_i, \Psi_i)
$$

其中：

- $g_i$：用户目标；
- $P_i$：执行计划；
- $C_i$：约束；
- $\Psi_i$：strategy profile，用于控制推理风格和复杂度。

Blueprint 的作用是先确定任务结构，再生成对话轨迹。这样可以避免模型边聊边编导致目标漂移。

### 3. Multi-Agent Execution + Dynamic Schema Locking

轨迹生成由多个 agent 协作：

- UserAgent：扮演用户并提出自然需求；
- AssistantAgent：选择工具、调用工具、必要时写代码；
- ObservationAgent：生成工具返回；
- QualityAgent：检查格式、逻辑一致性和现实性。

Dynamic Schema Locking 是为了防止工具返回结构在多轮中漂移。一旦某个工具在第 $T$ 轮产生某种输出 schema，后续 $T+1...N$ 必须保持一致。这对长链工具调用很关键，因为后续参数常依赖前面的返回字段。

### 4. Code Tool as Regularizer

论文引入 sandboxed Python Code Tool，并遵循 General-Tool-First 原则：只有当任务需要标准工具无法完成的计算逻辑时才注入 Code Tool。

这个设计有两层作用：

- 执行层面：复杂排序、过滤、计算、JSON 处理交给 Python，减少算术和结构化推理幻觉。
- 训练层面：让 code model 在 tool-use tuning 中继续练程序化思维，缓解 catastrophic forgetting。

### 5. Adaptive Evolution

TDScaling 用全局记忆记录已生成轨迹的分布，并用多样性指标发现空白区域，驱动 BlueprintAgent 生成更长尾、更复杂的场景。

核心指标包括：

$$
H_{\mathrm{dom}} = - \sum_{B_k \in \mathcal{B}} p(B_k)\log p(B_k)
$$

Domain Entropy 衡量业务/工具域覆盖，避免数据集中在少数 cluster。

$$
H_{\mathrm{mode}} = - \sum_{m \in M} p(m)\log p(m)
$$

Reasoning Mode Entropy 衡量推理模式覆盖，例如检索、比较、条件分支、计算、修复等。

Cumulative Action Complexity, CAC，用工具选择成本、参数实例化复杂度和跨域切换成本衡量轨迹执行难度。它不是简单数 tool calls，而是试图衡量多步 action 的认知负载。

## 实验分析

### 设置

训练 backbone：

- Qwen3-Coder-30B-A3B-Instruct；
- Qwen3-30B-A3B-Instruct 用于测试泛化。

数据规模：

- 500 samples：压力测试数据效率；
- 5,000 samples：比较性能上限。

评测：

- general tool-use：BFCL、tau2-Bench；
- coding tasks：RebenchT、CodeCI、BIRD。

### Tool-use 主结果

| 模型 | BFCL | TAU-AIR | TAU-RET | TAU-TEL | Avg |
|---|---:|---:|---:|---:|---:|
| Qwen3-Coder-30B-A3B | 29.41 | 36.50 | 58.55 | 41.45 | 41.48 |
| TDScaling 500 | 36.66 | 40.00 | 63.38 | 55.92 | 48.99 |
| TDScaling 5000 | 40.44 | 44.00 | 64.69 | 60.75 | 52.47 |

关键点：500 条高多样性样本已经超过 Qwen3-Coder-480B-A35B 在 BFCL 上的 35.91；5,000 条继续提升，说明多样性足够时数量增加仍有收益。

### Coding 主结果

在 RebenchT、CodeCI、BIRD 等代码任务上，TDScaling overall 从 Qwen3-Coder-30B 的 30.99 提升到 34.99。很多工具数据训练方法会造成 coding negative transfer，而 TDScaling 通过 Code Tool 和程序化推理保持了代码能力。

### 消融

完整模型平均 38.79。去掉 Code Tool 后，BFCL 和 TAU 反而略高，但 coding performance 下降，BIRD 从 43.83 降到 41.58，整体平均 37.48。说明 Code Tool 不是单纯提升 function calling，而是让工具能力和代码能力之间取得更好 trade-off。

### 多样性证据

TDScaling 数据比 baseline 明显更广、更复杂：

- Reasoning Mode Entropy：8.97 vs 5.42；
- Domain Entropy：4.25 vs 2.15；
- CAC 均值：20.9 vs 11.3。

这支持作者的主张：不是“多生成一点”，而是主动扩大有效解空间。

## 相关工作与脉络

TDScaling 属于 trajectory synthesis/data scaling，但与 GEM 的 text-to-trajectory 不同，它关注数据分布的结构控制；与 EnvFactory 不同，它不主要强调可执行环境生成，而是强调在 MCP 工具空间中选择和演化高多样性轨迹；与 Qwen-AgentWorld 不同，它不学习环境动态，而是训练 code/tool-use agent 的行为。

按 Scalable Environments 的 taxonomy，它更接近 trajectory scaling：主要交付物是训练轨迹。但它也借助 MCP server 的 Business Cluster 结构，尽量保留工具生态中的环境/业务依赖。

## 深度理解问答

### Q1：为什么“多样性”比“数量”更重要？

如果训练数据同质，模型很快学完格式和常见模式，后续样本只重复已有分布。多样性增加的是新的 domain、新的工具组合、新的推理模式和更复杂的动作链，等于扩大训练信号的有效覆盖。

### Q2：Business Cluster 和随机采样工具有什么区别？

随机采样可能把不相关工具拼在一起，生成不真实任务。Business Cluster 保留 MCP server 的天然服务边界，让工具组合更符合真实业务逻辑。例如支付、订单、库存工具在同一 cluster 中更可能形成有效流程。

### Q3：Code Tool 为什么能防止 coding 能力退化？

纯工具调用训练可能让模型把所有问题都转成 API 调用，减少写代码、调试和程序化计算。Code Tool 要求模型在合适场景中写 Python 处理结构化数据，相当于把 code model 的预训练优势继续接入 tool-use 轨迹。

### Q4：Dynamic Schema Locking 解决什么问题？

合成环境响应时，LLM 可能这一轮返回 `user_id`，下一轮又把同一对象写成 `uid` 或嵌套结构变化。长链工具调用依赖稳定 schema。Dynamic Schema Locking 强制后续轮次遵守已生成结构，减少结构幻觉。

## 总结与局限

**价值**：

- 明确指出 trajectory scaling 的瓶颈不是数量，而是结构多样性；
- 提供可量化指标：domain entropy、reasoning mode entropy、CAC；
- 用 Business Cluster 保留 MCP 生态的真实逻辑依赖；
- 用 Code Tool 把 tool-use 与 coding proficiency 统一起来。

**局限**：

- 合成 pipeline 依赖强 teacher/multi-agent 生成，单条轨迹成本较高；
- 多样性指标虽然有用，但仍是代理指标，不保证任务真实有价值；
- 主要面向 MCP/code-agent 场景，迁移到 GUI、web、robotics 需要重新设计 cluster 和 complexity；
- 部分数据/组件发布可能受 licensing、privacy 和内部政策限制。

**一句话结论**：TDScaling 的核心贡献是把 agent 数据合成从“堆样本数”推进到“控制有效覆盖”，说明高密度、高多样性的少量轨迹可能比大量同质轨迹更有训练价值。
