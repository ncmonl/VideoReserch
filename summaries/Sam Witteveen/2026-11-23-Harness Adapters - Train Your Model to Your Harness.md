# Harness Adapters - Train Your Model to Your Harness

- 视频链接：https://www.youtube.com/watch?v=4nnFw0TPDKM
- 频道：Sam Witteveen
- 发布日期：2026-11-23
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/4nnFw0TPDKM.txt](../../txt/4nnFw0TPDKM.txt)

## 一句话概述
Hugging Face 为 Qwen 3.8 27B 针对 Pi、Hermes agent、Open Code 三个开源 harness 各训练了一个 RL 的 LoRA “harness adapter”，让开源模型也能像闭源实验室那样做到模型与 harness 协同调优。

## 核心要点
1. 背景：闭源实验室（Anthropic、OpenAI、DeepSeek、Microsoft 等）越来越多地把模型和 harness 一起调；同一模型同样权重，在不同 harness 下可以得 62% 对 33%，而开源模型接入开源 harness 时没人专门为此训练。
2. 效果：Pi 在困难的 SWE-Bench Pro 上从 40% 升到 64%，Terminal Bench 2.1 从 40 到 56；Hermes 29→43（SWE Pro）、45→59（Terminal Bench）；Open Code 35→51、48→52。各 harness 起点不同，只应在同一 harness 内比较。
3. 更少 token：Pi 下 Terminal Bench 2.1 基础模型得 39%、每任务约 2900 token，加 adapter 后约 55%、约 1500 token；双方都能解的任务上，adapter 少用 53%–72% 的工具调用，对本地低速推理或按工具调用计费都很划算。
4. 增益来源：模型推理更少、调用工具更少、首次就更常选对工具调用；训练曲线显示训练任务正确率大体持平、rollout 明显变短。Sam 认为一大块增益是“别过度思考、别滥用工具”，而不是真正学会了 harness，建议与 thinking cap 等缩短推理的微调对比。
5. 方法：adapter 是冻结模型之上的小 LoRA，在真实 harness 里做 RL——harness 原样放进 Docker 沙箱，中间加代理记录模型生成的精确 token 再交给 vLLM 和训练器；基于 Terminal Bench 团队的 Harbor 框架，hugging 自己做了 OpenEnv 集成，用 TRL 的 async GRPO 训练。
6. 任务数据：注入 bug 的 Python/Go 仓库、真实 GitHub issue、由合并 PR 生成的任务；让基础模型对每个任务多次尝试，剔除总是做对或总是做不对的，只留“有时做对”的；奖励是验证器判定通过加少量“少调用工具”的奖励。
7. 算力：每个 adapter 用两块 B200（一块跑 vLLM、一块训练），远小于前沿实验室预算，团队可复现；三个 adapter 还合并成一个 super adapter，6 个 harness/基准组合平均从 39.5% 到 49%，适合用于其他 harness。
8. 迁移性：Pi 的 adapter 用在 Open Code 下得 54%，基础模型 44.8%，Open Code 专属 adapter 仅 52.4%，说明跨 harness 也有效。局限：思考开/关会有差异（作者自己指出），Terminal Bench 4 无数据。

## 提到的工具/链接
- Hugging Face 博客与 adapter 权重（链接在描述区）、Qwen 3.8 27B、Pi、Hermes agent、Open Code、Harbor、OpenEnv、TRL（async GRPO）、vLLM、Terminal Bench、SWE-Bench Pro、thinking cap；此前视频涉及 Microsoft Ignite 和 DeepSeek harness

## 是否值得细看
值得。用开源模型 + 开源 harness 做团队落地，或想自己做垂直 harness 的 RL 微调的人应看原博客；只想了解结论可看要点 2–4、7。
