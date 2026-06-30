# 核心主张

## 主张 1：通用 agent 的泛化需要 environment scaling

**主张**：[论文原文] 只增加固定环境内的轨迹或任务不足以训练跨规则集泛化能力。

**证据**：
- 论文形式化区分 $p(\tau\mid\mathcal{E},x)$、$p(x\mid\mathcal{E})$ 和 $p(\mathcal{E})$。
- 讨论 action interface、transition、observation、feedback 变化带来的 world-level distribution shift。

**解释**：如果规则不变，agent 主要学习的是同一世界内的目标泛化；规则变了才需要适应新环境。

**限制**：这是 position/taxonomy paper，没有大规模实验直接验证。

**可信度**：中-高

## 主张 2：环境应被定义为 executable rule set

**主张**：[论文原文] 环境不是任务集合，而是决定动作、转移、观测和信号的可执行规则系统。

**证据**：
- Section 2 给出 $\mathcal{E}=(\mathcal{S},\mathcal{A},T,\mathcal{O},\Omega,\mathcal{Y})$。

**解释**：这个定义能把“任务变了”和“世界规则变了”清楚分开。

**限制**：真实系统中 rule-set 边界可能模糊，例如网页内容变化和接口变化交织。

**可信度**：高

## 主张 3：Programmatic generators 和 generative world models 是互补路线

**主张**：[论文原文] 程序化生成器强调可控与验证，生成式世界模型强调覆盖和开放性。

**证据**：
- Section 4 比较两类环境构造范式。
- 论文建议用 programmatic scaffold 提供 verification hooks，用 world model 提供语义丰富度。

**解释**：前者像可靠骨架，后者像开放内容与动态生成。

**限制**：互补关系还停留在概念层，没有统一系统实验证明。

**可信度**：中

## 主张 4：环境套件评估不能只数实例数量

**主张**：[论文原文] scalable environment suites 应报告 executability、signals、coverage、complexity、efficiency。

**证据**：
- Section 5 提出环境评估 checklist。

**解释**：数量多但不能运行、信号不可靠或覆盖重叠，并不能推动 generalization。

**限制**：这些指标如何标准化量化仍需后续工作。

**可信度**：高
