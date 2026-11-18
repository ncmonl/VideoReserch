# Ripple 65B: A Chip Design Lab Just Beat Every US Open Model

- 视频链接：https://www.youtube.com/watch?v=2dD4HXg-YJ4
- 频道：Sam Witteveen
- 发布日期：2026-11-05
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/2dD4HXg-YJ4.txt](../../txt/2dD4HXg-YJ4.txt)

## 一句话概述
做芯片设计的 Recursive（AlphaChip 团队）发布 65B 稠密模型 Ripple 65B Preview（Apache 2.0，含基座模型，全部研发成本约 3200 万美元），在 Terminal Bench 2.1 上拿到 80.5，是“美国开源权重最强”，但仍低于约 10 个中国开源模型。

## 核心要点
1. 背景：Recursive 主业是芯片设计，为自己的平台预训练了通用 LLM；完整版芯片设计模型保持闭源，通用版开放。注意与 Richard Socher 的 Recursive 公司无关。
2. 规格：65B 稠密（非 MoE），12T token 预训练，上下文最长 100 万 token；发布指令微调版（BF16、NVFP4）和基座模型；Apache 2.0，将上架 Together、OpenRouter，Fireworks 也将支持。
3. 成绩：Terminal Bench 2.1 为 80.52，对比 Reflection Beam（500B）80.1、Meta Muse Spark（816B）76.4、Qwen 3.8 27B 为 73。但 DeepSeek Flash 4.1 为 90.6、MiMo 2.6 Pro 89.9、Kimi/GLM 约 88。
4. 要警惕“美国开源 SOTA”的限定词；多数分数是自报、harness 各异，Valves 独立复测 MiMo 2.6 Pro、Qwen 3.8 Max 只有 60 多分。
5. 成本：3200 万美元是整个研发（实验、数据、评测、后训练），号称约为上一代开源领先者的十分之一（估算）。
6. 三个突出点：①选稠密而非 MoE——更易训练和部署，预训练/后训练 MFU 约 40%，没用自定义 kernel 或量化；架构偏“瘦深”（80 层），更多注意力头、更多滑动窗口层，另有 gated attention、全局层无位置编码；②“阶梯法”——沿用 AI2 的 OLMo 3 模型阶梯，在小模型上逐项验证改动（如 hyper-connections 在 4B 以上无收益就放弃）；③自建合成数据与环境做后训练，逐步加难 RL 任务，用 140 万次 RL rollout 拿到 80.5，约为 Beam 的 1/70。
7. 实测（SGLang + NVFP4，在 ZGX Fury 上配 DeepSeek harness）：工具调用、抗提示注入测试全过；写作风格与中国模型不同、更简洁，会找出自己文章的少量错误；思考 token 较多；SVG 和设计任务不如中国模型，但风格“原创”；缓存命中率最高约 70% 多；100% 本地可跑后台任务。
8. 评价：不是最强开源编码模型，但是美国实验室里最强的小型稠密开源模型，附带基座和详尽的训练写作，对学术界/创业公司很有价值；预览版，后续还会向前沿扩展。

## 提到的工具/链接
- Ripple 65B Preview、Terminal Bench 2.1、OLMo 3（AI2）、SGLang、DeepSeek Harness（DSH）、HP ZGX Fury；博客和 Hugging Face 链接在描述区

## 是否值得细看
值得。博客级的训练配方解读（稠密 vs MoE、阶梯式小模型验证、自建 RL 环境）有参考价值；想快速了解的话看前半段即可，后半段是 DSH 实测演示。
