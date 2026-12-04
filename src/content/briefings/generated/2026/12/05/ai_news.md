---
schema_version: 1
id: "ai_news-2026-12-05"
category: "ai_news"
date: "2026-12-05"
title: "DailyInfo ai_news briefing"
generated_at: "2026-12-05T04:30:37.190592+08:00"
published_at: "2026-12-05T04:30:37.190592+08:00"
item_ids: ["latentspace-1bfc4eefce46a48b4b01e720", "latentspace-9187992f853b8eee3d39642c", "latentspace-59695b18fbac2c55676877a6"]
---
# AI Daily Digest - 2026-12-05

## Inside Artificial Analysis v5: How the AI Leaderboard Got Rebuilt

## 🧠 模型进展
- Artificial Analysis 发布 Intelligence Index v5，60% 权重来自私有测试集或留出答案，编程、科学、知识工作与通用能力各占相等份额。
- 该指数采用可公开示例但隐藏实际评分任务的设计，以降低实验室针对公开测试训练造成的基准失真。
- 节目讨论了推理投入（reasoning effort）对答案质量的影响，以及单一 Intelligence Index 分数会掩盖的模型差异。

## 🤖 Agent/产品进展
- Artificial Analysis 推出开源 token 路由器与网关 Tokedex，可按基准分数设置质量下限并路由到最低成本合格模型。
- AA-Briefcase 用投资委员会 deck 任务评估 agent：一次运行约两小时、数百步浏览 data room，token 成本可预估，而轮数、上下文复用和成品质量决定实际价值。
- 节目强调比较模型时必须考虑参考 harness，并解释更便宜 token 为何可能让 agent 总运行成本更高。
- 节目展示机械臂 demo，讨论模型用真实机械臂写“Hello World”所需的能力。

## 🔬 AI for Science
- 暂无重要进展

## 🏭 产业新闻
- Artificial Analysis 将训练数据销售排除在基准测试业务之外，以保持评估独立性和公信力。
- 节目讨论评估者独立性，以及模型厂商针对公开测试训练后第三方基准如何借助私有测试与留出答案维持可信度。
- 节目还涉及成本前沿、决策模型和自定义评估等评估需求变化。
- Tokedex 以开源网关形式把基准分数转化为模型成本优化工具，体现评估业务向工具化延伸。

[查看原文](https://latent.space/p/inside_artificial_analysis_v5_how_the_ai_leaderboard_got_rebuilt/)

# AI Daily Digest - 2026-12-05

## [AINews] Bots drive Cognition to $78B, Baseten at $30B — Bots are Hot!

## 🧠 模型进展
- MiniMax M4 以 2.74T 总参数、66B 激活参数和 1M 上下文发布，在多个开源榜单领先并公布每百万 token 0.80/3.10 美元定价，但开源权重仍待发布。
- Amazon Ergo 以 1.1T 总参数、55B 激活参数和 1M 上下文登陆 Bedrock，Artificial Analysis 智能指数 38 且成为 Agent Arena 美国第一开源模型。
- Qwen4-27B 尚未发布，但 Hugging Face Transformers 与 llama.cpp 已提前合并支持，显示其稠密架构和本地推理生态正在就绪。
- Google MedGemma 2 基于 Gemma 4 推出 26B MoE（4B 激活）和离线 E4B 版本，原生支持医疗工具调用、EHR/FHIR 读取与医学问答。
- OpenBMB MiniCPM5-15B-A2.5B 以 15B 总参数/2.5B 激活、524k 上下文和公开训练数据发布，号称可在手机端约 52 tok/s 运行并在部分基准超过更大模型。

## 🤖 Agent/产品进展
- Cognition 称 Devin Bots 推动日合并 PR 量增长 95%、年化收入从近 9 亿美元升至逾 14 亿美元，展示“可交接的持续工作”Agent 形态的商业化进展。
- Perplexity 为 Agent API 增加 Code Mode，让模型编写 JavaScript 并行调用工具并在进入上下文前过滤输出。
- Gemini API 新增 system_input 步骤，可在会话中途更换指令或工具而不使缓存失效。
- Anthropic 的 Terraform provider 进入公测，支持 Managed Agents、工作区和密钥的基础设施化管理。
- 开源 MCP 服务 sharp-search 让 Claude Code 在无浏览器、约 235MB 峰值内存下访问受 Cloudflare/DataDome 等保护的网页与 Reddit。

## 🔬 AI for Science
- Google DeepMind 用内部 Gemini 4 生成并上传 Lean 形式化论文，证明 Cohen-Lenstra 5-torsion 情形，且 Hugging Face 已全面支持 Lean。
- Sakana 的 ShinkaEvolve 在百万行物理回归任务中发现快至 2 倍的最小二乘求解器，展示 AI 驱动算法发现能力。
- Google MedGemma 2 面向临床监督任务，支持 FHIR/EHR 查询、带引用的医学问答、临床编码/评分、影像与缺失信息检测。

## 🏭 产业新闻
- Cognition 以 780 亿美元估值融资逾 30 亿美元，9 月以来年化收入从近 9 亿美元增至逾 14 亿美元。
- Baseten 以 300 亿美元估值完成 30 亿美元 G 轮，年化收入较上轮增长两倍且净收入留存率超过 400%。
- Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI、Oracle 等联合呼吁尽快迁移到 NIST 后量子算法，Cloudflare 将全面切换时间从 2029 年提前到 2027 年并称 AI 加速研究是原因之一。
- 英伟达 CEO 黄仁勋在参议院主张“必须拥有开放模型”，并称已在 Nemotron 上投入数百亿美元。
- Bloomberg 报道 DeepSeek 可能不再开源全部模型，同时其新风险政策将高风险模型默认阻止开源发布。

[查看原文](https://latent.space/p/ainews-bots-drive-cognition-to-78b-baseten-at-30b-bots-are-hot/)

# AI Daily Digest - 2026-12-05

## Deep Dive on Grok Bot 1.0 — Lauren Tan &amp; Matt Palmer, SpaceXSI

## 🧠 模型进展
- 暂无重要进展

## 🤖 Agent/产品进展
- Grok Bot 1.0 展示了可接入团队知识库、Slack线程和会议，并识别与成员工作相关的信息进行反馈的团队机器人能力。
- Grok Bot 支持多Bot协作，可将X上的反馈交给另一个Bot，并在Cursor Projects中启动云端编程Agent执行开发任务。
- Lauren Tan团队10月合并约1.1万个PR，但不到五分之一用于新功能，多数投入Bug修复、打磨、可靠性和速度，需结合回滚率与性能指标评估Agent产出。
- Agent技能设计强调先复述任务再执行，并通过SkillOpt、盲测对比和评分标准来优化和评估技能。
- 始终在线Agent可配备专用计算机以持续工作，同时harness在模型变强后仍承担编排与约束职责。

## 🔬 AI for Science
- 暂无重要进展

## 🏭 产业新闻
- 暂无重要进展

[查看原文](https://latent.space/p/deep_dive_on_grok_bot_1_0_lauren_tan_matt_palmer_spacexsi/)
