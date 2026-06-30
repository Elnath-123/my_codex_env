# 实验

## 数据集或环境

- 30,000 个 MCP-compliant tool definitions。
- 6,944 个 Business Clusters。
- 训练数据规模：500 samples 和 5,000 samples。
- BFCL Augmented Multi-Turn。
- tau2-Bench Airline/Retail/Telecom。
- RebenchT、CodeCI、BIRD。

## 基线方法

- Qwen3-Coder-30B-A3B-Instruct。
- Qwen3-Coder-480B-A35B-Instruct。
- APIGen-MT、Simia 等工具数据方法。
- 去掉 Code Tool 等消融设置。

## 评价指标

- BFCL multi-turn accuracy。
- tau2 pass rate。
- coding benchmark score。
- Average score。
- 数据指标：$H_{\mathrm{dom}}$、$H_{\mathrm{mode}}$、CAC。

## 主结果

| 模型 | BFCL | TAU-AIR | TAU-RET | TAU-TEL | Average |
|---|---:|---:|---:|---:|---:|
| Qwen3-Coder-30B | 29.41 | 36.50 | 58.55 | 41.45 | 41.48 |
| TDScaling 500 | 36.66 | 40.00 | 63.38 | 55.92 | 48.99 |
| TDScaling 5000 | 40.44 | 44.00 | 64.69 | 60.75 | 52.47 |

Coding tasks：

| 模型 | Overall |
|---|---:|
| Qwen3-Coder-30B | 30.99 |
| TDScaling | 34.99 |

## 消融实验

| 设置 | BFCL | TAU | Coding 关键变化 | Average |
|---|---:|---:|---|---:|
| Full | 36.66 | 56.10 | BIRD 43.83 | 38.79 |
| w/o Code Tool | 37.56 | 56.70 | BIRD 41.58 | 37.48 |

解释：去掉 Code Tool 后 general tool-use 略好，但 coding 能力下降，full model 是更稳的整体 trade-off。

## Scaling 与敏感性分析

TDScaling 500 samples 已有显著收益，5,000 samples 继续提高到 40.44 BFCL。论文把这解释为 diversity 足够后，增加数量才会转化成真实能力提升；否则 quantity scaling 会早期瓶颈。

## 证据实际支持了什么

实验支持：主动优化轨迹多样性可以提高样本效率，并且在 code agent 上能同时提升 tool-use 和 coding benchmark。

## 缺失或薄弱的证据

- diversity metrics 与最终能力之间仍是相关性证据；
- 多 agent 合成成本高，工业可扩展性需要更多成本报告；
- MCP 场景外的泛化未充分验证；
- 真实可执行环境约束弱于 EnvFactory 这类 environment synthesis 工作。
