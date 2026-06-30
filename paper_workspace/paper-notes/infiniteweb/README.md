# InfiniteWeb 阅读笔记

> **论文**：INFINITEWEB: Scalable Web Environment Synthesis for GUI Agent Training  
> **作者**：Ziyun Zhang, Zezhou Wang, Xiaoyi Zhang, Zongyu Guo, Jiahao Li, Bin Li, Yan Lu  
> **机构**：Peking University, Nanjing University, Microsoft Research Asia  
> **发表**：arXiv 2026  
> **论文文件**：[paper.pdf](paper.pdf)  
> **阅读时长**：约 25 分钟  
> **难度**：4/5，需要了解 GUI agents、web code generation、TDD、RL dense reward  
> **前置知识**：OSWorld、Mind2Web、UI-TARS、GRPO、frontend/backend web architecture

## TL;DR

InfiniteWeb 把 web 环境本身自动合成出来，用来训练 GUI agents。它不是只合成网页截图或任务轨迹，而是生成完整 functional websites、tasks 和 evaluators。核心方法是 unified specification 保证多页面一致性，task-centric TDD 保证任务相关功能正确，design image 保证视觉多样性，instrumented evaluator 提供 dense reward。训练 UI-TARS-1.5-7B 后，OSWorld 从 24.5% 提升到 31.4%。

## 论文概述

**问题**：GUI agent 需要大量可交互环境训练，但 MiniWoB、WebArena、OSWorld 等环境规模小、人工构建、缺少多样性。

**方案**：提出 InfiniteWeb，自动生成多页面 functional websites、任务和自动 evaluator，作为 GUI agent RL 训练环境。

**主要内容**：

1. 输入 website seed 和 design image；
2. 生成 tasks、data models、interfaces；
3. 用 task-centric test-driven development 生成可靠 backend；
4. 用 design-guided frontend 生成视觉多样页面；
5. 生成 task-specific evaluators，支持 dense reward；
6. 用合成 web environments 训练 UI-TARS，并在 OSWorld/Online-Mind2Web 上验证迁移。

## 背景与动机

GUI agents 要真正自动化用户任务，必须能看截图、理解 UI、点击、输入、跨页面操作。问题是训练环境少：

- benchmark 手工构建，规模只有几十到几百应用；
- 合成任务或轨迹仍依赖固定环境；
- 环境太少会让 agent 过拟合具体应用，而不是学习通用 GUI 技能。

自然问题是：能否直接自动生成 GUI/web 训练环境？

难点有三个：

- **consistency**：真实网站有多页面共享数据、接口和视觉风格，单页独立生成容易不兼容；
- **correctness**：功能 bug 会产生错误 reward，破坏 RL；
- **diversity**：LLM 容易生成同质任务和同质视觉风格。

## 核心方法

### 整体 Pipeline

InfiniteWeb 输入：

- website seed，例如 “online bookstore”；
- design image，来自真实网页截图或 Common Crawl。

输出：

- functional website；
- tasks；
- automatic evaluators。

四个阶段：

```text
Website seed + design image
  -> Unified Specification
  -> Task-Centric Backend
  -> Design-Guided Frontend
  -> Automatic Evaluator Generation
```

backend 和 frontend 可并行生成。

### Unified Specification Stage

核心思想是：everything should be derived from tasks。

先根据 website seed 生成 realistic user tasks。例如：

- booking site：预订酒店、筛选地点；
- e-commerce site：查找商品、加入购物车、结账；
- event site：创建活动、浏览场地。

再从任务反推出统一规格：

- **data models**：Product、Cart、Order、Venue、Event 等；
- **page architecture**：homepage、search page、detail page、cart、checkout；
- **programming interfaces**：searchProducts、addToCart、checkout 等。

所有页面共享同一套 interfaces，避免跨页面数据格式和函数签名不一致。

接口还会区分：

- system-managed parameters：userId、sessionId 等内部管理；
- user-provided parameters：productId、quantity 等由 UI/agent 操作提供。

### Task-Centric Backend

InfiniteWeb 不追求完整网站所有功能都正确，而是追求 task-centric correctness。原因是 RL 训练只会在任务诱导的子空间中交互，任务外功能不影响训练信号。

#### Data Preparation

生成与任务一致的数据。例如任务要求“找 50 美元以下商品”，catalog 中必须有符合条件的商品。

#### Task-Centric Test-Driven Development

TCTDD 流程：

1. 根据任务和数据生成 test cases；
2. 同时生成 backend implementation；
3. 跑测试；
4. 失败时把 expected/actual 和相关代码交给 LLM 修复；
5. 迭代直到任务相关测试通过或达到最大次数。

这个设计把 LLM code generation 从“凭感觉可运行”变成“被任务测试约束”。

### Design-Guided Frontend

为了提升视觉多样性，InfiniteWeb 使用 reference design images。

步骤：

1. VLM 从 design image 提取 color system、typography、spacing、component style；
2. 根据 unified specification 设计每个页面的功能块、路由和响应式布局；
3. 生成共享 header/footer/CSS variables；
4. 生成页面 HTML/CSS/JS；
5. 用 `localStorage` 保存数据，实现无 backend server 的跨页面状态持久。

这里的关键是视觉风格不是随机 prompt，而是从真实网页设计图中提取。

### Automatic Evaluator Generation

GUI agent RL 需要知道任务完成程度。InfiniteWeb 自动生成 JavaScript evaluator function。

evaluator 使用两类变量：

- **existing variables**：网站自然存储的状态，例如 cart contents；
- **instrumentation variables**：系统额外插入的 checkpoint，例如 search submitted、product viewed、item added、checkout completed。

这样 evaluator 可以给 partial completion score，而不是只有 binary success/failure。

这就是 dense reward 的来源。

## 实验分析

### Website Functional Correctness

作者在 WebGen-Bench 上比较：

- Bolt.diy；
- Claude-Code；
- Codex；
- InfiniteWeb。

结果 InfiniteWeb overall 85.6，高于 Codex 81.2、Claude-Code 74.3、Bolt.diy 67.0。

在 functional testing 和 design validation 上优势明显，说明 unified spec + TCTDD 对多页面真实网站有效。

### Visual Quality

用 GPT-5 做 LLM-as-Judge，对 200 个生成网站和 reference design image 做 pairwise comparison。

InfiniteWeb 对比 baselines 的 win rate 为 69%-85%。人工评估与自动评估有 91% agreement。

这支持 design-guided frontend 的视觉多样性和质量。

### GUI Agent Training

作者生成 600 个 tasks，覆盖 e-commerce、social media、booking 等网站类别，用 GRPO 训练 UI-TARS-1.5-7B。

评估：

- Online-Mind2Web：in-domain web generalization；
- OSWorld-Verified：out-of-domain desktop transfer。

结果：

- OSWorld under 15 steps：24.5% -> 31.4%，提升 6.9；
- Online-Mind2Web 提升 5.7；
- OSWorld 多数应用类别都有提升。

这说明合成 web environments 训练出的 GUI 操作能力能迁移到桌面应用。

### Generated Environment Quality

InfiniteWeb 上 UI-TARS-1.5-7B 得分 7.4，Agent S2 得分 14.1；OSWorld 上分别 24.5 和 27.3。

作者认为 InfiniteWeb 更难，而且更能区分 agent 能力：两个 agent 的差距在 InfiniteWeb 是 6.7，而 OSWorld 是 2.8。

### Ablation

#### TCTDD

去掉 TCTDD，WebGen-Bench overall 下降 5.0。这说明测试驱动修复确实提升 task-relevant correctness。

#### Backbone Model

GPT-5 换成 GPT-4.1，分数从 85.6 降到 77.4，但仍有竞争力。pipeline 本身比单纯强模型更重要。

#### Dense Reward

在 4000 tasks、每 task 4 trajectories 的 GRPO 设置中：

- binary reward 可用于学习的 discriminative tasks：174；
- dense reward：767；
- 提升 4.4 倍。

这说明 instrumentation evaluator 能显著增加有效训练信号。

### Cost

平均生成一个网站：

- input tokens 约 0.36M；
- output tokens 约 0.34M；
- GPT-5 batch pricing 估算约 $1.93；
- median generation time 约 20 分钟。

网站可并行生成，因此吞吐取决于 API 速率和预算。

## 深度理解问答

### Q1：InfiniteWeb 为什么不是普通 website generation？

普通 website generation 看重页面能否展示；InfiniteWeb 看重网站能否作为 agent training environment：任务可执行、状态一致、evaluator 可验证、reward 可用于 RL。

### Q2：task-centric correctness 会不会太窄？

会，但这是有意取舍。训练环境不需要每个按钮都完美，只要任务轨迹涉及的功能可靠，就能提供稳定训练信号。这个思路和 software testing 中按需求验证类似。

### Q3：为什么 dense reward 对 GUI RL 特别重要？

GUI 任务往往长、多步、容易中途失败。binary success 太稀疏，大量轨迹都得 0，GRPO 学不到差异。instrumentation checkpoint 能告诉模型“搜索做对了、商品看了、购物车加了，但 checkout 错了”。

### Q4：它和 Agent-World 的关系是什么？

二者都把 environment synthesis 用于 agent training，但 domain 不同。Agent-World 面向 MCP/real tool ecosystem，InfiniteWeb 面向 GUI/web environments。二者共同趋势是：合成的不只是任务，而是完整可交互、可验证训练底座。

## 总结

### 价值

- 将 GUI agent training 的瓶颈从 task/trajectory scarcity 推到 environment synthesis；
- 生成完整 website + task + evaluator；
- 用 TCTDD 提高功能正确性；
- 用 instrumentation dense reward 改善 RL 数据效率；
- 证明 synthetic web environments 可迁移到 OSWorld。

### 局限

- 当前主要是单网站任务，不覆盖跨网站任务；
- mobile evaluation 还不充分；
- 生成成本不低；
- web 环境和真实桌面 app 仍存在分布差异；
- evaluator 自动生成仍可能出错，需要人工/自动质量检查。

### 适用场景

InfiniteWeb 是 Web/GUI environment synthesis 的代表。它适合放在 Agent-World related work 的扩展路线中：从 tool API/MCP 环境扩展到视觉 GUI 环境，并把可验证 evaluator 和 dense reward 纳入合成流程。
