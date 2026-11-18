# ZGX Fury - How Fast Can it Go?

- 视频链接：https://www.youtube.com/watch?v=JVu2KicZACg
- 频道：Sam Witteveen
- 发布日期：2026-11-16
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/JVu2KicZACg.txt](../../txt/JVu2KicZACg.txt)

## 一句话概述
（HP/NVIDIA 赞助）借 HP ZGX Fury 工作站讲清本地推理原理：模型能否装下、为什么有的快有的慢、并发与智能体对速度的要求，并演示断网跑多代理、本地多模态 RAG 和视频生成。

## 核心要点
1. 内存估算：参数量(B)×每权重位数/8 = GB；NVFP4 实际约 4.5 bit，约等于参数 B 数×0.56，如 100B 模型约 56GB。机器有 252GB HBM（7.1TB/s）和 496GB 统一内存（约 396GB/s），“能装下”通常指能放进 HBM；还要为 KV cache 预留空间，多模型时显存占比之和要略小于 1。
2. 速度原理：prefill 是算力受限，decode 是显存带宽受限。GB10 类机器带宽仅约 270GB/s，decode 慢；Fury 带宽高得多。理论上限≈带宽/激活权重字节数，如 GLM 5.3 Flash（18B 激活）理论约 700 tok/s，单用户实测约 225，投机解码可到约 283。
3. 并发：GLM 5.3 Flash 16 并发时每人略低于 80 tok/s、总计超 1200 tok/s；DeepSeek 4 Flash 可服务 54 并发（每人 ≥40 tok/s），Nemotron 3 Nano 可达 188 并发；提示长度（测试用 8K）对结果影响很大。
4. 智能体要比聊天快得多：聊天 30 tok/s 够用，但智能体一步生成 3000 token 要近 2 分钟，40 步就超一小时；他建议智能体场景至少选能提供约 80 tok/s 的模型，子代理并行时更是如此。
5. MoE vs 稠密：65B 稠密模型每 token 读全部权重（上限约 200 tok/s），比 320B 总参但仅 18B 激活的 GLM 5.3 Flash 还慢；代价是 MoE 全部权重仍需常驻内存。DeepSeek 4.1 Flash 的 NVFP4 约 420GB 放不下，1-bit Unsloth 量化版可放入 HBM 且约 80 tok/s，质量出乎意料；两台机器高速互联可跑到单用户 441 tok/s。
6. 断网演示：拔掉网线，多个代理使用 DeepSeek harness 在本机跑，不同模型分给子代理；代理是 prefill 重的负载，每轮重发整个对话，所以前缀缓存命中率很关键（vLLM/SGLang）。适用于网络安全应急响应和完全隐私场景。
7. 本地多模态 RAG：EmbeddingGemma 2 做文本/图像/视频/音频嵌入，VLM/OCR 模型读扫描件和表格，LLM 作主模型，仍有余量留给 KV cache；Nemotron 3.5 Transcribe 转写达到 410 倍实时，含说话人分离与翻译。
8. 生成式任务：扩散模型是算力受限；可运行 LTX 2.3/2.5、MiniMax H3 视频模型及图像、音乐模型，720p 片段几十秒生成，并可用一个微调的 LLM 做提示词改写；下期预告训练/微调（含 RL 环境、on-policy 蒸馏）。

## 提到的工具/链接
- HP ZGX Fury、NVFP4、vLLM、SGLang、GLM 5.3 Flash、DeepSeek 4(.1) Flash、Qwen 3.8 Flash Next、Nemotron 3 Nano / 3.5 Super VL / 3.5 Transcribe、EmbeddingGemma 2、Unsloth 量化、LTX 2.3/2.5、MiniMax H3、DeepSeek harness

## 是否值得细看
值得（尤其前半段）。本地推理的显存估算、decode 带宽公式、并发与智能体速度门槛可直接套用到其它硬件，约 20 分钟；后面的硬件演示偏广告，可快速浏览。
