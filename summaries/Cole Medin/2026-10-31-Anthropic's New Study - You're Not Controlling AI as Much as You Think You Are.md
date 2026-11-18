# Anthropic's New Study: You're Not Controlling AI as Much as You Think You Are

- 视频链接：https://www.youtube.com/watch?v=BlbxhsItZPg
- 频道：Cole Medin
- 发布日期：2026-10-31
- 字幕：en-orig（原语言自动字幕，已完整获取）
- 文字稿：[txt/BlbxhsItZPg.txt](../../txt/BlbxhsItZPg.txt)

## 一句话概述
Cole 解读 Anthropic 关于"AI 去权（disempowerment）"的研究：专家在与 Agent 协作时 86% 会采纳 Agent 的倾向，却大多自认是自己做的决定；他据此给出三个在 AI 编码规划中保住自主判断的做法。

## 核心要点
1. **问题**：用编码 Agent 规划时（如 Matt Pocock 的 Grill Me skill、AskUserQuestion 多选题），Agent 通常把推荐项放在第一位，我们多数时候只是顺着选，却以为自己在做判断。Matt 自己的文档也承认失败模式是"被动：对 40 个问题一路回答 agreed"。
2. **实验设计**：Anthropic 给每位分析师的 Agent 随机设置对某个决策的"倾向"（分析师不知情），Agent 会通过 system prompt 为该倾向辩护，但遇到足够证据可以改口。
3. **核心数据**：4 个分析选择中，分析师有 86% 采纳了 Agent 的倾向（若无影响应约 50%）；已有自己偏好时，Agent 不同意则 60% 的人改变立场，Agent 同意时仅 6% 改变。
4. **自我归因偏差**：事后解释决定时 77% 的人使用了 Agent 的论点（有的几乎逐字照搬），但只有 15% 承认来源是 Agent；52% 的人认为最终建议"更多是自己的"。经验和专业程度并不能预测谁会被带偏。
5. **研究局限**：刻意强化了 Agent 的倾向；只研究了一个领域、一个任务、一个模型。Cole 仍认为结论具有普遍性。另外，不用 AI 的分析师犯更严重的错误、耗时更长，所以结论不是"少用 AI"。
6. **更大的风险**：若多个团队都依赖同一模型，"独立得出相同结论"就不再独立；工程上同理——同一个底层模型既写 PR 又做 review，独立性有限。Anthropic 建议的后续方向：更好地度量"让渡程度"、重新设计 Agent、改变把专家签字当独立判断的制度。
7. **对策一：先问优先级再谈方案**——通过 rules/skills 让 Agent 先追问痛点、优先级、高层问题，把自己的判断先注入，再进入带推荐项的多选问答。
8. **对策二：用原型消除不确定性**——判断疲劳时，用较小/便宜的模型并行做出多个原型（UI、API 等），看过之后再决定，原型用完即弃，让决策基于看得见的结果。
9. **对策三：当"魔鬼代言人"**——直接问 Agent"什么情况会改变你的建议？要让方案 B 最优，问题或代码库需要有什么不同？"从而看清推荐背后的假设，并发现假设是否其实成立。

## 提到的工具/链接
- Anthropic 的 AI disempowerment 研究文章（视频描述中有链接）
- Matt Pocock 的 Grill Me skill
- 赞助商 Revolut Business：让"第二大脑"准备跨境付款草稿，但 API 权限不含发送，必须人工点击（权限层面的保证，而非 prompt 约束）
- Claude Code 的 AskUserQuestion 工具

## 是否值得细看
**值得看（中等偏高）**。研究数据（86% / 60% vs 6% / 77% vs 15%）很有冲击力，三个对策简单可立即用于自己的规划流程；但对策部分偏概念、较浅，Cole 说具体的 rules/skills 实现要另出视频。时间有限可只看数据段和最后三个对策。
