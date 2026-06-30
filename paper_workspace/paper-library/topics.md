# 文献分类体系

## 主题：agent-environment-synthesis

**解释**：
研究如何自动生成、模拟、扩展或组织 agent 的训练/评测环境，让 agent 获得更强泛化能力。

**相关任务**：
- environment-generation
- curriculum-learning
- agent-training
- generalization-evaluation

**常见方法**：
- procedural-generation
- llm-as-generator
- world-model
- self-play
- scaling

**代表论文**：
- `paper-notes/environment-synthesis-agent-training`
- `paper-notes/envscaler`
- `paper-notes/agent-world`
- `paper-notes/scalable-environments-drive-generalizable-agents`

**容易混淆的相邻主题**：
- `world-model`
- `web-agent`
- `rl-generalization`

## 主题：environment-scaling

**解释**：
关注通过扩大环境数量、多样性、难度或交互预算来提升 agent 能力。

**相关任务**：
- environment-generation
- environment-selection
- curriculum-learning

**常见方法**：
- scaling
- synthetic-environments
- benchmark-expansion

**代表论文**：
- `paper-notes/envscaler`
- `paper-notes/scaleenv`
- `paper-notes/environment-scaling-survey`
- `paper-notes/towards-general-agentic-intelligence`

**容易混淆的相邻主题**：
- `agent-environment-synthesis`
- `scaling-law`

## 主题：world-model

**解释**：
研究模型如何学习或模拟环境动态，并用于 agent 训练、规划、推理或评测。

**相关任务**：
- environment-simulation
- planning
- agent-training

**常见方法**：
- world-model
- simulator-learning
- latent-dynamics

**代表论文**：
- `paper-notes/agent-world-model`
- `paper-notes/web-world-models`
- `paper-notes/qwen-agentworld`

**容易混淆的相邻主题**：
- `agent-environment-synthesis`
- `model-based-rl`

## 主题：web-agent

**解释**：
面向 Web 环境中的 agent 训练、评测、模拟和任务生成。

**相关任务**：
- web-navigation
- web-task-generation
- web-environment-simulation

**常见方法**：
- web-simulation
- browser-agent
- world-model

**代表论文**：
- `paper-notes/infiniteweb`
- `paper-notes/web-world-models`

**容易混淆的相邻主题**：
- `agent-environment-synthesis`
- `tool-use-agent`

## 主题：tool-use-agent

**解释**：
研究 LLM agent 如何理解用户意图、选择工具、填充参数、处理工具返回，并在多轮交互中完成任务。

**相关任务**：
- function-calling
- multi-turn-tool-use
- agent-training
- tool-use-evaluation

**常见方法**：
- trajectory-synthesis
- executable-environment-synthesis
- agentic-rl
- toolgraph
- blueprint-generation

**代表论文**：
- `paper-notes/envfactory`
- `paper-notes/synthesizing-tool-use-trajectories-from-text`
- `paper-notes/trajectory-diversity-scaling-for-code-agents`

**容易混淆的相邻主题**：
- `agent-environment-synthesis`
- `trajectory-synthesis`
- `code-agent`

## 主题：trajectory-synthesis

**解释**：
研究如何自动生成、筛选、精炼或演化 agent 交互轨迹，用于 SFT、RL 或评测。

**相关任务**：
- data-synthesis
- multi-turn-trajectory-generation
- behavior-cloning
- synthetic-data-filtering

**常见方法**：
- text-to-trajectory
- diversity-scaling
- trajectory-refinement
- llm-as-teacher

**代表论文**：
- `paper-notes/synthesizing-tool-use-trajectories-from-text`
- `paper-notes/trajectory-diversity-scaling-for-code-agents`
- `paper-notes/qwen-agentworld`

**容易混淆的相邻主题**：
- `environment-scaling`
- `tool-use-agent`

## 主题：code-agent

**解释**：
研究面向软件工程、代码执行、CI、数据库、脚本和 MCP 工具生态的 agent 训练与评测。

**相关任务**：
- code-generation
- software-engineering-agent
- mcp-tool-use
- programmatic-reasoning

**常见方法**：
- code-tool-regularizer
- business-cluster-sampling
- sandboxed-execution
- trajectory-diversity-scaling

**代表论文**：
- `paper-notes/trajectory-diversity-scaling-for-code-agents`

**容易混淆的相邻主题**：
- `tool-use-agent`
- `world-model`

## 主题：think-with-images

**解释**：
研究多模态模型如何在推理过程中主动获取、生成、变换、重访或内化视觉状态，而不是只在开头看一次图片、后续全靠文本 CoT。

**相关任务**：
- multimodal-reasoning
- visual-search
- visual-tool-use
- visual-chain-of-thought
- multimodal-browsing
- latent-visual-reasoning

**常见方法**：
- visual-tool-rl
- active-perception
- interleaved-text-visual-cot
- generated-visual-thought
- programmatic-visual-manipulation
- latent-visual-reasoning
- process-verifiable-evaluation

**代表论文**：
- `paper-surveys/think-with-images-2025-2026`
- OpenThinkIMG
- DeepEyes
- VTool-R1
- Thinking with Generated Images
- WebWatcher
- Latent Visual Reasoning

**容易混淆的相邻主题**：
- `tool-use-agent`
- `web-agent`
- `world-model`
- `code-agent`

## 主题：on-policy-distillation

**解释**：
研究在学生模型自己生成的状态、前缀、轨迹或交互步骤上施加 teacher/self-teacher/verifier/rubric/hindsight 反馈的后训练范式，包括 OPD 和 OPSD。

**相关任务**：
- llm-post-training
- reasoning-distillation
- rlvr-credit-assignment
- context-internalization
- agentic-rl
- multimodal-reasoning
- gui-grounding
- search-augmented-reasoning

**常见方法**：
- on-policy-distillation
- on-policy-self-distillation
- privileged-self-teacher
- token-level-credit-assignment
- step-level-credit-assignment
- filter-then-reweight
- trust-region-opd
- context-internalization
- logit-free-distillation

**代表论文**：
- `paper-surveys/on-policy-distillation-opd-opsd-2026`
- Self-Distilled Reasoner
- The Many Faces of On-Policy Distillation
- Post-Training is About States, Not Tokens
- Self-Distilled Agentic Reinforcement Learning
- HERO
- OPID
- Vision-OPD

**容易混淆的相邻主题**：
- `trajectory-synthesis`
- `tool-use-agent`
- `think-with-images`
- `rl-generalization`
