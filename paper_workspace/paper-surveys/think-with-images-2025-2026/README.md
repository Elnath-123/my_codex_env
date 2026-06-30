# Think With Images 调研：2025-05 到 2026-06-27

## 一句话定义

Think-with-images 指的是把图像、局部视觉证据、图像变换、草图、生成图、或连续视觉 latent 放进推理轨迹本身，而不是只在开头把图片编码一次、之后全靠文本 CoT 推理。

## 范围与检索口径

本调研覆盖 2025-05-01 到 2026-06-27 之间的通用 AI / 多模态推理论文，重点是：视觉工具调用、视觉搜索/重访、程序化视觉操作、图像生成式中间思维、visual-interleaved CoT、latent visual reasoning、以及 search/web browsing 与视觉证据结合的 multimodal agent。过于垂直的医学、金融、法律论文不纳入主线；机器人、自动驾驶、分子、纯 UI/可视化系统等只在概念上有贡献时作为边缘相关记录。

检索来源包括 arXiv 元数据检索、论文项目页、`Awesome-Think-With-Images` curated list、以及与 visual tool-use / multimodal browsing / latent visual reasoning 相关的网页检索。主清单见 `papers.yaml`。

## 为什么这个方向重要

传统 LVLM/MLLM 的隐含范式是“先看一次，再用文字想”。这在粗粒度 VQA 上足够，但在以下任务会失败：小目标、复杂图表、几何/空间关系、地图路线、OCR 噪声、需要裁剪/放大/旋转/画辅助线的数学题、多页网页中的图文证据整合。Think-with-images 的核心意义，是把视觉从静态输入变成可被查询、改写、验证和复用的工作记忆。

这个方向在 2025 年 5 月突然爆发，和 OpenAI o3/o4-mini 公开强调“模型可以把图片纳入推理过程”有关。随后开源社区快速把这个能力拆成可训练的组件：哪里看、看多细、何时调用工具、如何把局部证据写回推理、如何生成或内化视觉中间态、如何验证中间态是否真实有用。

## 脉络总览

2025-05 的第一波工作基本围绕 RL + visual tool use：OpenThinkIMG、DeepEyes、GRIT、VTool-R1、Point-RFT、Chain-of-Focus、Active-o3、VisualToolAgent 等都在尝试让模型主动裁剪、缩放、指点、选工具、或在推理中重访图像。它们的共同假设是：视觉错误不是靠更长文本 CoT 修好的，而是要重新获取或变换视觉证据。

2025 下半年路线开始分化。一条线往 agent 走：WebWatcher、MM-BrowseComp、MMSearch-Plus、AgentVista 把网页搜索、浏览、图像/图表/地图证据和长程任务结合起来。另一条线往 unified multimodal model 走：Thinking with Generated Images、Visual Planning、MathCanvas、MIRA、MentisOculi、UniT 等研究模型能否生成草图、路径图、布局图、结构图作为推理中间态。第三条线往评估走：ViC-Bench、TreeBench、TIR-Bench、ViEBench 开始追问“模型的视觉中间步骤是否真的支撑答案”。

2025-09 以后出现 latent visual reasoning：Latent Visual Reasoning、Monet、ILVR、LanteRn、DLR、Pearl、HyLaR 等试图把显式图像/工具调用压缩成连续 latent visual states。它的动机很清楚：显式图像生成和工具调用太慢、太贵、轨迹太长；如果模型能在 latent 空间里“看”和“想”，推理会更便宜。但 2026 年的诊断论文也指出，这些 latent token 有时可能只是改变模型分布或提供训练正则，并不一定承载可解释视觉证据。

2026 年上半年，方向进入“可靠性、效率、归因”阶段。Reliable Thinking with Images、DRIM、See It Say It Sorted、VisualNeedle、Do Multimodal Agents Really Benefit from Tool Use、Thinking Without Images、Visual-OPSD、What's Holding Back Latent Visual Reasoning 等工作共同说明：会产生视觉轨迹不等于会用视觉轨迹；最终准确率提升也不等于工具/latent/生成图真的提供了答案关键证据。

## 技术路线

| 路线 | 核心想法 | 代表论文 | 优势 | 局限 |
|---|---|---|---|---|
| 主动视觉搜索与重访 | 让模型在推理中决定裁剪、缩放、指点、重看局部区域 | OpenThinkIMG, DeepEyes, GRIT, VTool-R1, Chain-of-Focus, Point-RFT, Active-o3, V-Thinker | 对小目标、细节、空间关系和证据定位最直接 | 工具调用慢；reward 容易奖励“看起来像推理”的轨迹；中间 crop 可能与答案无关 |
| 视觉工具/程序化操作 | 用代码、图像处理、检测、OCR、深度/分割等外部工具构造可检查证据 | Visual Agentic RFT, PyVision, MathCoder-VL, VisualToolBench, VTC-Bench, IAPO | 可解释、可复现，适合工程/图表/几何 | 依赖工具库，工具组合错误会传播；通用性受工具覆盖限制 |
| Search + visual deep research | 在网页/文档/图像/地图中迭代搜索，跨页面汇总视觉证据 | WebWatcher, MM-BrowseComp, MMSearch-Plus, AgentVista, XSkill | 把 TWI 从单图 VQA 推到真实信息获取任务 | 环境长、噪声大、验证难；benchmark 容易被文本线索捷径污染 |
| 生成式 visual thought | 模型生成草图、布局图、路径图、结构图、编辑图作为中间思维 | Visual Planning, Thinking with Generated Images, MathCanvas, MIRA, Gen-VCoT, Optical Reasoning, IV-CoT | 最接近“用图像思考”的直觉；能表达空间结构和动态变化 | 图像生成成本高；生成图可能幻觉；模型可能忽略生成图内容 |
| Interleaved text-visual CoT | 在文本推理步骤之间插入 visual tokens、visual states 或 visual feedback | ViC-Bench, Zebra-CoT, Uni-CoT, TVI-CoT, NV-CoT, InterSketch | 保留逐步推理结构，又能定期回到视觉证据 | 插入位置、粒度和监督信号尚不稳定；长上下文成本高 |
| Latent visual reasoning | 不显式生成图或调用工具，而是在连续 latent 空间中传播视觉中间态 | LVR, Monet, ILVR, LanteRn, DLR, Pearl, HyLaR, UniVLR, DeepLatent | 速度和成本潜力最大，可能内化视觉操作 | 2026 诊断显示 latent 是否承载证据仍有争议；可解释性弱 |
| 过程评估与可验证证据 | 不只看最终答案，而评估视觉证据、工具必要性、轨迹可靠性 | ViEBench, TIR-Bench, TreeBench, VisualNeedle, AgentVista, MentisOculi | 能揭露“答案对但视觉证据错”的失败模式 | 标注成本高；不同任务的过程真值难统一 |

## 时间线

- **2025-05**：爆发期。OpenThinkIMG 建框架，DeepEyes/GRIT/VTool-R1/Point-RFT/Chain-of-Focus/Active-o3 等用 RL 激励 visual tool use、active perception、grounded reasoning；Visual Planning 与 Thinking with Generated Images 把“生成视觉中间态”推上主线。
- **2025-06 到 2025-08**：路线扩张。VGR、MINT-CoT、PyVision、WebWatcher、SIFThinker、Thyme、Simple o3、MM-BrowseComp、MMSearch-Plus 把 TWI 推到程序化工具、web search、deep research、动态工具和 interleaved reasoning。
- **2025-09 到 2025-12**：模型形态分化。LVR、MathCanvas、VisualToolBench、MIRA、V-Thinker、TIR-Bench、Monet、ILVR、Self-Calling Agent、InSight-o3 出现，方向从“会看局部”走向“会生成/内化/评估视觉思维”。
- **2026-01 到 2026-03**：可靠性与过程验证。ViEBench、Reliable TWI、See It Say It Sorted、AgentVista、NV-CoT、dynamic visual thoughts、LanteRn 关注视觉证据是否忠实、轨迹是否可修正、视觉思维是否高效。
- **2026-04 到 2026-06-27**：latent 与诊断密集出现。DLR、Pearl、HyLaR、Visual Latents Know More、CoLVR、UniVLR、ATLAS、DeepLatent、Thinking Without Images、Do Agents Benefit from Tool Use、Gen-VCoT、Visual-OPSD、Latent Visual States、IV-CoT 等开始系统比较显式图像、工具调用、latent、蒸馏和无图像内化。

## 关键论文

**如果只读 12 篇**：OpenThinkIMG, DeepEyes, GRIT, VTool-R1, Thinking with Generated Images, WebWatcher, TIR-Bench, AgentVista, Latent Visual Reasoning, Monet, Reliable Thinking with Images, Do Multimodal Agents Really Benefit from Tool Use。

**理解方法生态**：OpenThinkIMG 给出视觉工具 RL 框架；VTool-R1 和 VisualToolAgent 代表 tool-use RL；PyVision 代表动态程序化工具；WebWatcher 和 MMSearch-Plus 代表 visual search + web browsing；Thinking with Generated Images/MathCanvas/MIRA 代表生成式 visual thought；LVR/Monet/ILVR/LanteRn/DeepLatent 代表 latent 内化路线。

**理解争议**：ViEBench、TreeBench、VisualNeedle、Reliable TWI、Do Agents Benefit、What's Holding Back、Thinking Without Images、Visual-OPSD 都在提醒：TWI 的核心不是“轨迹更花哨”，而是视觉中间态是否提供答案关键证据、是否能被模型读取、是否比文本 CoT 或工具-free baseline 更有效。

## 主要争议

1. **中间图像是真推理还是可视化副产物**：生成草图或 latent token 后，模型是否真的看了它？MentisOculi、Visual-OPSD、What's Holding Back、Do Agents Benefit 都给出负面或谨慎证据。
2. **RL 奖励是否学到正确视觉行为**：如果 reward 只看最终答案，模型可能学会模板化地 crop/zoom/point，却没有让工具输出成为因果证据。
3. **显式工具 vs latent 内化**：工具可解释但慢，latent 快但不可解释；2026 年主战场就是在两者之间找可验证的折中。
4. **单图 benchmark 可能过于乐观**：真实任务往往是网页、地图、多图、多轮、噪声 OCR、图表与文本混合；AgentVista、MMSearch-Plus、VisualNeedle 试图压掉文本捷径。
5. **视觉思维的粒度问题**：像素图、crop、mask、box、coordinate、sketch、latent token、DCT coefficients 都可以是 visual thought，但哪种粒度对哪种任务最合适还没有统一答案。

## Insight 与意义

这个方向真正的 insight 是：多模态推理的瓶颈不只是模型“看不懂图”，而是推理过程中缺少可操作的视觉状态。文本 CoT 把视觉压缩成语言，会丢掉位置、形状、尺度、数量、拓扑和细节；而 TWI 把这些信息作为可反复访问的外部或内部工作记忆。

第二个 insight 是：视觉推理正在 agent 化。早期 VQA 像一次性分类，TWI 更像一个实验流程：提出假设、决定看哪里、变换图像、调用工具、拿证据、修正假设。WebWatcher、AgentVista、MMSearch-Plus 把这种流程进一步连接到 search/browsing，说明未来多模态 deep research 不是“读网页文字”，而是跨图像、表格、地图、网页截图、文档截图共同取证。

第三个 insight 是：2026 年的研究重心已经从能力展示转向因果验证。一个模型会画图、会裁图、会输出视觉 token，并不自动意味着它利用了这些视觉中间态。未来好的论文大概率要提供过程级反事实实验：删除/替换/污染中间图像会怎样？工具输出是否被答案引用？latent token 是否携带可恢复的视觉信息？同等算力下是否超过 tool-free 或 text-only baseline？

这个方向的意义在于，它可能是 MLLM 从“多模态聊天模型”走向“视觉问题求解器”和“多模态 agent”的关键桥。对于复杂图表、屏幕操作、地图、设计图、几何、网页调查、科学可视化等任务，答案不在单个图片 embedding 里，而在多步视觉取证和状态变换过程中。

## 未解决问题

- 如何定义 visual thought 的因果有效性，而不是只看最终准确率？
- 如何让 RL reward 同时奖励答案、工具必要性、证据忠实性和成本？
- 显式工具调用、生成图像、latent visual state、程序化代码之间能否共享统一接口？
- TWI 是否需要专门架构，还是能通过 on-policy distillation 内化进普通 MLLM？
- 对 web/search 场景，如何避免文本检索捷径，让模型必须使用视觉证据？
- 如何建立覆盖多图、多页、动态交互、噪声环境的可复现 benchmark？

## 推荐阅读顺序

1. 先读 `Thinking with Images for Multimodal Reasoning` survey 建立三阶段地图。
2. 再读 OpenThinkIMG、DeepEyes、VTool-R1、Point-RFT，理解 2025-05 的 RL + visual tool use 爆发。
3. 接着读 Thinking with Generated Images、Visual Planning、MathCanvas/MIRA，理解生成式 visual thought。
4. 然后读 WebWatcher、MMSearch-Plus、AgentVista，理解 search/web 场景为什么是下一步。
5. 再读 Latent Visual Reasoning、Monet、ILVR、LanteRn、DeepLatent，理解 latent 内化路线。
6. 最后读 Reliable TWI、ViEBench、Do Agents Benefit、What's Holding Back、Thinking Without Images、Visual-OPSD，形成对方向局限的判断。

## 主要来源

- Awesome-Think-With-Images: https://github.com/zhaochen0110/Awesome_Think_With_Images
- Survey: https://arxiv.org/abs/2506.23918
- OpenAI o3/o4-mini 发布说明: https://openai.com/index/introducing-o3-and-o4-mini/
- arXiv 检索关键词：`think with images`, `visual chain-of-thought`, `visual tool`, `visual latent reasoning`, `interleaved visual reasoning`, `multimodal browsing agent`, `agentic thinking-with-images`
