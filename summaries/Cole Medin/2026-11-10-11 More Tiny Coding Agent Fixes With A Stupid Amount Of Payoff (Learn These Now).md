# 11 More Tiny Coding Agent Fixes With A Stupid Amount Of Payoff (Learn These Now)

- 视频链接：https://www.youtube.com/watch?v=hMEQ4rdaOLw
- 频道：Cole Medin
- 发布日期：2026-11-10
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/hMEQ4rdaOLw.txt](../../txt/hMEQ4rdaOLw.txt)

## 一句话概述
针对 AI 编码中最常见的 11 个烦恼，给出简单但收益大的解法：基本都是"向 Agent 描述问题，并和它一起修改自己的 AI 层（skills / rules / hooks）"。

## 核心要点
1. **总说"完成了"却有漏洞**：让 Agent 扮演唱反调者（"什么会让它不能工作？和 issue 之间有哪些差距？"），或做一个独立 reviewer skill，用全新上下文评审。
2. **从不证明有效**：要求附带真实命令输出、截图（如用 agent browser CLI 截图并放进 PR 描述）；在 planning skill 里先列出将产出的测试证据。
3. **测试通过但应用其实坏了**：要像用户一样测——用浏览器自动化真实点击；可在 planning skill 加验证规划，或新建 `try it` skill。
4. **无视规则**：绝对不能/必须的规则（如不读 .env、不改某目录迁移文件、用 bun 不用 npm）应转成 **hooks**（唯一的确定性保证）；约定放 rules，大流程放 skills。
5. **规则太多**：全局规则会膨胀、让 Agent 漏看，应定期精简（Cole 提供 ablate AI layer skill 并测试删除后性能）。
6. **越聊越差（context rot）**：每个会话只做小任务；长了就让 Agent 写 handoff.md（做了什么、卡在哪、试过什么），新会话接手。
7. **失去控制感**：定制 planning skill，明确哪些决策 Agent 自己做、哪些必须问你（范围、产品行为、UI），并在计划里列出让你确认。
8. **小需求变大改动**：在 rules/implement skill 里写明要简洁聚焦，不加新抽象、多余文件、未要求的重构。
9. **额度很快用完**：重点管住子代理——明确何时用、用几个、用什么模型（便宜的模型）；dynamic workflows、agent teams 极耗 token。
10. **小改动测试太久**：在 planning 阶段先评估"blast radius"并确定验证等级，可与第 3 条合并（决定测多深 + 测什么）。
11. **爱追支线**：发现的无关问题记到 markdown 或 GitHub issue 留待以后，不要主动让它去找支线，否则会堆出大量不值得处理的条目。

## 提到的工具/链接
- Claude Code / Codex、hooks、skills、CLAUDE.md / AGENTS.md
- agent browser CLI（浏览器自动化截图）
- ablate AI layer skill（Cole 自制）
- Arcade（赞助，MCP runtime，一次登录、逐次调用鉴权与审计，适合长时间自治任务）

## 是否值得细看
值得扫一遍。每条都有章节，可只挑自己遇到的问题看；"hooks 代替规则""handoff 文档""限制子代理"最具即时收益。
