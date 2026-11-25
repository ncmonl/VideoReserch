# GB300 Train Your Own AI - No Cloud Needed

- 视频链接：https://www.youtube.com/watch?v=4MVd6DYZGO0
- 频道：Sam Witteveen
- 发布日期：2026-11-24
- 字幕：YouTube 原语言英文字幕（en-orig），经 yt-dlp 下载
- 文字稿：[txt/4MVd6DYZGO0.txt](../../txt/4MVd6DYZGO0.txt)

## 一句话概述
Sam Witteveen 在 HP ZGX Fury（NVIDIA GB300）上，用一台本地机器演示从 LoRA 微调、多 LoRA 服务、小模型路由、剪枝/蒸馏/NVFP4 量化、GRPO 强化学习，到从零预训练 GPT-2 级模型的完整流程（HP/NVIDIA 赞助）。

## 核心要点
1. **为什么本地训练**：隐私（数据进入权重，合同/客户记录不宜上云）、成本（小模型在特定任务上可媲美大模型且无按 token 计费）、控制（不被供应商弃用/更新模型打乱）。
2. **显存估算**：全量微调（Adam 混合精度）约 16 字节/参数，27B 模型约 430GB；LoRA 冻结基座、只训练 <1% 参数，显存基本等于冻结模型本身。27B 的 BF16 约 54GB，可直接用 BF16 LoRA 而不必 QLoRA；120B（Nemotron Super）用 4-bit QLoRA 约 60–70GB 也能在单机微调（用 Unsloth + TRL）。
3. **训练数据**：一是 agent 轨迹（筛选成功的 Frontier API 调用轨迹，让本地模型学会你的工具、schema、流程）；二是内部资料（帮助中心、历史工单、政策文档转成指令-回答对）。用商业 API 输出做训练需先查服务条款。
4. **LoRA 教行为，RAG 给事实**：LoRA 适合语气、格式、工具调用方式，不适合灌入产品目录或价格等易变知识；实践中两者结合。
5. **多 LoRA 服务**：一个 54GB 基座 + 5 个几百 MB 的适配器（客服、RAG 问答、做 PPT、写 SQL、法务），用 vLLM 同时服务并批处理，相比 5 个完整模型（约 270GB）省得多；各团队各自拥有适配器和数据，可独立夜间重训。
6. **小模型路由**：微调 Gemma 270M 做分类决策（计费/技术/退款/转人工），决定请求发给哪个适配器；也可用于文档分类、PII 检测、判断请求走本地还是云端。训练很快，可多轮迭代并用自有 eval 对比。
7. **压缩部署**：用 NVIDIA Model Optimizer 对自有数据做 NVFP4 量化（用训练数据/工单做校准以保住业务精度），可先用 Minitron 剪枝（有质量损失）、再蒸馏（教师与学生可同机）；Blackwell 对 NVFP4 有硬件支持。
8. **强化学习（GRPO, TRL）**：rollout 与训练同机进行；奖励用可验证项（工具调用正确、格式正确、政策遵守）；要防 reward hacking（例如“一律退款”刷高解决率），采用 奖励 = 任务分 − λ×伤害分，伤害分由另一个小分类模型打分，并定期用大模型做抽查。
9. **从零预训练**：基于 Karpathy nanochat 分支训练 20 层、约 9 亿参数的 GPT-2 级模型，5.2B tokens，预训练 5 小时 40 分（约 29 万 tokens/s），全流程约 8.5 小时，峰值显存约 135GB，CORE 得分约 0.25（GPT-2 1.5B 约 0.26）；试验 UL2 式去噪预训练，结果略差。

## 提到的工具/链接
- HP ZGX Fury（NVIDIA GB300）、HP ZRT 命令行工具
- Unsloth、TRL（SFT / GRPO）、vLLM（多 LoRA 服务）
- NVIDIA Model Optimizer、Minitron（剪枝）、NVFP4
- Qwen 3.x 27B、Nemotron Super 120B、Gemma 270M
- Karpathy nanochat
- 前作：Fury 简介 https://youtu.be/lEFFa0Z5BIE ；推理视频 https://youtu.be/JVu2KicZACg

**是否值得细看**：值得，尤其是想了解本地微调全流程（显存估算、多 LoRA、路由、RL 防奖励作弊）的人。硬件部分是赞助内容，但方法论与具体硬件基本无关；想看小模型路由训练可等作者后续视频。
