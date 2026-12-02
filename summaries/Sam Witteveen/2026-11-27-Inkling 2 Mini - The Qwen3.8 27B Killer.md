# Inkling 2 Mini - The Qwen3.8 27B Killer?

- 视频链接：https://www.youtube.com/watch?v=W8MYFyGxSas
- 频道：Sam Witteveen
- 发布日期：2026-11-27
- 字幕：YouTube 原语言英文字幕（en-orig），经 yt-dlp 下载
- 文字稿：[txt/W8MYFyGxSas.txt](../../txt/W8MYFyGxSas.txt)

## 一句话概述
Thinking Machines（Mira Murati 创立）发布了第一个本地模型 Inkling 2 Mini：Apache 2.0 许可，26B 总参数的 MoE，激活 3.4B，用循环 Transformer 把中间 12 层跑 3 遍。它在 48 项基准里有 32 项领先 Qwen 3.8 27B。Sam 讲解了循环结构，用研究版跑了 1–5 圈的对比实测，结论是"还不算 Qwen 杀手"：它推理深但不太主动行动，更适合规划、诊断、代码审查。

## 核心要点

### 1. 背景
- Thinking Machines 由前 OpenAI CTO Mira Murati 创立，成员包括 PyTorch 早期核心人物 Soumith Chintala，以及强化学习专家 John Schulman。他们比较愿意开放成果。
- Inkling 家族：
  - 初代 Inkling（7 月）：975B，激活 41B。
  - Inkling Small：276B，激活 12B，靠 on-policy 蒸馏加 RL 反超了大模型。
  - Inkling 2 Small：594B，激活 17B。
  - **Inkling 2 Mini**：约 26B，激活 3.4B，MoE，是他们第一个可以本地跑的模型。
- 这是第一个有竞争力、Apache 2.0、人人都能下载的开源权重循环模型。此前只有 Dori 这样的研究预览。

### 2. 纸面成绩
- 对比 Qwen 3.8 27B、Gemma 4 31B（这两个是稠密模型）和 Nemotron 3.5 Super VL，在 48 项基准中领先 32 项，强项是软件工程、agentic 搜索和视觉定位；Automation Bench 上 Qwen 仍然更强。
- Artificial Analysis 智能指数得 20 分，同级 14 个模型里排第 2，仅次于一个 33B 模型（字幕识别为 "NANBA"，可能是 Nemotron Nano）。
- 支持文本和图像输入，上下文最长 100 万 token。
- Qwen 3.8 27B 是稠密模型，每个 token 都要过 27B 参数；Inkling 2 Mini 每 token 激活 3.4B，算上循环约 5.4B，所以同样硬件上会快很多。

### 3. 循环 Transformer 怎么设计
- 普通 Transformer 想变强，就得加层，或者让思维链更长；循环 Transformer 则让 token 在**同一组层**里多跑几遍，权重只存一份。循环发生在潜空间，不输出 token，所以更难解释模型在想什么。
- 结构：24 层分成 4 块，每块 6 层。第 1 块负责把 token 转成内部表示，第 4 块负责转回 token，**中间 2 块（12 层）跑 3 遍**。等效 6 + 12×3 + 6 = 48 层。
- 循环放在中间，是他们实验比较过的结果：首尾层负责"翻译"进出，中间层更抽象，像模型的"潜意识"，在这里多花算力最划算。
- 每一遍会接收上一遍的输出（称为 message），并有一个门控：训练开始时完全关闭，训练过程中逐渐打开，用来保证训练稳定。
- MoE：每层 128 个专家，每 token 选 8 个。模型约 20GB，32GB 以上内存的 MacBook Pro 能跑（官方 demo 用的是 48GB 的机器）。
- **注意**：循环省的是内存，不省算力。每 token 仍要做 48 层计算，而且每一遍都有自己的 KV cache，长上下文下 KV cache 会涨得很快。

### 4. 研究版：圈数可调 1–5
- Agentic 编码（多步修复真实代码库的 issue）：1 圈解决率不到 1%，3 圈约 47%。
- 模型主要是按 3 圈训练的，其他圈数的成绩可能被低估。
- **圈数越多，思考 token 越少**：GPQA Diamond 上答对的题目，1 圈平均约 3700 token，3 圈约 1700 token。可以理解为 1 圈的模型在用外显的 token 弥补它做不了的内部思考。
- 事实记忆不随圈数变化：知识存在 FFN 里，多跑几遍也不会多记住或少记住。**循环提升的是推理，不是知识**。
- 题外话：如果 GPT-6 等闭源模型也用了循环、靠思考档位控制圈数，那每个档位训练得是否一样充分？可能只有最高档效果最好。

### 5. Sam 的实测（HP ZGX Fury，SGLang 启动时就要定圈数，所以开了 5 个实例）
- 激活参数：1 圈 3.4B，5 圈 7.4B，所以 5 圈的速度大约只有 1 圈的三分之一。
- 简单题（天为什么是蓝的）：1 圈输出的思考 token 明显更多。5 圈的表现常常和 3 圈差不多，因为 5 圈训练得少。
- ARC-AGI 类题：1 圈、2 圈答错（分别用了 3800 和 2000 token），3 圈开始答对，而且 token 更少。
- AIME 数学题：1 圈、2 圈、4 圈撞上 token 上限没做出来，3 圈和 5 圈答对。
- 生成类任务（《星夜》网页、分账 App）：不同圈数做出来的设计风格差异很大，但很难说哪个更好。额外的圈数主要对需要深度推理的任务有用。

### 6. 结论：还不是 Qwen 杀手
- 实际使用中，它不像 Qwen 3.8 27B 那样主动调用工具、执行指令。它更追求深入理解，但更不愿意直接动手改东西。
- 社区建议：用它做**规划、诊断、代码审查**，把执行交给 Qwen 3.8 27B 或更小的 agentic 模型。
- 运行建议：尽量用 SGLang 或 vLLM 跑原生权重。循环模型怎么量化还没有共识，早期的 llama.cpp 构建和量化版本出现过循环相关的问题。
- 如果你跑 Qwen 3.8 27B 吃力或者很慢，但内存够，值得试试。最大的看点是新架构的首批实际本地落地，Qwen 4 也快发布了。

## 提到的工具/链接
- 官方博客：https://thinkingmachines.ai/news/inkling-2-mini/
- Hugging Face：https://huggingface.co/thinkingmachines/Inkling-2-Mini
- 对比模型：Qwen 3.8 27B、Gemma 4 31B、Nemotron 3.5 Super VL、NVIDIA Dori 4B
- Artificial Analysis Intelligence Index、GPQA Diamond、ARC-AGI、AIME
- SGLang、vLLM、llama.cpp
- 演示硬件：HP ZGX Fury
