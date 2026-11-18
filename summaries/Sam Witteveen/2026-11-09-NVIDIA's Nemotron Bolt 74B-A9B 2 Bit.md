# NVIDIA's Nemotron Bolt 74B-A9B 2 Bit

- 视频链接：https://www.youtube.com/watch?v=WJpeW9lCSUM
- 频道：Sam Witteveen
- 发布日期：2026-11-09
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/WJpeW9lCSUM.txt](../../txt/WJpeW9lCSUM.txt)

## 一句话概述
NVIDIA 发布的 Nemotron 3.5 Bolt（74B 总参数、9B 激活）把 MoE 专家权重压到 2 bit，整体约 22–24GB，靠“剪枝 + 蒸馏 + 量化感知训练”而非事后取整来保住质量，Sam 认为这套配方比模型本身更值得学习。

## 核心要点
1. 模型规格：74B 总参数 / 约 9B 激活的 MoE，Mamba-Transformer 混合架构，支持图像和视频，上下文 256K；原本用于微软 RTX Spark 笔记本（24GB 内存）本地跑智能体。
2. 并非全 2 bit：仅专家层是 2 bit，Mamba 层为 NVFP4（4 bit），embedding 和输出层 8 bit，是混合精度。
3. 三阶段配方：①剪枝——从 120B/12B 激活的 Nemotron 3.5 Super VL 出发，用 Star Elastic（带显存预算的架构搜索）逐层决定保留多少专家、每个专家块多宽，每 token 激活专家数从 22 降到 9，预算已把“专家将是 2 bit”考虑在内，并用约 1200 亿 token 从父模型蒸馏恢复；②常规后训练——接回视觉编码器、SFT、模型合并、多轮智能体 RL（仍是 BF16）；③量化感知蒸馏（QAD）——量化后的模型当学生，从未量化版本蒸馏，复用前面所有 SFT/RL 成果。
4. 为什么能赢：Meta 的 ParetoQ 论文发现若在低比特下“正确训练”，2/3 bit 的大模型可以在同样显存下胜过事后量化的 4 bit 模型；大厂（Google Gemma 4 QAT、OpenAI GPT-OSS、Moonshot Kimi）都在训练期就规划量化。
5. 代价：从 BF16（148GB）到 2 bit（22GB），PinchBench 约 90→88，GPQA Diamond 约 89→86，损失不大。
6. 速度并非强项：RTX Spark 上约 84 tok/s，落后于 Qwen 3.6 和 Gemma 4；是“每 GB 更聪明”，不是“每 GB 更快”。
7. 实测（ZGX Fury / GB300）：Bolt 约 220 tok/s，而 3.5 Super 能到 500–600 tok/s 且 prefill 超 13000 tok/s；工具调用基本稳，但提示注入抵抗测试时有失败（Super 同样有）；并发能力有限，高端 GPU（RTX Pro 6000、3090/4090）上直接用大模型更合适，Bolt 适合 Spark / RTX Spark 一类设备。
8. 其他技术：Cerebras 的 REAP 专家剪枝（剪掉比合并好，但依赖校准数据领域）；微软 BitNet（1.58 bit，从头训练但缺硬件支持）。Sam 认为现实路径就是 NVIDIA 这条：大模型 16 bit 训练→剪枝→蒸馏→低比特。

## 提到的工具/链接
- Nemotron 3.5 Bolt 74B-A9B、Nemotron 3.5 Super VL、Star Elastic、QAT/QAD、NVFP4、Unsloth GGUF、ParetoQ（Meta）、REEP（Cerebras）、BitNet、HP ZGX Fury；模型、技术报告和论文链接在视频描述区

## 是否值得细看
值得（约 20+ 分钟）。如果关心本地跑大模型、2 bit 量化、模型压缩流水线，前半部分的配方讲解很有价值；后半部分的实测可以快速略过。
