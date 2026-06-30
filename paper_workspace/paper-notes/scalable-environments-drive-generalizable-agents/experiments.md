# 实验

## 数据集或环境

这篇是 position/taxonomy paper，没有新构造训练数据集，也没有训练 agent。

## 基线方法

无标准 baseline。论文讨论已有工作时，把它们归入 trajectory scaling、task scaling 或 environment scaling。

## 评价指标

论文提出环境套件应报告的指标，而不是实验指标：

- Executability：能否运行、重置、重复 rollout；
- Signals：reward/verifier/termination 是否可靠；
- Coverage：是否沿 action、transition、observation、feedback 等维度扩展；
- Complexity：solution horizon、action branching、feedback sparsity 等行为复杂度；
- Efficiency：生成成本、有效环境成本、simulation step 成本。

## 主结果

无数值主结果。主要结果是 taxonomy：

| 类型 | 扩展对象 | 主要交付物 | 是否改变规则集 |
|---|---|---|---|
| Trajectory scaling | $p(\tau\mid\mathcal{E},x)$ | 更多/更好轨迹 | 否 |
| Task scaling | $p(x\mid\mathcal{E})$ | 更多目标/约束/初始条件 | 否 |
| Environment scaling | $p(\mathcal{E})$ | 新可执行规则集 | 是 |

## 消融实验

无。

## Scaling 与敏感性分析

论文讨论 scaling 维度而非实证曲线。它强调环境数量之外，还要看行为可区分性、信号可靠性和规则复杂度。

## 证据实际支持了什么

它提供概念框架和判别标准，适合作为阅读 EnvFactory、Qwen-AgentWorld、GEM、TDScaling 等论文的“尺子”。

## 缺失或薄弱的证据

- 没有实证验证 environment scaling 一定优于 task/trajectory scaling；
- 没有统一量化指标的 benchmark；
- 对真实产品环境中的安全、权限和不可逆动作讨论较少。
