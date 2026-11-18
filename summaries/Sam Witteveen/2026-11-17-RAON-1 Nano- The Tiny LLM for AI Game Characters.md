# RAON-1 Nano: The Tiny LLM for AI Game Characters

- 视频链接：https://www.youtube.com/watch?v=IRZqAdKcNTE
- 频道：Sam Witteveen
- 发布日期：2026-11-17
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/IRZqAdKcNTE.txt](../../txt/IRZqAdKcNTE.txt)

## 一句话概述
PUBG 开发商 Krafton 开源了从自家 29B MoE 模型“转换蒸馏”而来的 1.5B 稠密小模型 RAON-1 Nano，面向游戏 NPC 和端侧智能体：不追求记住知识，而是做会用上下文的小而聪明的模型。

## 核心要点
1. 背景：Krafton（PUBG、inZOI）成立 Krafton AI，已发布 Raon 系列语音/TTS/视觉编码器等开源模型；游戏里已上线 AI NPC（Smart Zoi）和 PUBG Ally 队友，端侧运行比云端 LLM 成本低得多。
2. Raon-1 Mini 是母模型：从零训练（非 Qwen 微调）的 MoE，总参数约 29B、激活 4.3B、128 个专家每 token 选 6 个 + 1 个共享专家，Apache 2.0 许可（曾先用受限许可，次日放开）；NVFP4 版本可放进单张 5090。
3. Mini 的基准特点：MMLU-Pro 垫底（76.5 vs Qwen 3.6 36B 的 85.9），但指令遵循第一，Artificial Analysis Omniscience（惩罚胡答、奖励“不知道”）也第一；终端编码类基准较弱——作者推测是刻意偏向“知道何时该用外部知识”，这是他的解读而非官方说法。
4. 核心技术（NeurIPS 2025 Oral，悉尼）：把 MoE 转成稠密模型——给专家打分（多样性感知评分最关键）、选择并分组、把每组拼成一个稠密 FFN 层，再从原模型蒸馏；测试了 350 种配置，比直接剪枝稠密模型平均高 6.3 分且训练快 1.6 倍。
5. 从 29B 压到 1.5B 约 20 倍，但每 token 实际只用 4.3B 激活参数，所以差距没看上去那么大；作者推测大部分知识在被丢弃的专家 FFN 里而注意力层保留，更容易丢知识而保留推理能力（论文未验证）。
6. Nano 并非只靠转换：转换后又训练 3T tokens，再做 SFT、从 Mini 的 on-policy 蒸馏和 RL；整个模型家族没有外部基座。
7. 与 Karpathy 的“cognitive core”（约 10 亿参数、少记忆多推理、靠检索补知识）理念高度吻合。
8. 他在 ZGX Fury 上同时跑 Mini 和 Nano 做了 NPC 对话/生活模拟/社交互动测试：Nano 思考极短、回答又快又简洁，Mini 思考更长；都能输出 JSON 行动结构，韩语表现不错。
9. 使用注意：目前需用 Krafton 的 llama.cpp / vLLM 分支（llama.cpp PR 被关闭未合并，LM Studio 暂不能用）；另有 LiteRT 设备端版本（4K 上下文、无思考），暂无基准。适合角色聊天/陪伴应用和韩语场景，不适合重工具调用的智能体。

## 提到的工具/链接
- RAON-1 Mini / Nano（Krafton）、论文（NeurIPS 2025 Oral）、vLLM、llama.cpp 分支、LiteRT、HP ZGX Fury、Artificial Analysis；模型和论文链接在视频描述区

## 是否值得细看
值得。对小模型蒸馏（MoE→稠密）、端侧 NPC/角色聊天模型感兴趣的人值得看，约 20 分钟；只想用编码代理的人可跳过。
