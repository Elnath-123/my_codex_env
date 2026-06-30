# 概念

## Executable Rule Set

**一句话定义**：把环境定义为可执行交互规则，而不是任务集合或文本描述。

**为什么这篇论文需要它**：论文用这个定义区分 trajectory、task 和 environment 三种 scaling。

**技术细节**：

$$
\mathcal{E}=(\mathcal{S},\mathcal{A},T,\mathcal{O},\Omega,\mathcal{Y})
$$

其中 $\mathcal{S}$ 是状态空间，$\mathcal{A}$ 是动作接口，$T$ 是状态转移，$\mathcal{O}$ 是观测空间，$\Omega$ 是观测接口，$\mathcal{Y}$ 是环境信号。

**常见误解**：环境不是“有很多任务的 benchmark”；必须能执行、能返回观测和信号。

## Trajectory Scaling

**一句话定义**：在固定环境和任务族内增加或改进交互轨迹。

**为什么这篇论文需要它**：很多被称为 environment scaling 的工作其实只是扩轨迹。

**技术细节**：扩展 $p(\tau \mid \mathcal{E},x)$，主要交付物是 trajectory buffer。

**常见误解**：更多轨迹可以提升 agent，但不等于 agent 学会跨环境规则迁移。

## Task Scaling

**一句话定义**：在固定环境规则下扩展目标、约束或初始条件。

**技术细节**：扩展 $p(x\mid\mathcal{E})$，但 $\mathcal{A},T,\Omega,\mathcal{Y}$ 不变。

**常见误解**：同一 API/GUI 中生成更多用户目标，通常仍是 task scaling。

## Environment Scaling

**一句话定义**：扩展可执行环境规则集分布 $p(\mathcal{E})$。

**为什么这篇论文需要它**：作者认为 generalizable agents 需要面对世界级分布转移，而不是只在固定规则里做更多任务。

**技术细节**：改变 action interface、transition dynamics、observation process 或 feedback signal 中至少一个 agent 可感知维度。

**常见误解**：环境代码内部不同但 agent 行为上不可区分，不一定构成有效 environment scaling。

## Programmatic Generators

**一句话定义**：用程序化规则生成可执行环境。

**优点**：可复现、可验证、可控、适合课程学习和压力测试。

**局限**：语义丰富度可能不足，容易模板化。

## Generative World Models

**一句话定义**：用生成模型从提示或数据中生成交互式世界。

**优点**：覆盖广、开放性强、语义丰富。

**局限**：validity、controllability、consistency、verifiability 更难保证。
