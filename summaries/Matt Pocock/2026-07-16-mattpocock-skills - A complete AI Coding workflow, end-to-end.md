# mattpocock/skills: A complete AI Coding workflow, end-to-end

- 视频链接：https://www.youtube.com/watch?v=M6mYodf0dJM
- 频道：Matt Pocock
- 发布日期：2026-07-16
- 字幕：YouTube 原语言英文字幕（en-orig）
- 文字稿：[txt/M6mYodf0dJM.txt](../../txt/M6mYodf0dJM.txt)

## 一句话概述
Matt Pocock 首次为自己的 skills 仓库（16.2 万 star）做完整入门教程：从安装、初始化配置，到 grill-with-docs → to-spec → to-tickets → implement（含 code review）的主流程演示。

## 核心要点
1. **安装**：`npx skills@latest add mattpocock/skills`（依赖 Node.js，用 Vercel 的 skills.sh 安装器）。建议只勾选官方 skills，其余是实验性的，可能删除。支持 Cursor、Codex、Claude Code 等多种 agent；安装范围团队用 project、个人用 global，推荐 symlink 方式。
2. **上下文很轻**：这些 skills 大多是用户手动调用，描述简短，全部安装后只占约 660 token。
3. **初始化 `setup-matt-pocock-skills`**：配置 issue tracker（GitHub / 本地 markdown / Jira / Linear 等，只要告诉 agent 即可适配）、triage 标签（默认即可）、领域文档（绝大多数项目选 single context），并在 CLAUDE.md 中加入指向这些文档的链接。
4. **`ask-matt` skill**：相当于"Matt 本人"，不知道从哪开始时直接问它主流程该怎么走。
5. **主流程**：`grill-with-docs`（访谈你，澄清想法，同时更新 context.md 和 ADR）→ 如果工作量小直接 `implement`；如果需要多 session，则 `to-spec`（把讨论压缩成"终点文档"）→ `to-tickets`（每个 ticket 的大小对应一个 context 窗口/"智能区"）→ 每个 ticket 一个 session 去 `implement`。
6. **Context 管理意识**：他认为 context 超过约 140k token 后质量明显下降，所以按 100k 预算规划任务，ticket 之间要 clear。
7. **implement 内置 code review**：用子 agent 做双轴审查——对照 spec 检查是否满足验收标准，再对照仓库编码规范（没有则用 Fowler 的 code smell）；用子 agent 是因为写代码的 agent 往往对自己写的东西评价过高。
8. **grill 的风格**：不必开 plan mode，回答问题直到双方达成共识；演示中 6 个问题就收敛，通常大任务会有 20 个左右。

## 提到的工具/链接
- mattpocock/skills 仓库、skills.sh（Vercel）、Node.js/npx
- Claude Code、Whisper Flow（语音输入）
- AI Hero CLI（演示用的项目）、Matt 的 newsletter
- 值得细看程度：**值得看**——想使用或理解这套 skills 的人必看的入门教程，约 20 分钟；已熟悉的人可跳过。
