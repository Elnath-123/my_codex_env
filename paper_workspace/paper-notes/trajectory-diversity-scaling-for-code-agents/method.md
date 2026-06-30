# 方法

## 问题形式化

在固定训练预算下，优化轨迹数据集 $\mathcal{D}$ 的有效覆盖，而不是只最大化样本数：

$$
\max_{\mathcal{D}} \; \mathrm{Utility}(\mathcal{D})
\quad \text{s.t.} \quad |\mathcal{D}| \le B
$$

TDScaling 用 domain entropy、reasoning mode entropy 和 CAC 作为 utility 的代理。

## 架构或算法

TDScaling 四阶段：

1. Tool-Space Construction：MCP tools -> Business Clusters。
2. Blueprint Synthesis：BlueprintAgent 生成任务蓝图。
3. Multi-Agent Execution：User/Assistant/Observation/Quality agents 生成和验证轨迹。
4. Adaptive Evolution：根据多样性指标更新 Global Memory，引导后续生成。

## 目标函数与指标

Domain Entropy：

$$
H_{\mathrm{dom}} = - \sum_{B_k \in \mathcal{B}} p(B_k)\log p(B_k)
$$

Reasoning Mode Entropy：

$$
H_{\mathrm{mode}} = - \sum_{m \in M} p(m)\log p(m)
$$

Cumulative Action Complexity：

论文把动作复杂度拆成工具选择、参数实例化和跨域切换成本，并对轨迹累加。直觉上衡量长链、多约束、多工具组合任务的复杂度。

## 训练流程

1. 收集 30,000 个 MCP-compliant tool definitions。
2. 按 MCP server 构造 Business Clusters。
3. 贪心选择 6,944 个 high-quality clusters。
4. BlueprintAgent 根据 Global Memory 选择长尾策略并生成蓝图。
5. 多 agent 生成轨迹，ObservationAgent 使用 Dynamic Schema Locking。
6. QualityAgent 过滤不一致或不现实轨迹。
7. 用 500 或 5,000 条高多样性数据 fine-tune Qwen3-Coder-30B。

## 推理流程

训练后的 code agent 在 tool-use benchmark 中按用户请求调用 MCP/API 工具；在需要复杂计算时，可以学习到使用代码工具或程序化推理的行为模式。

## 复杂度与成本

成本主要来自：

- 大规模 MCP 工具解析和 cluster 选择；
- Blueprint/multi-agent 生成；
- QualityAgent 验证；
- 为提高 diversity 主动探索长尾场景带来的生成成本。

论文也承认：TDScaling 牺牲了生成速度，换取更高的数据质量密度。

## 实现细节

- backbone：Qwen3-Coder-30B-A3B-Instruct。
- 数据规模：500 和 5,000 samples。
- general tool-use benchmark：BFCL、tau2-Bench。
- coding benchmark：RebenchT、CodeCI、BIRD。
- Code Tool 是 sandboxed Python interpreter，并按 General-Tool-First 原则动态注入。
