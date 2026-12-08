---
schema_version: 1
id: "ai_news-2026-12-09"
category: "ai_news"
date: "2026-12-09"
title: "DailyInfo ai_news briefing"
generated_at: "2026-12-09T04:30:43.743249+08:00"
published_at: "2026-12-09T04:30:43.743249+08:00"
item_ids: ["latentspace-e046c248a917ad12591f0c82", "latentspace-382f4ce4ce85b1d68dd47587", "latentspace-f6c2c8df2d247698d1dcd2a9"]
---
# AI Daily Digest - 2026-12-09

## ⚡️ The State of Agentic Commerce — Jan Čurn, CEO of Apify

## 🧠 模型进展
- 暂无重要进展

## 🤖 Agent/产品进展
- Apify 的 Actors 允许开发者把网页抓取等工具封装成可按结果付费的 Agent 工具。
- 访谈演示 Agent 通过 MCP 找到 Luma 抓取器并完成支付，展示 Agent 自主采购 API/工具的工作流。
- 讨论 Agent 在使用 API key 之外仍需“钱包”的场景，以及 x402 和 Machine Payments Protocol 的支付处理方式。
- Apify 上只有 20 个客户的抓取器也可能值得维护，说明细分 Agent 工具具备商业可行性。

## 🔬 AI for Science
- 暂无重要进展

## 🏭 产业新闻
- Apify 10 月向开发者支付超 200 万美元，是去年同期的四倍，显示 Agent 工具创作者经济在扩张。
- 访谈将 Apify 类比为工具领域的 OpenRouter，讨论 Agent 工具市场的聚合与分发机会。
- Apify 曾受三位数发票编号限制，每天最多开 1000 张发票，反映 Agent 商务计费系统需要升级。

[查看原文](https://latent.space/p/apify/)

# AI Daily Digest - 2026-12-09

## How Web Time Travel Helps Post-Train Models in Forecasting

## 🧠 模型进展
- Parallel、Perplexity、Exa和Epochal均提供按日期截断的归档网页搜索，使智能体可回答时间受限问题，并用事后结果评分用于模型后训练以提升预测能力。
- Perplexity称在训练外保留的Polymarket问题上，使用Time Machine训练的模型表现优于使用实时搜索训练的模型。
- Mantic与Thinking Machines合作，用维基百科及金融数据等时点数据后训练594B总参数、17B激活的MoE模型Inkling 2 Small，作为可扩展预测智能体。

## 🤖 Agent/产品进展
- Parallel推出Parallel for Model Labs及Lookback API，支持按过去日期和时间返回Search与Extract结果，将网页转化为可验证RL环境。
- Perplexity在Search和Context API上线Time Machine，让开发者和智能体查看指定日期的网页状态。
- Exa推出Snapshot，可搜索任意日期的网页历史版本并测试模型的事后预测能力。
- Epochal发布Time Portal，提供时间门控沙盒，让智能体按过去日期搜索和浏览互联网。
- Parallel、Perplexity和Exa近期相继推出带网页搜索grounding的决策API，其中Parallel Decisions于10月底上线、Perplexity在11月增加网页grounding、Exa Decisions上周发布。

## 🔬 AI for Science
- 暂无重要进展

## 🏭 产业新闻
- Parallel估值20亿美元并推出面向模型实验室的Lookback，定价每1000次请求1美元，低于Perplexity Time Machine的每1000次请求5美元。
- Epochal由三位xAI创始成员参与创立，CEO Guodong Zhang个人投资1亿美元，并称已索引超万亿页面、覆盖30年历史。
- 伦敦预测初创Mantic已融资2900万美元，并与Thinking Machines合作训练可扩展预测Agent。
- Perplexity估值超200亿美元、Exa估值22亿美元，AI搜索公司正围绕时间旅行搜索和决策API展开激烈竞争。

[查看原文](https://latent.space/p/time-travel/)

# AI Daily Digest - 2026-12-09

## [AINews] Top 100 Papers of 2026 and  NeurIPS 2026 field report

## 🧠 模型进展
- Reflection Beam 2 完成 839B 参数 MoE 预训练（39B 激活、30.7T token），并称在留出困惑度上较 Beam Base 有 2 倍计算效率提升。
- MiniMax-M4 在 Artificial Analysis 智能指数上以 47 分超过 DeepSeek V4.1 Flash 的 32 分，但约 2.7T 参数和约 3 倍成本意味着性价比仍需权衡。
- Cohere Transcribe 2.0 以 Apache 2.0 发布并包含 Nano 变体，速度约 8,700 倍实时、Nano 超 20,000 倍且称在 Open ASR Leaderboard 排名第一。
- Alibaba HappyWan 作为匿名 Black Falcon 登顶 Higgsfield Arena，可生成 45 秒、最多 70 个参考的视频，定价 480p 为 0.05 美元/秒、1080p 为 0.20 美元/秒。
- Qwen4-35B-A3B 更新 MTP 模块并针对 4-bit KV cache 训练，吞吐提升 15–20% 且报告质量损失不明显。
## 🤖 Agent/产品进展
- 微软 Freehand 仅提供 bash 的极简 harness 在 11 个设置上平均超过各模型第一方 harness 5.1 分且成本低 49%，但对较弱模型反而有害。
- Antigravity 达到 500 万周活并促使 Google 重置 Gemini 配额，Replit 则将 Gemini 4 Neon 设为公司默认模型并预计较 Opus 5.5 节省 10–20%。
- MiniMax 开源 MFlashKV NVMe KV-cache 引擎，在 768 会话回放中以 SSD 支撑的 KV 达到全 HBM 的 14.2ms 中位每 token 延迟，并宣称每 GB 成本较 HBM 低约 176 倍。
- Cognition 推出 Devin Red Teaming，并提供超过 1 亿美元免费扫描。
- Goodfire 的激活探针监控将 FAR.AI 通用越狱从 138 次降至 0 次，仅增加 1.2% 计算量并称比 LLM 评审便宜 40 倍。
## 🔬 AI for Science
- Anthropic 与 OpenAI 确认未发布模型独立发现现有密码系统数学基础中的弱点，但 NIST 后量子标准不受影响且无即时公共威胁。
- OpenAI 用未发布模型发布六篇手稿声称存在无限多个奇异 4 球，而 Lean 证明仅覆盖一个奇异球且独立构建通过、专家评审仍待进行。
- Tencent Hunyuan 的 HyMath 称用开放权重 Hy4 与 HyProver 解决 65 个未解数学问题并发布原始轨迹，但证明未 Lean 形式化且仍需专家复核。
- NVIDIA 与 DUT 的 NeDO 以 11 万参数学习求解隐式 Euler 方程，在单 GPU 上无监督训练 98 分钟，并称较 VBD 快 100 倍且可泛化到软体和断裂。
## 🏭 产业新闻
- Reuters 报道 Google、OpenAI 与 Anthropic 应 NSA 要求暂停 AI 密码学研究，NSA 还在考虑安全许可、商业 AI 密码研究限制和重大发现优先查看权。
- BIS 11 月 19 日规则取代 AI Diffusion Rule 的国家上限，对中国总部企业超过 12M TPP 的远程算力要求许可（约 200 台 GB300），并给 90 天合规期、影响 300MW+ neocloud 容量。
- Nvidia 面临审查：DOJ 称无证据显示 Nvidia 或黄仁勋犯罪，CBS 报道 2020 年与 Mellanox 审批相关的对华监管秘密承诺，同时股东诉讼、合规主管招聘和约 7% 股价下跌发生在机密听证会前。
- Cognition 估值 780 亿美元、年化收入 14 亿美元，DatologyAI 以 10 亿美元估值完成 1 亿美元 B 轮，Perplexity Orchestrator API 18 天处理 8.59 万亿 token 且周环比增约 11%。
- 加州 ASSURE Act 与 Keep Human Control of AI Act 在州总检察长共同支持下推进，而 SAFE AI Act 的法律分析警告其可能要求出版许可、把严格责任延伸至微调并威胁开放权重。

[查看原文](https://latent.space/p/ainews-top-100-papers-of-2026-and-neurips-2026-field-report/)
