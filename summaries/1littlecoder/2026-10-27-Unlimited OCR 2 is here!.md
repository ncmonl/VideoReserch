# Unlimited OCR 2 is here!

- 视频链接：https://www.youtube.com/watch?v=OneYJJWDnNA
- 频道：1littlecoder
- 发布日期：2026-10-27
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/OneYJJWDnNA.txt](../../txt/OneYJJWDnNA.txt)

## 一句话概述
百度 Unlimited OCR 2 引入稀疏参考滑动窗口注意力（SRSWA），让 OCR 一次读完数百页长文档、KV cache 不随页数增长，作者在 RunPod 4090 上用 Transformers 演示了 13 页 PDF 的解析。

## 核心要点
1. 传统 OCR 逐页识别再拼接，遇到跨页段落就出问题；而让模型一次看多页，注意力和 KV cache 会随页数和输出长度增长。
2. Unlimited OCR 1 的 RSWA（参考滑动窗口注意力）：像抄书一样只看原文和自己刚写的最后几个词，较旧内容“淡忘”，保持 KV cache 很小。
3. Unlimited OCR 2 的 SRSWA（稀疏参考滑动窗口注意力）：每生成一个 token，只从所有页面中选出最相关片段，通过 page gate + token sieve 两步完成；固定工作集仅 512 个 token（16 块 × 32），外加最近输出 128 token 的窗口，不再需要的部分及时释放，计算量不随页数增长。
4. 基准：Marathon Doc Bench 上得分 77，对比 Kimi K3 33.7、Gemini 3.8 Flash 28.6，可处理数百页文档。
5. 演示环境：RunPod 4090（24GB 显存），每小时不到 1 美元；用 Hugging Face Transformers 加载 Baidu unlimited OCR 模型和 tokenizer，PDF 用 PyMuPDF 转页面图片。
6. 两种推理方式：多页 infer（一次请求传入所有页，处理跨页上下文）和单页 model.infer（动态切块，称 Gundam 模式，更省内存）。百度建议仅测试用 Transformers，生产部署用 SGLang。
7. 效果：输出原始 markdown 和解析后文件；表格（如 page 10 的 benchmark 表）被转成 HTML/markdown 表格并核对数值一致；公式（page 6 交叉熵）也还原得比较准确。

## 提到的工具/链接
- Baidu Unlimited OCR 2、RunPod、Hugging Face Transformers、SGLang、PyMuPDF、Jupyter；论文链接及演示 notebook（计划放 GitHub）在描述区

## 是否值得细看
值得一看（约 11 分钟）。需要长 PDF 解析/OCR 的人可以直接照着代码跑；SRSWA 的原理讲得通俗，足够了解思路。
