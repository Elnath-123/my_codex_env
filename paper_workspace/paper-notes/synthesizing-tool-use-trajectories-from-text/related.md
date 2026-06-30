# 相关工作

## 问题脉络

GEM 属于 tool-use data synthesis，核心关注从非交互式文本中合成多轮工具使用轨迹。它扩展的是训练轨迹分布，而不是环境分布。

## 最接近的论文

| 论文 | 问题 | 方法 | 差异 |
|---|---|---|---|
| EnvFactory | 缺少可执行工具环境 | EnvGen + ToolGraph + RL | EnvFactory 先造可执行环境，GEM 先读文本造轨迹 |
| TDScaling | 轨迹数量之外的多样性瓶颈 | diversity metrics + adaptive evolution | GEM 更关注文本数据源与 pipeline |
| Qwen-AgentWorld | 学习环境动态模拟器 | language world model | GEM 学工具使用行为，不学 next observation |
| APIGEN-MT | 多轮 API 调用数据合成 | blueprint / validation | GEM 的数据源是通用文本 |
| Simia | 用模型模拟环境响应 | reasoning simulator | GEM 不主要做 turn-by-turn environment simulation |

## 这篇论文推进了什么

它把数据源从“已有工具环境或 benchmark”扩展到“普通文本语料”，说明 agent 训练可以吸收人类以文字形式保存的隐式流程经验。
