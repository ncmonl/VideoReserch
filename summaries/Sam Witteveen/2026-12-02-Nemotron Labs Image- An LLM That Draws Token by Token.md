# Nemotron Labs Image: An LLM That Draws Token by Token

- 视频链接：https://www.youtube.com/watch?v=P2icDBMbn2g
- 频道：Sam Witteveen
- 发布日期：2026-12-02
- 字幕：YouTube 英文原语言字幕（en-orig），经 yt-dlp 下载
- 文字稿：[txt/P2icDBMbn2g.txt](../../txt/P2icDBMbn2g.txt)

## 一句话概述
Sam 解析 NVIDIA 的研究模型 Nemotron Labs Image：把 Nemotron 3 Nano 的词表换成约 196,560 个"图块 token"，让 LLM 像写文字一样自回归地逐块"写"出图像，没有扩散过程。

## 核心要点
1. **只改了词表**：模型是 Nemotron Labs Image 30B-A3B（总 30B、激活 3B 的 MoE），和 Nemotron 3 Nano 的配置几乎相同（52 层、128 专家），唯一差别是词表从约 13.1 万扩到约 32.7 万，新增的 196,560 个 token 每个对应一种图块。
2. **逐块生成**：1024×1024 图像按 16×16 切成 64×64=4096 个图块，每块一个 token，中间有换行 token；模型从左上角起逐 token 预测，从码本 softmax 采样（建议温度 0.9，加 top-p 和长度上限），最后由类似 ViT 的解码器把 token 转成像素。与 Stable Diffusion、Flux 等从噪声去噪的路线完全不同。
3. **码本是固定的，来自 Leech 格**：不是训练学出来的，而是来自 1960 年代 24 维球体堆积的数学结构，每个球恰好与 196,560 个球相切，每个接触点就是一个图块 token，避免了学习型码本里部分 token 极少使用的问题。
4. **混合架构**：52 层中 23 层是 Mamba、23 层是 MoE、只有 6 层是常规注意力；Mamba 的内存不随序列长度增长，适合 4096 token 的图像序列。
5. **训练**：约 3.74 亿图文对，大部分来自网络，约 4800 万是用 Z-Image 合成的；描述由 Qwen 3.5 写；分阶段 256→512→1024 分辨率训练，最后用视觉语言模型当裁判做 GRPO；约 10% 训练涉及图像编辑，但目前只发布文生图版本。
6. **批量推理几乎免费**：因为就是 token 生成，可像聊天请求一样批处理。在 GB300（HP ZGX Fury）上，4 张图约 20 秒、约 800 token/s；8 张不同提示词不到 30 秒；16 张（约 6.5 万 token）约 40 秒，超过 1700 token/s。图像是从上到下逐行"写"出来的。
7. **效果**：新加坡滨海湾金沙等地标结构基本正确；旅行海报上的两行文字（标题和副标题）拼写正确；黑板价格表大多正确，但没指定的背景文字（如 Hawker 招牌）会乱码或拼错。
8. **定位**：这是研究成果而非最佳图像模型，许可为非商业、仅供评测。完整的 Nemotron Labs Visual 智能体系统（规划、批量生成后挑最佳，类似 Nano Banana Pro 的做法，据 model card 与 GPT Image 2、Nano Banana Pro 比较）尚未发布。Sam 的结论：不同架构（扩散 vs 自回归）都能做同一件事。

## 提到的工具/链接
- NVIDIA Nemotron Labs Image 30B-A3B、Nemotron 3 Nano / Nano Omni、Nemotron Labs Visual（未发布）
- Z-Image、Qwen 3.5（合成数据与字幕）
- 对比：Stable Diffusion、Flux、Qwen Image、PixelCNN、GPT Image 2、Nano Banana Pro
- 描述区有模型、论文和社区移植版链接

值得细看：值得看。思路新（LLM 加固定几何码本做图像），批量吞吐数据具体；不是实用生产工具，结果仅 Sam 个人演示，没有系统评测。
