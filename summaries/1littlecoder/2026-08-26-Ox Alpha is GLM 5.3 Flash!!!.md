# Ox Alpha is GLM 5.3 Flash!!!

- 视频链接：https://www.youtube.com/watch?v=z5kTYaOk_Sg
- 频道：1littlecoder
- 发布日期：2026-08-26
- 字幕：en-orig（原语言自动字幕，已完整获取）
- 文字稿：[txt/z5kTYaOk_Sg.txt](../../txt/z5kTYaOk_Sg.txt)

## 一句话概述
此前热议的隐身模型 Ox Alpha 被证实是智谱 Z.AI 发布的 GLM 5.3 Flash：原生多模态、100 万上下文、MIT 许可的 MoE 开放权重模型，编码/Agent 基准接近闭源中高档模型，价格便宜很多，但思考 token 偏多。

## 核心要点
1. **规格**：320B 总参数 / 18B 激活参数的 MoE；原生多模态（可看图，对带视觉验证的编码 Agent 很有用）；1M token 上下文，减少上下文压缩；MIT 许可，Hugging Face 可下载，已支持 SGLang、vLLM。
2. **对比前代**：超过 GLM 5.2，同样的真实负载约十分之一价格（$10 vs $1）；官方称接近 Claude Opus 4.8 的编码与 Agent 基准。
3. **基准数据**：Deep Sweep 63%（Opus 4.8 为 58%，GPT 5.6 Terra 为 69%，传闻的 80% 不实）；Terminal Bench 84%；Agent's Last Exam 26%；视觉基准也不错。博主定位为约等于 GPT 5.6 Luna 以上、接近"Sonnet 档"，是目前最佳中国模型之一。
4. **性价比**：在 artificial analysis 的智能-成本图中处于"高性能低成本"象限，优于 GPT 5.6 Luna；但当前价格含折扣，待各推理服务商接入后才有真实价格。
5. **主要缺点**：思考 token 多、容易陷入"thinking doom loop"，长任务耗时长、消耗 token 比同级模型多；博主提醒"便宜模型省钱"的说法忽略了任务完成度和 token 消耗。
6. **规模化服务能力**：OpenCode 上线时称日处理 100 万亿 token，Hermes agent、Cline 等也已接入——博主认为训练之外，大规模推理服务能力才是智谱的看点（背景是美国 GPU 出口限制）。
7. 博主认为 Gemini 3.7 Flash 仍是综合成本/性能最佳的视觉模型，GLM 5.3 Flash 在挑战这一位置；遗憾官方没和 Gemini 3.5 Pro 比；后续可能做对比视频。

## 提到的工具/链接
- z.ai、Hugging Face（GLM 5.3 Flash）
- OpenCode、Hermes agent、Cline
- SGLang、vLLM
- artificial analysis、Deep Sweep、Terminal Bench
- 对比模型：GLM 5.2、DeepSeek V4 vision、Claude Opus 4.8、GPT 5.6 系列（Luna/Terra/Sol）、Gemini 3.7 Flash、Grok 4.5

## 是否值得细看
值得看（偏模型选型）。关注开放权重模型或需要便宜编码 Agent 后端的人，建议至少看基准与"thinking token 过多"的警告部分。
