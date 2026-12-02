---
schema_version: 1
id: "ai_news-2026-12-03"
category: "ai_news"
date: "2026-12-03"
title: "DailyInfo ai_news briefing"
generated_at: "2026-12-03T04:30:45.452330+08:00"
published_at: "2026-12-03T04:30:45.452330+08:00"
item_ids: ["latentspace-3c723d04aff687a2f643e0b0", "latentspace-db50145c7ed0b35eb33239c2"]
---
# AI Daily Digest - 2026-12-03

## [AINews] Amazon Ergo 1.1T-A55B: new US Open Weights Leader... beating Thinky?

## 🧠 模型进展
- Amazon发布首个开放权重模型Ergo，1.1T总参数/55B激活参数/1M上下文，AA Intelligence Index 38，成为美国开放权重最高分并仅次于Kimi K3.1 Pro。
- Gemini 4 Neon据报定价$3/$15每百万token、1M上下文，以58.6分位列AA Coding Agent Index第一，但Progress Index 361仍落后Claude Fable 5.2和GPT-6.2 Astra。
- StepFun发布Step 5，600B总参数/27B激活参数MoE，AA Intelligence Index 40，定价$1.00/$2.70且为闭源、1M上下文。
- Qwen4-4B、27B和35B-A3B在多个推理引擎代码中现身，其中35B-A3B据传为1M上下文MoE并获SGLang/ROCm/llama.cpp支持迹象。
- Ai2发布完全开放的Olmicro系列275M–2.7B基础模型，公开全部数据、代码和1707个检查点，并采用Gated DeltaNet与注意力4:1混合架构。

## 🤖 Agent/产品进展
- Codex Cloud为Agent加入浏览器和桌面以构建、测试和复现bug，并支持SSH、OIDC、Tailscale、GitLab与HIPAA合规。
- Hugging Face harness-hub发布RL训练的LoRA将Inkling 2 Mini适配到pi编程Agent，Terminal-Bench 2.1 pass@3从56.2%升至70.8%。
- Google澄清Antigravity条款，允许从其他harness调用AGY harness，违规仅影响AGY访问并提供申诉路径。
- Grok Build Desktop将Cursor重写为宣称快3–10倍的桌面Agent并推出多模型TUI。
- ty 1.0 Python类型检查器发布，宣称提速24倍并减少73%内存占用。

## 🔬 AI for Science
- Google Research称基于Gemini 4的求解器帮助证明3D Hadwiger覆盖猜想，将所需卫星数从14降至8并经Lean验证。
- OpenAI发布80多页张量与潜几何理论论文，并应用于矩阵乘法界，数学家认为其可能展现超越已知技术重组的AI理论构建能力（归因观点）。
- Google DeepMind与Google Research发布CellGemma，基于Gemma 4 E4B预测人类细胞对药物响应，经超100万次模拟和实验室验证且以Apache 2.0在单工作站GPU运行。
- Profluent通过lab-in-the-loop后训练获得基准活性提升2.5倍的酶，抗体变体在全部7项追踪指标上优于临床对照，并推出Design Studio。
- Anthropic用未发布Claude模型发现四篇格密码理论论文，给出对Module-LWE的量子算法渐近加速，但仅适用于远大于实际部署的密钥规模且暂无实际威胁。

## 🏭 产业新闻
- Anthropic公布节奏承诺，将下一代模型预训练从11月推迟至1月、暂停一次通用模型发布、增派100多名员工至安全与安保，并设14天前沿模型能力研发等待期。
- FT报道OpenAI难以按1.25万亿美元估值完成200亿美元融资，并称其上一季度经营亏损约135亿美元而Anthropic约5.67亿美元。
- 英伟达出口审查升温，黄仁勋在国会否认芯片转移指控，而NYT报道英伟达在走私至中国增加时忽视警告信号。
- DeepSeek开源服务V4.1 Flash的DeepInfer生产推理代码，在华为Ascend 950DT上实现277ms中位TTFT、138 tok/s每流和每卡时118元收入，SemiAnalysis称其很有竞争力。
- NVIDIA与SpaceX发布Kyber Galaxy，为太阳能卫星设计、体积为地面版三分之一的耐辐射Vera Rubin NVL72。

[查看原文](https://latent.space/p/ainews-amazon-ergo-1-1t-a55b-new-us-open-weights-leader-beating-thinky/)

# AI Daily Digest - 2026-12-03

## How Gemini 4 Put Google DeepMind Back at the Frontier — Melvin Johnson &amp; Omar Sanseviero

## 🧠 模型进展
- Gemini 4 Neon 在本次对话录制后发布，开场包含 Blender 演示，显示 Gemini 4 系列继续迭代并强调实际工程与创作能力。
- DeepMind 详解 Gemini 4 的后训练重点，并区分能力、行为与可用性，按工程评审方式评估模型表现。
- 团队讨论 Kaggle 与基准设计、FelonyBench 模型行为评估，强调基准应贴近真实工程任务与模型行为。
- TPU 协同设计与 Gemma 3n 逐层嵌入被讨论，体现模型架构与硬件协同优化方向。
- Carbon、Hydrogen 与任务选型被提及，反映不同任务匹配不同模型的思路。

## 🤖 Agent/产品进展
- 编程 Agent 生成的正确补丁仍可能因可合并性测试失败，工程集成能力成为关键瓶颈。
- Agent 正从短任务走向多日工程任务，任务复杂度提升需要新的工作流和评估方式。
- Google 内部 Antigravity 已有 10 万+ 用户，其使用反馈被用于塑造模型后训练。
- 节目讨论 Decisions API，指向将模型决策能力产品化、接口化的方向。

## 🔬 AI for Science
暂无重要进展

## 🏭 产业新闻
- Gemini 4 被定位为让 Google DeepMind 重回前沿，反映头部大模型竞争格局变化。
- Gemini 4 Neon 在对话录制后迅速发布，显示 Google 正加快模型迭代与产品化节奏。
- Google 内部 Antigravity 的 10 万+ 用户规模，显示 AI 编程工具在大型组织内部加速采用。

[查看原文](https://latent.space/p/how_gemini_4_put_google_deepmind_back_at_the_frontier_melvin_johnson_omar_sanseviero/)
