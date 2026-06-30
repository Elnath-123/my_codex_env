# 方法

## 问题形式化

环境：

$$
\mathcal{E}=(\mathcal{S},\mathcal{A},T,\mathcal{O},\Omega,\mathcal{Y})
$$

任务：

$$
x \sim p(x\mid\mathcal{E})
$$

轨迹：

$$
\tau \sim p(\tau\mid\mathcal{E},x,\pi)
$$

这三个分布对应三种 scaling：

- trajectory scaling：扩展 $p(\tau\mid\mathcal{E},x)$；
- task scaling：扩展 $p(x\mid\mathcal{E})$；
- environment scaling：扩展 $p(\mathcal{E})$。

## 架构或算法

这篇不是系统论文，没有提出训练算法。它提供的是 taxonomy 和评估框架：

1. 先把环境定义成可执行规则集；
2. 再按主要交付物区分三种 scaling；
3. 对边界案例给出判别规则；
4. 总结环境构造的两条范式；
5. 提出 scalable environment suite 的评估维度。

## 目标函数

对于跨环境泛化，论文给出目标形式：

$$
\max_{\pi,L}\; \mathbb{E}_{\mathcal{E}\sim p(\mathcal{E})}\left[\mathbb{E}_{\tau \sim p(\tau \mid \mathcal{E},\pi,L)}[\mathcal{Y}(\tau;\mathcal{E})]\right]
$$

其中：
- $\pi$：策略；
- $L$：从经验更新内部状态的学习机制；
- $\mathcal{Y}$：环境定义的反馈信号。

这一步解决的问题：把 general agent training 从单环境优化，改写成对环境分布的期望优化。

## 训练流程

无具体训练流程。论文建议 environment scaling 可以服务于：

- 跨环境 meta-learning；
- local environment perturbation；
- dynamics inference；
- modular skill reuse；
- curriculum generation。

## 推理流程

无具体推理算法。核心观点是 agent 在新环境中需要通过观察、动作和反馈更新内部状态，而不是依赖固定策略。

## 复杂度与成本

论文建议环境套件报告：

- 生成 throughput；
- 每个 valid environment 的成本；
- 每步 simulation cost；
- 可复现性和 crash-free rollout；
- signal reliability。

## 实现细节

文章使用 figure/taxonomy 对现有工作进行定位，不提供可运行代码系统。
