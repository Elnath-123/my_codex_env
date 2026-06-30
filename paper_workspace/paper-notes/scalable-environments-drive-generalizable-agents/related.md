# 相关工作

## 问题脉络

这篇论文是环境扩展方向的概念地基。它不解决某个具体 benchmark，而是回答：当一篇论文说自己在 scaling environments 时，它到底扩展了什么？

## 最接近的论文

| 论文 | 问题 | 方法 | 差异 |
|---|---|---|---|
| EnvFactory | 自动构造可执行工具环境 | EnvGen + ToolGraph | 是 taxonomy 中 environment scaling 的实例 |
| Qwen-AgentWorld | 学语言环境模拟器 | LWM CPT/SFT/RL | 更接近 generative world model 路线 |
| GEM | 从文本合成工具轨迹 | text-to-trajectory | 更接近 trajectory scaling |
| TDScaling | 提高轨迹多样性 | diversity-guided synthesis | 更接近 trajectory scaling，但利用 MCP cluster 结构 |
| EnvScaler / AutoEnv / Web World Models | 构造或模拟环境分布 | programmatic / learned generation | 是论文讨论的 environment scaling 代表方向 |

## 这篇论文推进了什么

它提供一套判断标准：看主要交付物是什么，规则集是否改变，agent 是否能感知到动作接口、转移、观测或反馈的变化。这对后续做文献管理很有用，可以避免把所有“多数据”都粗糙标成 environment scaling。
