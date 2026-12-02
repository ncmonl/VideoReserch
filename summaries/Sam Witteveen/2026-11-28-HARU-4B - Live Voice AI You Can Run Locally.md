# HARU-4B - Live Voice AI You Can Run Locally

- 视频链接：https://www.youtube.com/watch?v=rOOG2O3GrpE
- 频道：Sam Witteveen
- 发布日期：2026-11-28
- 字幕：YouTube 原语言英文字幕（en-orig），经 yt-dlp 下载
- 文字稿：[txt/rOOG2O3GrpE.txt](../../txt/rOOG2O3GrpE.txt)

## 一句话概述
日本公司 Higurashi 开源的 Haru-4B（Apache 2.0）是一个能边听边说的全双工语音模型，基于 Qwen 3.5 4B 改造，支持多语言和参考音色克隆，本地 12GB 左右显存就能跑。Sam 对比了它和 Kyutai Moshi 在架构上的三处不同，并现场用《西部世界》Ford 的音色做了对话演示。注意它是 base 模型，不是成品助手。

## 核心要点

### 1. 为什么需要开源全双工语音模型
- Gemini Live、ChatGPT 语音模式这类**双向（Bidi）模型**能随时被打断、随时转向，体验像真的在对话，但它们都是闭源的：只能调别人的 API，不能本地运行，不能微调，还要付费。
- 开发者自己做语音 Agent，通常是 STT → LLM → TTS 的级联方案，像对讲机一样一来一回，打断以后容易出问题，记忆也会乱。
- 之前的开源方案 Kyutai Moshi 只支持英语、只有两个固定合成音色、不好微调，本地需要约 24GB 显存，长对话还容易跑题。

### 2. Haru-4B 是什么
- 全双工：双方可以同时说话，模型每时每刻都要决定继续听、插话，还是只给一句附和（backchannel）。
- 不是 Moshi 的微调版，而是基于 **Qwen 3.5 4B** 全新设计。加上音频部分后实际接近 5B。
- 预训练用了 4000 多万小时音频，覆盖 160 多种语言，其中 9 种主力支持（英、日、中、韩等）。
- 是 **base 模型**，定位是研究和微调的起点，不是打磨好的助手。

### 3. 和 Moshi 的三个架构差异
1. **音频表示**：Moshi 用 Mimi codec 把音频变成离散 token，每帧一叠码本，约 12.5 帧/秒；Haru 用微软 **VibeVoice 声学 tokenizer** 把音频变成连续向量，每帧 64 个数，约 7.5 帧/秒。
2. **音频生成**：Moshi 用一个小的 depth transformer 预测每帧的码本 token；Haru 去掉了它，只用一个 4 层 MLP 头一步生成每个音频帧。
3. **骨干 LLM**：Moshi 基于 Kyutai 自家偏英语的 Helium；Haru 基于天生多语言的 Qwen 3.5 4B，语言表示更好。

### 4. 怎么试、怎么跑
- 官方提供一个可以直接拨打的日本电话号码，Hugging Face 上也有 demo。
- 官方仓库有三种运行方式：PyTorch + Web demo、MLX + 原生 Mac 应用、vLLM Omni 插件（用于服务化部署）。
- PyTorch 版官方说需要约 12GB 显存，实际可能要更多一些。
- **社区最流行的是 speech.cpp 的 GGUF 量化版**，不能用 llama.cpp、LM Studio、Ollama 加载。社区经验是 8-bit 是底线，4-bit 会出现奇怪的标点和多余字符。以后可能会有混合精度的动态量化版。
- 社区在发布后几周内已经有不少移植、量化和微调工作。

### 5. Demo（Dell Pro Max T2 + RTX Pro 6000）
- Web demo 里可以设置语言、角色名、性别、是否允许 backchannel（插话或附和）、人设，并上传一段参考音色（演示用了约 15 秒的 Ford 片段）。
- **classifier-free guidance** 是关键参数：调高后声音更像目标人物，但更容易丢失思路；调低后更自然，但角色感变弱。
  - 高 guidance 下的 Ford：能接住打断，讲西部世界、Android 接待员，但会胡说八道，比如自称"生在月球""大约 100 岁"。
  - 低 guidance 下：连"我是 Ford"都会否认，对话松散。
- 能看出它确实可以边听边说、被打断后接话，但作为 base 模型，内容质量有限。

### 6. 结论
- 最值得关注的是它的构建方式（用现成的文本 LLM 改造成全双工语音模型），以及社区跟进的速度。
- 能完全本地运行的高质量双向语音模型，会彻底改变很多应用的交互体验。

## 提到的工具/链接
- Haru-4B 博客：https://blog.higurashi.ai/melte/haru4b/
- Hugging Face：https://huggingface.co/higurashi-ai/Haru-4B
- 社区 GGUF：https://huggingface.co/sakasegawa/Haru-4B-GGUF
- Kyutai Moshi / Mimi codec / Helium、微软 VibeVoice 声学 tokenizer、Qwen 3.5 4B
- speech.cpp、vLLM Omni、MLX、PyTorch
- 对比的闭源产品：Gemini Live、ChatGPT 语音模式
