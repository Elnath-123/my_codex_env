# 阅读顺序

## 快速路线

1. Thinking with Images for Multimodal Reasoning: Foundations, Methods, and Future Frontiers
2. OpenThinkIMG: Learning to Think with Images via Visual Tool Reinforcement Learning
3. DeepEyes: Incentivizing "Thinking with Images" via Reinforcement Learning
4. VTool-R1: VLMs Learn to Think with Images via Reinforcement Learning on Multimodal Tool Use
5. Thinking with Generated Images
6. WebWatcher: Breaking New Frontier of Vision-Language Deep Research Agent
7. TIR-Bench: A Comprehensive Benchmark for Agentic Thinking-with-Images Reasoning
8. Latent Visual Reasoning
9. Reliable Thinking with Images
10. Do Multimodal Agents Really Benefit from Tool Use?

## 深入路线

1. Survey：先读 `2506.23918`，建立三阶段框架。
2. Visual tool RL：读 OpenThinkIMG、GRIT、DeepEyes、VTool-R1、Point-RFT、Chain-of-Focus、Active-o3。
3. Tool/program route：读 Visual Agentic RFT、VisualToolAgent、PyVision、VisualToolBench、IAPO。
4. Generated visual thought：读 Visual Planning、Thinking with Generated Images、MathCanvas、MIRA、Gen-VCoT、Optical Reasoning。
5. Search/web route：读 WebWatcher、MM-BrowseComp、MMSearch-Plus、AgentVista。
6. Latent route：读 Latent Visual Reasoning、Monet、ILVR、LanteRn、DLR、Pearl、HyLaR、UniVLR、DeepLatent。
7. Skeptical/evaluation route：读 ViEBench、TreeBench、Reliable TWI、MentisOculi、What's Holding Back LVR、Thinking Without Images、Visual-OPSD、Do Agents Benefit。

## 为什么这样排序

先读 survey 是为了避免被论文命名迷惑：有的叫 visual CoT，有的叫 active perception，有的叫 latent reasoning，本质都在讨论视觉状态如何进入推理过程。

第二步读 2025-05 的 visual tool RL，因为它是开源 TWI 最清楚的起点：工具、动作、reward、轨迹和 benchmark 都比较直观。理解这条线以后，再看生成图、web search、latent 内化时，差异会更清楚。

最后读 2026 年的批判/诊断论文，是因为它们会改变对前面方法的判断。很多看起来有提升的方法，在移除工具结果、污染 visual thought、替换 latent token 后可能并没有预期中的因果依赖。
