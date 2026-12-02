# Building the Claude API for the frontier

- 视频链接：https://www.youtube.com/watch?v=p2xvJAbF-i4
- 频道：Claude
- 发布日期：2026-11-12
- 字幕：YouTube 原语言英文字幕（en-orig），经 yt-dlp 下载（自动字幕中 Claude 常被误识别为 "Cloud"）
- 文字稿：[txt/p2xvJAbF-i4.txt](../../txt/p2xvJAbF-i4.txt)

## 一句话概述

Claude 平台团队的两位成员对谈 Messages API 的设计思路：如何选择暴露哪些“旋钮”、如何在快速迭代中处理版本迁移、为什么 prompt caching 是首要的降本手段，以及安全分级（Mythos 与 Fable）与防蒸馏措施。

## 核心要点

1. **Messages API 是整个平台的基石**：结构是 user/assistant 轮次加中间的 tool call，可以从零搭建任何应用；在此之上 Anthropic 内置了带有明确倾向的默认值，直接复制文档里最基础的请求就能得到团队认为最佳的开箱体验。
2. **旋钮（knob）能做到提示词做不到的事**：例如 effort 参数，同一个模型在高/低 effort 下表现像两个不同的模型；此外还有 thinking 控制、服务端工具等。哪些功能进 API，来自研究员的新发现（如 computer use）和客户需求反向推动研究这两条路径。
3. **可以在对话中途改 effort 和 system prompt 而不破坏 prompt cache**：以往改这两项会让缓存失效，对用户是“deal breaker”；比如 agent 流程前面用高 effort、后面一步变简单时可以降 effort 省钱。
4. **Prompt caching 是第一降本杠杆**：对 agentic 场景（后一次请求只是在前一次基础上追加）尤其有效；销售团队与客户沟通时第一个问题就是缓存率，目标是做到 90% 左右。
5. **关注“每任务成本”和“每 token 智能”而非单纯“每 token 单价”**：更强的模型单价更高，但完成同一任务用的 token 更少，甚至能解决之前解决不了的任务；反过来，随着模型进步，原本必须用最强模型的任务也许可以降级到更小的模型。结论是要靠自己的 eval 验证。
6. **版本迁移靠“模型字符串即版本”+ 渐进弃用**：新增能力不会有人抱怨，弃用才痛苦。例如从 extended thinking 切到 adaptive thinking 时，保留了切回旧模式的开关和 beta header，给开发者缓冲期；但模型不再针对旧方式训练后最终仍需硬弃用。
7. **每次模型升级都应重新评估自己的 harness**：模型变强后，原先为弥补模型弱点而写的 harness 部分可能反而成为限制；升级也是检验能否获得更好缓存、更低成本的时机。
8. **安全与可访问性的平衡**：所有模型都跑分类器防滥用；Mythos 与 Fable 是同一套权重，区别在于通过 KYC 的用户可获得网络安全等方面更宽松的访问，而 Fable 面向未经 KYC 的用户。近期上线的 thinking 保护是为防止蒸馏（被蒸馏出的无防护模型流入外界很危险），并已在文档中公开说明。
9. **团队方法论**：上线的每个功能背后有约 10 个内部实验变体，决策高度数据驱动；评测集会饱和，需要不断加难；新模型出来时会重测之前“差一点没达标”而未上线的功能。Claude Managed Agents 就是构建在 Messages API 之上的，两者共享同样的经验与能力。

## 提到的工具/链接

- Messages API、Claude Managed Agents、Claude Code、Claude.ai
- API 功能：effort、adaptive thinking / extended thinking、prompt caching、beta headers、客户端工具（bash 工具、text editor 工具、computer use）
- 模型：Fable 5、Opus 5、Sonnet、Haiku、Mythos
- 无外部链接

**是否值得细看**：值得浏览。偏访谈式、信息密度中等，没有代码演示；对用 Claude API 构建产品的开发者，关于 prompt caching、中途改 effort 不破坏缓存、迁移与 eval 的观点最有参考价值。可只看前半段与缓存/成本部分。
