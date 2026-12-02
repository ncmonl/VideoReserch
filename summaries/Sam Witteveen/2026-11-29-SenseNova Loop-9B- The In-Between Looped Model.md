# SenseNova Loop-9B: The In-Between Looped Model

- 视频链接：https://www.youtube.com/watch?v=UauJ9ELI0xQ
- 频道：Sam Witteveen
- 发布日期：2026-11-29
- 字幕：YouTube 原语言英文字幕（en-orig），经 yt-dlp 下载
- 文字稿：[txt/UauJ9ELI0xQ.txt](../../txt/UauJ9ELI0xQ.txt)

## 一句话概述
商汤的 SenseNova Loop-9B 无论体积还是发布时间，都落在 NVIDIA Dori（4B）和 Inkling 2 Mini（26B）之间，4-bit 量化后 8–16GB 显卡就能跑。它其实是在 Qwen 3.5 9B 上"改装"出来的循环模型。Sam 的实测结论是：思考 token 确实少了，但会陷入重复死循环，整体不如三圈的 Inkling 2 Mini，最大的意义在于证明了**可以给现成模型加装循环**。

## 核心要点

### 1. 基本信息
- Apache 2.0 许可，支持文本和图像输入，思考模式可开可关，上下文 256K（有些地方写 512K，以现在的 README 为准）。
- 正式版于 11 月 17 日发布，比预览版晚约两周半，提升很大：GAIA 从 38 提到 70，Automation Bench 从 14 提到 37，Terminal Bench 从约 40 提到 60。这说明后训练影响巨大，但也可能有刷榜的嫌疑。
- 官方发布了 4-bit AWQ 权重和 GGUF。有些 GGUF 需要用 llama.cpp 的 fork 版本才能跑，LM Studio 和 Ollama 暂时未必支持。

### 2. 硬件需求：真正的"中间档"
- Q4_K_M 约 5.8GB，视觉部分再加不到 1GB；官方 AWQ 权重约 4.9GB。
- 官方说法：64K 上下文配 4-bit KV cache 大约需要 9GB，8-bit KV cache 大约 10GB。8GB 卡勉强能塞下，12GB 卡就很宽裕。
- Hugging Face 上已有 50 多个量化版本（MLX、ROCm 等），GGUF 仓库下载量超过 14 万，说明大家确实想要能装进普通显卡的循环模型。

### 3. 循环结构，以及和 Dori、Inkling 的对比

| | Dori 4B | SenseNova Loop-9B | Inkling 2 Mini |
|---|---|---|---|
| 存储层数 | 36（8 入 + 20 共享 + 8 出） | 32 | 24 |
| 循环方式 | 共享层循环，圈数可调（默认 2） | 第 4–27 层（24 层）固定跑 2 遍 | 中间 12 层跑 3 遍（研究版可设 1–5） |
| 等效层数 | 56 | 56 | 48 |
| 架构 | 稠密 | 稠密，每 token 约 14.6B 计算量 | MoE，激活 3.4–7.4B |

- **MHC（manifold-constrained hyper-connections）**：这个思路来自 DeepSeek。循环内部同时保持两路隐藏状态，用一个"每行每列之和为 1"的小矩阵混合。它可以重新分配信号，但不能整体放大或缩小，用来防止 24 层连续跑两遍时误差不断累积。
- 圈数固定为 2，不能像另外两个模型那样调。
- 内存占用小，但计算量反而比另外两个模型都大。

### 4. 来历：从 Qwen 3.5 9B 改装而来
- config 里的 model type 是 Qwen 3.5 文本模型，层数、hidden size、词表、视觉塔都和 Qwen 3.5 9B 一致。
- 有人在 GitHub issue 里问，官方承认是从 **Qwen 3.5 9B 后训练权重**初始化，再重新训练成中间 24 层跑两遍并加上 MHC。
- 模型卡和发布文章都没提这件事。Sam 认为这不算隐瞒（代码公开，提问也立即回答了），只是营销部门的问题。
- 意义：**可以给现成的 Transformer 加装循环**，而 Dori 和 Inkling 都是从头定制的。Sam 预计 Qwen 4、Gemma、Meta 等都会出循环版本。
- 题外话：Sam 刚从中国回来，听说 DeepSeek 4.1 只是对外版本，内部更强的 4.5 以上版本在等其他中国公司先发布。他强调这只是传闻。

### 5. 官方跑分
- 对比 Qwen 3.8 27B：Automation Bench 持平（36.67），个别项领先约 3 分，其他项落后，有些项甚至不如 Qwen 3.6 27B。
- Sam 的看法：它绝对不是"Qwen 3.8 27B 杀手"，但考虑到体积只有对方的三分之一，表现已经很不错。

### 6. 实测（GB300 上同时跑 Inkling 1/3/5 圈、SenseNova、原版 Qwen 3.5 9B）
- **打分题**：Inkling 3 圈、5 圈和 Qwen 3.5 9B 全对，SenseNova 错 1 题，Inkling 1 圈错 2 题。Qwen 3.5 9B 的表现让人意外地好。
- **速度**：Inkling 3 圈最快跑完全部题目，因为它只激活 7.4B，SenseNova 的计算量大得多。
- **思考效率**：一道简单化学题，Inkling 不到 2 秒，SenseNova 5 秒，Qwen 想了近 7000 token（约 20 倍）。循环的收益可能主要是"用更少 token 得到同样答案"，而不是更聪明。
- **网页生成**：情况反过来。Qwen 约 20 秒出页面，Inkling 约 45 秒，SenseNova 要 2.5 分钟，不过 Inkling 和 SenseNova 的页面质量明显更好。
- **难题（梵高《星夜》动画）**：Inkling 做出来了，质量随圈数变化；Qwen 的 shader 编译失败，黑屏；SenseNova 把同一句话重复了约 1000 遍，根本没写代码。
- **重复死循环**：4 个网页类 prompt 里有 3 个出现思考 token 无限重复（一次多达 65,000 token），调温度也没用，偶尔能跑完，页面也是坏的。

### 7. 适合谁
- 有 8–16GB 显卡、想尝试比 Dori 更强的循环模型、又装不下 Inkling 2 Mini 的人。不过 Inkling 现在也出现了能塞进小显卡的量化版本，质量 Sam 还没试。
- 需要折腾运行工具链，留意 llama.cpp 相关 issue 是否合并；合并后 LM Studio 和 Ollama 应该很快会支持。之后可能还会有 Unsloth、NVIDIA 的量化版。
- Sam 也在征集观众的日常 GPU 型号，考虑以后用更小的显卡做演示。

## 提到的工具/链接
- SenseNova Loop-9B（Hugging Face）：https://huggingface.co/sensenova/SenseNova-Loop-9B
- GitHub：https://github.com/OpenSenseNova/SenseNova-Loop
- 对比模型：NVIDIA Dori 4B、Thinking Machines Inkling 2 Mini、Qwen 3.5 9B、Qwen 3.8 27B、Qwen 3.6 27B
- MHC（manifold-constrained hyper-connections，DeepSeek 的方法）
- llama.cpp、LM Studio、Ollama、MLX、AWQ、GGUF、Unsloth
- 演示硬件：HP ZGX Fury（NVIDIA GB300）
