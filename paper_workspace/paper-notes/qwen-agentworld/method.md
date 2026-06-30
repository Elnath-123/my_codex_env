# 方法

## 问题形式化

给定环境说明、历史交互和当前动作，语言世界模型预测下一条观测：

$$
p_\theta(o_{t+1} \mid s_{\mathrm{env}}, h_{\le t}, a_t)
$$

其中：
- $s_{\mathrm{env}}$：系统提示、环境描述、工具 schema、任务上下文；
- $h_{\le t}$：历史 observation/action/tool result；
- $a_t$：当前 agent action；
- $o_{t+1}$：动作执行后的环境 observation。

这一步解决的问题：把不同 agent 环境统一成“动作后果预测”，使终端、网页、工具调用、GUI 等反馈都能进入同一个训练目标。

## 架构或算法

Qwen-AgentWorld 基于 Qwen 系列 MoE 模型训练两种规模：

- Qwen-AgentWorld-35B-A3B；
- Qwen-AgentWorld-397B-A17B。

模型本身是语言模型，关键变化在训练数据、目标和 RL reward，而不是引入单独的物理状态空间或传统动态模型。

## 目标函数

核心监督目标是 next-observation language modeling。RL 阶段使用混合奖励：

- rubric reward：judge 按 Format、Factuality、Consistency、Realism、Quality 等维度评价；
- rule-based reward：在可验证任务中使用规则检查；
- grounded reference：评分时参考真实环境 observation，而不是只看自然性。

## 训练流程

1. **数据构造**：从真实 agent/environment 交互中抽取环境轨迹，形成 action-observation pairs。
2. **CPT**：用非 thinking 的环境轨迹和专业语料注入世界知识。
3. **SFT**：用显式 next-state-prediction 样本激活推理格式。
4. **RL**：用混合 reward 细化输出质量与 fidelity。
5. **评估**：在 AgentWorldBench 上预测下一 observation，并用五维 rubric 评分。

## 推理流程

作为 simulator 时：

1. 接收 agent 当前历史与 action；
2. 生成下一条 observation；
3. 把 observation 返回给 agent；
4. agent 继续行动，形成 simulated rollout；
5. 对 rollout 进行 RL 更新。

作为 warm-up 时：

1. 将普通 agent checkpoint 放到 next-observation prediction 任务中训练；
2. 训练后再用于 Terminal/SWE/Search/BFCL 等下游任务；
3. 预期收益来自更强的行动前预测与错误预判能力。

## 复杂度与成本

成本主要来自三部分：

- 1000 万级真实环境轨迹的收集与清洗；
- 35B/397B 规模模型的 CPT/SFT/RL；
- AgentWorldBench 的 judge-based evaluation。

论文展示了能力，但完整复现门槛高，尤其是训练数据和内部 checkpoint。

## 实现细节

- 覆盖 7 类 domain：MCP、Search、Terminal、SWE、Android、Web、OS。
- AgentWorldBench 包含 2,170 个样本，来自 9 个 benchmark。
- RL 训练中不同 rubric 维度收敛速度不同：格式较快，consistency 等更慢。
- controlled simulation 通过控制指令构造特定环境扰动和困难案例。
