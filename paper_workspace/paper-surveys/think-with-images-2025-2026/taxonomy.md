# 技术路线

## 主动视觉搜索与重访

**核心假设**：
复杂视觉推理失败的根源不是语言推理不够长，而是模型没有在推理过程中重新获取答案关键的局部视觉证据。

**典型方法**：
让模型学习 crop、zoom、point、focus、select region、revisit image，或在长 CoT 中把视觉证据重新注入上下文。训练上通常使用 SFT + RL/RFT/GRPO，reward 多来自最终答案、grounding 质量、工具调用格式或步骤级反馈。

**代表论文**：
OpenThinkIMG, DeepEyes, GRIT, VTool-R1, Point-RFT, Chain-of-Focus, Active-o3, VGR, InSight-o3, V-Thinker, Self-Calling Agent, Self-Prophetic Decoding。

**优势**：
对小目标、密集场景、地图、图表、OCR、空间关系最直接；中间区域可以被人检查。

**失败模式**：
模型可能学会形式化 crop/zoom 但不真正使用工具结果；多步视觉轨迹会带来延迟和错误传播；如果 reward 只看最终答案，工具必要性不可保证。

**适用场景**：
单图细粒度推理、多图 grounding、屏幕/地图/文档截图、需要定位证据的 VQA。

## 视觉工具/程序化操作

**核心假设**：
很多视觉推理任务本质上需要可执行操作：裁剪、OCR、检测、分割、深度估计、图像增强、坐标计算、代码绘图、浏览器/文件工具。

**典型方法**：
MLLM 作为 planner 选择工具、生成代码、执行视觉程序，再把结果写回推理轨迹。新趋势是动态生成工具、学习工具选择策略、对工具调用做 attribution-aware reward。

**代表论文**：
Visual Agentic RFT, VisualToolAgent, PyVision, MathCoder-VL, VisualToolBench, VTC-Bench, IAPO, Thyme。

**优势**：
可解释、可复现、可和真实软件栈结合；比纯生成图像更容易调试。

**失败模式**：
工具库覆盖限制强；工具错误会污染后续推理；程序化轨迹长且慢；工具调用与答案之间的因果关系常常缺乏验证。

**适用场景**：
图表/工程图/数学图形、OCR 与视觉变换、需要精确计算或可执行验证的任务。

## Search + visual deep research

**核心假设**：
真实信息任务不是单张图片推理，而是需要在网页、文档、图片、图表、地图、截图之间检索、交叉验证和汇总证据。

**典型方法**：
agent 迭代执行 search/browse/open/extract/visual inspect，多跳检索中携带视觉线索，或在 benchmark 中要求 provenance-aware 视觉证据。

**代表论文**：
WebWatcher, MM-BrowseComp, MMSearch-Plus, AgentVista, XSkill, EgoBench。

**优势**：
更贴近 deep research、网页调查、实际办公/学习场景；能检验视觉证据与文本证据的结合。

**失败模式**：
评测噪声大，页面状态与搜索结果不稳定；文本捷径容易污染 benchmark；轨迹长导致复现难。

**适用场景**：
网页多模态问答、图表/图片证据检索、地图/交通/说明书/产品页面综合分析。

## 生成式 visual thought

**核心假设**：
人类在解几何、路线、空间关系时会画草图或想象中间图；模型也应能生成草图、结构图、路径图、编辑图、RGB 中间态来承载推理。

**典型方法**：
统一多模态模型或外部生成/编辑模型在推理过程中生成 visual thought；训练上可用 SFT、RL、步骤级验证、视觉重建或偏好优化。

**代表论文**：
Visual Planning, Thinking with Generated Images, MathCanvas, MIRA, MindOmni, GoT-R1, ETCHR, InterSketch, Optical Reasoning, Gen-VCoT, IV-CoT。

**优势**：
能表达文本很难压缩的空间、拓扑、布局和形状关系；中间图对人类直观。

**失败模式**：
生成图可能幻觉；模型可能生成但不读取；多步 diffusion/生成成本高；中间图真值难标注。

**适用场景**：
几何数学、路径规划、结构化图像生成、图像编辑、需要显式视觉构造的任务。

## Interleaved text-visual CoT

**核心假设**：
文本推理和视觉证据应交替出现，而不是图像只在第一步编码一次。

**典型方法**：
在 CoT 中插入 visual tokens、region states、numerical visual actions、visual feedback 或 video frames；研究插入位置、粒度、时机和表示形式。

**代表论文**：
ViC-Bench, MINT-CoT, Zebra-CoT, Uni-CoT, Simple o3, NV-CoT, Dynamic and Precise Visual Thoughts, TVI-CoT, SpecFlow。

**优势**：
保留语言推理结构，同时让模型阶段性回到视觉证据；比完全图像推理更容易训练。

**失败模式**：
视觉信息插入过多会拖慢推理；插入过少或位置固定会无效；视觉表示可能被语言链覆盖。

**适用场景**：
多步数学/物理/图表/视频理解、多图问答、需要分阶段视觉检查的任务。

## Latent visual reasoning

**核心假设**：
显式工具和生成图像太慢，模型可以在连续 latent 空间中携带和变换视觉中间态，从而内化“看图推理”。

**典型方法**：
插入 continuous latent tokens、预测视觉 embedding、用 contrastive / alignment / RL / policy optimization 训练 latent trajectory，或从工具轨迹蒸馏 latent reasoning。

**代表论文**：
Latent Visual Reasoning, Monet, ILVR, LanteRn, DLR, Pearl, HyLaR, UniVLR, DeepLatent, Latent Visual States。

**优势**：
潜在成本低、速度快、无需外部工具；有机会成为普通 MLLM 的内生能力。

**失败模式**：
可解释性弱；多篇 2026 诊断论文发现 latent token 可能不携带答案关键视觉证据，或替换/移除后性能不显著下降。

**适用场景**：
需要低延迟、多步视觉状态更新、但不要求中间证据完全可视化的场景。

## 过程评估与可验证证据

**核心假设**：
TWI 的质量不能只用最终 accuracy 衡量，必须评估中间视觉证据是否真实、必要、可定位、可替换检验。

**典型方法**：
构造 process-verifiable benchmark；对中间图像/工具结果/latent 做删除、替换、污染、反事实和 attribution 测试；区分 answer correctness 与 evidence faithfulness。

**代表论文**：
ViEBench, TreeBench, TIR-Bench, VisualNeedle, MentisOculi, Reliable TWI, DRIM, Do Multimodal Agents Really Benefit from Tool Use, What's Holding Back LVR, Thinking Without Images, Visual-OPSD。

**优势**：
能过滤“看似会思考”的虚假轨迹；推动方法从能力展示走向因果证据。

**失败模式**：
标注成本高；不同任务的证据真值不同；过程评估可能过拟合某类工具或格式。

**适用场景**：
所有 TWI 方法的 sanity check，尤其是工具/生成图/latent 路线。
