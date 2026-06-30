# 实验

## 数据集或环境

- 85 个 verified MCP environments。
- 842 个工具。
- 7 个 domain：commerce、finance、travel、office、lifestyle、research、utilities。
- 1,622 条 SFT 轨迹，953 条 RL 轨迹。
- 平均每个对话 4.82 轮，每轮 3.29 个步骤。

## 基线方法

- Qwen3-1.7B、Qwen3-4B、Qwen3-8B base。
- AWM、EnvScaler 等 concurrent tool-use trajectory/environment synthesis 方法。
- EnvFactory SFT-only 与 full SFT+RL。

## 评价指标

- BFCL v3 multi-turn accuracy。
- tau2-Bench Airline/Retail。
- VitaBench。
- MCP-Atlas pass rate 与 mean coverage。
- Overall average。

## 主结果

| 模型 | Base | SFT | Full |
|---|---:|---:|---:|
| Qwen3-1.7B overall | 未完全统一列出 | 18.60 | 19.74 |
| Qwen3-4B overall | 24.09 | 27.29 | 30.77 |
| Qwen3-8B overall | 29.23 | 30.82 | 33.40 |

关键局部结果：

- Qwen3-4B BFCL multi-turn：33.50 -> 48.50。
- Qwen3-8B BFCL multi-turn：46.50 -> 49.00。
- Qwen3-8B MCP-Atlas pass rate：5.15 -> 13.75。
- Qwen3-8B MCP-Atlas mean coverage：22.86 -> 25.98。
- Qwen3-4B VitaBench：7.67 -> 16.00。

## 消融实验

- **Direct RL**：能提升部分指标，例如 Qwen3-4B BFCL 33.50 -> 41.38，但整体不如 SFT+RL 稳定。
- **Refinement**：精炼 query/trajectory 后，Miss-Func、Miss-Param 等模糊意图场景更好。
- **Reward weighting**：$\alpha=0.5$ 最好，说明轨迹奖励和状态奖励都不能单独承担完整信号。

## Scaling 与敏感性分析

环境数量从 50 到 75 到 85 增加时，BFCL-v3 multi-turn 表现持续上升，但边际收益递减。这说明新增环境带来新 schema 和状态转移，但后期可能出现业务结构重叠。

## 证据实际支持了什么

实验支持：自动生成的可执行环境和拓扑感知轨迹可以高效改善多轮工具使用能力，且 SFT+RL 比只靠 SFT 更强。

## 缺失或薄弱的证据

- 合成环境与真实生产 API 的行为差距没有系统量化。
- MCP-Atlas 只使用子集。
- 对生成环境失败率、测试覆盖率和人工验收质量的细节还可以更充分。
- 长期 RL 中是否会 overfit 合成环境分布仍不清楚。
