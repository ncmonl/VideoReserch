# Microsoft Just Showed Why Harnesses Matter More Than Models

- 视频链接：https://www.youtube.com/watch?v=iVm3lsgxH64
- 频道：Sam Witteveen
- 发布日期：2026-11-20
- 字幕：YouTube 原语言英文字幕（en-orig），通过 yt-dlp 下载
- 文字稿：[txt/iVm3lsgxH64.txt](../../txt/iVm3lsgxH64.txt)

## 一句话概述
Sam 解读微软 Ignite 大会：微软最亮眼的成绩来自路由系统 Copilot Fusion 而非自家新模型，整场战略都在押注"harness（模型外围系统）比模型更重要"。

## 核心要点
1. **最好的编码成绩不是模型拿的**：Ignite 发布了 7 个新模型，但 Terminal Bench 4.1 上 Copilot Fusion Max 得分 71.2%，领先 Opus 5.5 和 Fable 5.2 五分以上且成本低得多。Fusion 本质是协调多个模型的路由器，不是模型。
2. **整场重点在 harness**：约 2.5 小时主题演讲中只有约 12 分钟讲模型，其余是 harness、上下文和治理。Satya 称 Copilot 是"工作的新操作系统"，并直言结果来自把产品、harness、工具和模型"作为一个整体来调优"。
3. **harness 层的几项产品**：自动路由（按模式/模型/推理强度）；Foundry 模型路由器称比全发给前沿模型最多便宜 65%；Foundry optimizer 通过改写 system prompt 和工具描述来提升航司 demo 的准确率（类似 Hermes 的自我改写技能，News Research 与微软有合作）；Microsoft IQ 只给 Agent 所需上下文，本质是常规的上下文工程。
4. **自家模型主要占"便宜档位"**：微软承认新模型尚未针对高难度、长周期 Agent 任务调优，这类昂贵任务在 Fusion 里仍交给 Claude 和 GPT。MAI Code 2 放在标准档，Max 档加入的是 Claude Sonnet 5.5。模型是为 harness 后训练的，目前只能在 Copilot 里用，OpenRouter 上没有。
5. **价格宣称要打折扣**："以 5% 成本达到 Opus 5.5 的 96%"是在 50% 促销价下算的，对比 GPT 6.1 Soul 时优势从 40% 缩水到约 80%（视频原话如此）；基准来自微软自家 Evals 平台，非独立评测。即便按 10% 成本算仍然可观，但要实际用过才知道。
6. **Microsoft Decision 1.1 的来源没说**：台上宣称在 Artificial Analysis 的 decision 指数上超过 Google 和 OpenAI（这个是独立评测），但只有开发者博客提到它基于 Google 的 Gemma 4 26B；前代 Decision 1 基于 Qwen 3.5 9B。Apache 2 许可下完全合法，只是没有在台上说明。
7. **卖 harness 是顺理成章的商业动作**：Satya 说驱动 Copilot 的同一套 harness 现已通过 Foundry Agent Service 提供，微软托管 agent 循环和沙箱，用户提供知识、流程和工具。
8. **Sam 的三点结论**：harness 重要性超过模型，基准越来越是"harness+模型"的成绩；harness、evals 和上下文是你能带走的资产，应由自己掌握，这样换模型或换成路由器会很自然；要警惕把一切调优在自己控制不了的 harness 上，微软模型就是在 Copilot harness 内后训练的。他倾向于"开源权重 + 自己掌控的 harness"。

## 提到的工具/链接
- Copilot Fusion、GitHub Copilot agent harness、Microsoft Foundry（模型路由器、optimizer）、Foundry Agent Service、Microsoft IQ
- MAI Code 2、Microsoft Decision 1.1（基于 Gemma 4 26B）
- Terminal Bench 4.1、Artificial Analysis、OpenRouter、Hermes（News Research）

**是否值得细看**：值得一看。篇幅不长，对"模型 vs harness"之争和微软战略的解读清晰，也指出了微软宣传里的几处水分（促销价、自家基准、未提 Gemma 底座）。不需要看原始发布会，除非要核对具体数字。
