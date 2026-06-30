# 概念

## Language World Model, LWM

**一句话定义**：用语言模型预测 agent 执行动作后的下一条环境观测。

**为什么这篇论文需要它**：论文的核心对象就是 LWM。它把终端、搜索、MCP、GUI、网页、代码仓库等环境的状态转移统一成 next-observation prediction。

**直觉解释**：普通 agent 像“玩家”，输入任务后决定下一步动作；LWM 像“游戏引擎/环境模拟器”，输入玩家动作后返回世界变化。

**技术细节**：模型条件包括系统提示、环境说明、历史 observation/action、当前 action，并输出下一步 observation。训练经过 CPT、SFT、RL 三阶段。

**常见误解**：LWM 不是一个更会调用工具的 agent；它主要学习动作后果。它可以被用来训练 agent，但自身任务是模拟环境反馈。

## AgentWorldBench

**一句话定义**：评估语言世界模型预测环境下一观测质量的 benchmark。

**为什么这篇论文需要它**：没有 benchmark 就无法比较 simulator fidelity。AgentWorldBench 从真实环境交互中抽样，避免只评估语言流畅度。

**直觉解释**：把真实环境已经返回过的 observation 当标准答案，让模型在同样上下文里预测，再看预测是否事实正确、连贯、真实且有用。

**技术细节**：包含 2,170 个样本，来自 5 个 frontier model 在 9 个 agent benchmark 上的交互，覆盖 7 类 domain。评分使用 grounded five-dimensional rubric。

**常见误解**：它不是 agent 成功率 benchmark，而是 world-model prediction benchmark。

## Sim RL

**一句话定义**：让 agent 在模拟环境中 rollout，并用模拟反馈做强化学习。

**为什么这篇论文需要它**：Qwen-AgentWorld 的一个主要应用就是作为 decoupled simulator，减少真实环境训练成本。

**直觉解释**：不是每次训练都进真实网站或终端，而是让 LWM 先扮演环境，agent 在里面练习。

**技术细节**：论文在 OpenClaw、MCP、WideSearch 等场景中使用模拟环境训练 agent，再到真实 benchmark 上评估。

**常见误解**：模拟不是越像真实越好；controlled simulation 说明可控地产生难例往往比被动复刻真实分布更有训练价值。

## LWM RL Warm-up

**一句话定义**：先用环境预测任务训练模型，再把模型用于下游 agent 任务。

**为什么这篇论文需要它**：作者想证明世界模型不仅能外部模拟环境，也能内部增强 agent 的行动前推演能力。

**直觉解释**：先让模型练“我做这步会发生什么”，再让它练“我应该做哪步”。

**技术细节**：论文对 Qwen3.5-35B-A3B-SFT 做 LWM RL 后，在 Terminal-Bench、SWE-Bench、WideSearch、Claw-Eval、BFCL 等 benchmark 上都有提升。

**常见误解**：这不是普通领域继续预训练；它的目标是 next-observation prediction，信号更贴近环境动态。
