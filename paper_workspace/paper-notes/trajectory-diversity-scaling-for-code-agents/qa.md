# 问答

## 2026-06-27 - TDScaling 和 GEM 都是 trajectory scaling 吗？

**问题**：两者都生成工具轨迹，它们的核心差异是什么？

**回答**：是的，两者都更接近 trajectory scaling。GEM 的核心是从文本语料抽取隐式流程；TDScaling 的核心是控制轨迹分布的多样性和复杂度。可以粗略理解为：GEM 解决“数据从哪里来”，TDScaling 解决“数据怎样不重复、不塌缩”。

**来源**：
- [论文原文]
- [推断]

**是否需要更新主笔记**：否

## 2026-06-27 - 为什么去掉 Code Tool 后 BFCL 更高，但整体更差？

**问题**：如果 w/o Code Tool 在 BFCL/TAU 更好，为什么论文还保留 Code Tool？

**回答**：因为目标是 code agent，不是纯 function calling。去掉 Code Tool 会缩小动作空间，使部分工具调用 benchmark 更直接，但会削弱程序化推理和代码任务表现。Full model 在 general tool-use 和 coding proficiency 之间更平衡。

**来源**：
- [论文原文]

**是否需要更新主笔记**：否

## 2026-06-27 - CAC 比 tool call 数好在哪里？

**问题**：为什么不用工具调用次数衡量复杂度？

**回答**：tool call 数只衡量长度，不衡量选择难度、参数结构、跨域依赖和计算负载。CAC 试图把这些因素纳入复杂度，因此更能描述 agentic trajectory 的认知负担。

**来源**：
- [论文原文]
- [背景知识]

**是否需要更新主笔记**：否
