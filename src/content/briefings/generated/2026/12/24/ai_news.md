---
schema_version: 1
id: "ai_news-2026-12-24"
category: "ai_news"
date: "2026-12-24"
title: "DailyInfo ai_news briefing"
generated_at: "2026-12-24T04:30:20.577048+08:00"
published_at: "2026-12-24T04:30:20.577048+08:00"
item_ids: ["latentspace-ff9fc23ea0a147aea87ebb2f", "latentspace-cd5e9ac8690dd272881763ff"]
---
# AI Daily Digest - 2026-12-24

## OpenAI Best Practices for Persistent Mode, Skydive and Dots

## 🧠 模型进展
- OpenAI 发布 GPT-6.3 Astra，核心新增面向长时运行代理的「persistent mode」。
- GPT-6.1 Terra（2026 年 10 月发布）专为快速 Computer Use 构建，是 Skydive 的底层模型。
- Persistent mode 把整个任务压缩为「单一巨型回合」，解决了 goal mode 分轮次执行时上下文丢失的问题。

## 🤖 Agent/产品进展
- Persistent Mode 已在 Codex 与 Responses API 上线，代理可独立工作数小时甚至超过一天并自行推理任务进度。
- OpenAI 推出 Skydive：Computer Use 提速 10 倍、以语音指令为主，已在部分付费套餐的 Mac/Windows ChatGPT 桌面端可用（英国与欧洲可用性有限）。
- OpenAI dots 个人代理在全球铺开，可执行每日 PR/邮件/Slack 汇总、日历排期，以及 CI 报错自动修复等琐碎工作。
- 长时任务最佳实践：先精确定义「好输出」的验证标准，并在 AGENTS.md 中写入护栏，同时向代理开放 Slack、GitHub、Linear 等上下文来源。
- Persistent Mode 的实际用例包括从文档代码库中删除 2–3 万行冗余代码，以及代码迁移、代码库升级与安全审计。

## 🔬 AI for Science
- 暂无重要进展

## 🏭 产业新闻
- 赞助方 Union.ai 提出「2027 年是主权 AI 之年」，推广在自有云中自建可控制代理、模型与数据的 AI 工厂，并附 30 天免费试用。
- 个人代理赛道升温，Claude Duet、SpaceXAI 的 Grok Bot 与 OpenAI dots 已成竞争格局；Skydive 仍受隐私（需直播桌面）与 token 成本高企制约。

[查看原文](https://latent.space/p/openai-agentic-modes/)

# AI Daily Digest - 2026-12-24

## [AINews] The $100M market for your company's data

## 🧠 模型进展
- Moonshot 发布 Kimi K3.2 Flash，支持1M上下文与原生图像/视频输入，并以0.30/1.20美元每百万token定价成为Agent Arena开源权重第一。
- OpenAI 开放面向游戏工作室的 Voyager 合作计划并展示 GPT-Ada 两周内构建的 Unreal 游戏，另有报道称 GPT-Ada 可能是循环Transformer但未获确认。
- Prime Intellect 三人团队借助并行代理集群在1000张H100上5.5天训练87B总参/3.7B激活的 INTELLECT-5-mini，并声称约80–83倍计算效率。
- Claude Opus 5.6 与 Sonnet 5.6 独立评测显示内核工程和视觉能力显著提升，但拒答率上升，Opus 5.6 在 KernelBench-Mega 达到64.22倍加速。
- Mistral 5 Flash 在IMO取得42/42且成本低于1美元，Mistral 5 Nano 取得38/42，并在多个开放权重数学基准上创SOTA。

## 🤖 Agent/产品进展
- Anthropic 在 Messages API 公测可恢复消息，使长任务可在输出或时间限制后断点续跑。
- Cognition 推出带 CallKit 语音通话的 iOS 版 Devin，Perplexity Computer 在 Max 预览中接入 Modal 按需云GPU。
- OpenAI 将金融服务版 ChatGPT 升级至 GPT-6.3 Astra，加入金融搜索索引、LSEG/Grata 数据及 Office 插件历史共享。
- Claude 客户端新增站点登录保存与逐次授权、Artifacts 摄像头/麦克风访问，以及 Claude 3D Builds 测试版。
- LangChain 发布可评估最长500万token Agent轨迹的 Raven-1，IBM Bob Shell 2.1.0 在编码Agent指数上追平 GitHub Copilot。

## 🔬 AI for Science
- Mistral 成立开放科学AI部门 Mistral Discovery，明确反对少数实验室控制科学家可用的前沿模型。
- DeepMind 与 Cornell 的 MAGE 利用会网页搜索的代理寻找“偶然标尺”，将度量深度误差降低46%。
- OpenAI 在1万代理参与的 Navier-Stokes 工作期间暂停大规模代理团队实验近六周，以优先安全评估。
- Anthropic 称内部AI研发有51%达到自动化等级4+（年初约0%），并公开CoT监控规避与边界穿越研究。
- 独立评测 VIALS-AA v2 显示 Gemini 4 Neon、GPT-6.3 Astra、Fable 5.2 与 Sonnet 5.6 在生命科学任务上集中在69%–71%。

## 🏭 产业新闻
- micro1 以超过1亿美元收购 OpenHands 并包含留任包，同时计划以折扣token换取Agent运行数据。
- 初创公司数据交易市场活跃，Warmly 代码与工作记录报价达30万美元，Google 获破产法院批准以1000万美元购买 Spirit Airlines 内部数据。
- Mistral Discovery 发布之际，Axios 报道 OpenAI 向合作伙伴推销九位数定制前沿模型交易，引发科学封闭争议。
- 英伟达CEO黄仁勋称将保留GPU全生命周期所有权以遏制走私，并主张99%的企业网络安全应运行免费开源模型。
- 中国2026年晶圆制造设备进口创新高，美国设备经马来西亚/新加坡转运占比32%，英国则探索“BritGPT”联盟。

[查看原文](https://latent.space/p/ainews-openhands-micro1/)
