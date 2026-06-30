# 相关工作

## 问题脉络

TDScaling 属于 tool-use/code-agent synthetic data scaling。它关注的不是如何构造可执行环境，而是在已有 MCP 工具生态下如何选择和生成高价值轨迹。

## 最接近的论文

| 论文 | 问题 | 方法 | 差异 |
|---|---|---|---|
| GEM | 从文本合成工具轨迹 | text-to-trajectory | TDScaling 更关注多样性指标和主动演化 |
| EnvFactory | 自动生成可执行工具环境 | EnvGen + ToolGraph | TDScaling 不主打环境执行，而主打轨迹覆盖 |
| Qwen-AgentWorld | 学习环境下一观测 | language world model | TDScaling 训练 code/tool-use policy |
| APIGen-MT | 多轮 API 数据合成 | blueprint + validation | TDScaling 引入 Business Cluster 和 diversity steering |
| Simia | 用 reasoning model 模拟环境 | simulation | TDScaling 更强调数据结构和 Code Tool regularization |

## 这篇论文推进了什么

它把 synthetic trajectory scaling 的目标从“多”改成“覆盖有效解空间”，并给出可操作的指标和生成闭环。这对后续文献管理很有用：看到一篇新数据合成论文时，可以问它是否只增加数量，还是也控制 domain/mode/complexity。
