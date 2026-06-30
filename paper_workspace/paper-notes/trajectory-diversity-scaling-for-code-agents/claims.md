# 核心主张

## 主张 1：轨迹多样性比单纯数量更能提高 code agent 能力

**主张**：[论文原文] 在固定预算下，提高 trajectory diversity 比增加同质轨迹更有效。

**证据**：
- TDScaling 500 samples：Qwen3-Coder-30B BFCL 29.41 -> 36.66。
- TDScaling 5000 samples：BFCL 达到 40.44，继续提升。
- baseline 存在 quantity scaling 早期瓶颈。

**解释**：多样性带来新的工具组合、推理模式和动作复杂度，样本数量只有在分布足够丰富时才继续有效。

**限制**：实验主要在 MCP/code-agent 场景，其他 agent 类型需要验证。

**可信度**：高

## 主张 2：Business Cluster sampling 能更好保留真实服务逻辑

**主张**：[论文原文] 把 MCP server 当作 Business Cluster，比 flatten API endpoint 更适合生成 coherent trajectories。

**证据**：
- 从 30,000 个 MCP tool definitions 选择 6,944 个 high-quality clusters。
- tool-use benchmark 大幅提升。

**解释**：真实服务的工具不是独立函数，而是共享对象、状态和业务流程。

**限制**：论文没有单独量化 Business Cluster 相对随机工具采样的全部贡献，主要通过整体和消融支持。

**可信度**：中-高

## 主张 3：Code Tool 可以缓解 tool tuning 对 coding 能力的负迁移

**主张**：[论文原文] sandboxed Code Tool 能保持和增强 code model 的程序化推理。

**证据**：
- TDScaling coding overall：30.99 -> 34.99。
- 去掉 Code Tool 后 BFCL/TAU 可更高，但 BIRD 从 43.83 降到 41.58，整体平均 38.79 -> 37.48。

**解释**：Code Tool 让模型在工具轨迹中继续写代码处理复杂逻辑，避免只学习 API 调用格式。

**限制**：Code Tool 可能降低部分 general tool-use 指标，存在 trade-off。

**可信度**：高

## 主张 4：多样性指标能解释性能提升

**主张**：[论文原文] TDScaling 数据具有更高 domain entropy、reasoning mode entropy 和 CAC。

**证据**：
- $H_{\mathrm{mode}}$: 8.97 vs 5.42。
- $H_{\mathrm{dom}}$: 4.25 vs 2.15。
- CAC mean: 20.9 vs 11.3。

**解释**：指标显示 TDScaling 不只是生成更多数据，而是显著拓宽数据分布。

**限制**：这些指标是代理指标，不能完全证明每条轨迹都高质量。

**可信度**：中-高
