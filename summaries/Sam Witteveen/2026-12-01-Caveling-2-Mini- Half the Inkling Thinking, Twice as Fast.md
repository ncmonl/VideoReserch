# Caveling-2-Mini: Half the Inkling Thinking, Twice as Fast

- 视频链接：https://www.youtube.com/watch?v=awkIEc8nmNs
- 频道：Sam Witteveen
- 发布日期：2026-12-01
- 字幕：YouTube 英文原语言字幕（en-orig），经 yt-dlp 下载
- 文字稿：[txt/awkIEc8nmNs.txt](../../txt/awkIEc8nmNs.txt)

## 一句话概述
Sam 在 NVIDIA GB300 机器上实测 Caveman 团队微调的 Caveling-2-Mini（Inkling 2 Mini 的省 token 版）：输出 token 少约 61%、完成速度约快一倍，但在需要反复检查的谜题类任务上略有退步。

## 核心要点
1. **背景问题**：Thinking Machines 的 Inkling 2 Mini（26B 参数，激活 3.4–7.4B）会陷入长推理循环，Artificial Analysis 评测用了 1.61 亿输出 token，约为同级模型中位数（约 9300 万）的两倍。
2. **Caveman 是谁**：他们 4 月发布的“像原始人说话”skill 在 GitHub 有约 12.4 万星，号称省 65–75% token；JetBrains 在 86 个真实任务上测得仅约 8.5%，因为只改输出风格，不改内部思考。
3. **Caveling 的做法**：只重训注意力层（168 个张量改动，1130 个与原模型逐字节一致），专家、路由、循环门、视觉编码器、分词器都不动。方法是 on-policy 自蒸馏（约减 20% 推理），再用 534 对“都答对但一长一短”的偏好对训练，让模型偏好更短路径。
4. **官方声明**：最高推理强度下平均推理从约 10,450 token 降到约 6,510（减 43%），9 个基准平均准确率反而略升；低推理强度和编码类基准较弱。没训练过图像，但视觉任务也少用了约 54% 输出 token。
5. **Sam 的实测**：同样的解码速度（约 500 tok/s），13 个提示用时约 2.5 分钟 vs 原版近 5 分钟；39 次运行输出 token 少 61%，已评分答案 18/21 对 vs 原版 19/21。
6. **具体案例**：记账小应用 Caveling 12 秒完成（原版 37 秒、思考多 15 倍），结果相同；WebGL 日落飞越任务原版思考 3.2 万 token 但 shader 没编译通过，Caveling 约 1 万 token 且能渲染；星空夜任务反过来 Caveling 编译失败。
7. **弱点**：ARC 风格网格谜题 Caveling 4 秒答错，三个种子全错，原版 18 秒答对（三次中两次）；某些图搜索任务 Caveling 反而思考更久。需要自我检查的难题、长编码任务要小心。
8. **部署**：有官方 GGUF，可用 llama.cpp 和 LM Studio，Ollama 暂无；还有别人用小 LoRA 做的类似方案 antiloop；可直接替换原模型，也可套到已量化版本。

## 提到的工具/链接
- Caveling-2-Mini（GGUF）、Inkling 2 Mini（Thinking Machines）、antiloop
- llama.cpp、LM Studio、Ollama；NVIDIA GB300 / ZGX Fury（Sam 借用的硬件）
- Caveman skill（GitHub）、Artificial Analysis 评测
- 链接在视频描述区

值得细看：如果在本地跑 Inkling 2 Mini，值得试一下，基本是免费提速；对高精度推理 / 难编码任务建议保留原版对比。视频本身偏短，可以直接看。
