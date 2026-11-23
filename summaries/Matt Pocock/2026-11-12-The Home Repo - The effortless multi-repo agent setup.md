# The Home Repo: The effortless multi-repo agent setup

- 视频链接：https://www.youtube.com/watch?v=hWe-j78vNpc
- 频道：Matt Pocock
- 发布日期：2026-11-12
- 字幕：YouTube 原语言英文字幕（en-orig）
- 文字稿：[txt/hWe-j78vNpc.txt](../../txt/hWe-j78vNpc.txt)

## 一句话概述
提出 "Home Repo" 模式：用一个专门的仓库存放所有 skills、steering 文件、wiki 和工具，agent 总是在这里启动，再去操作其他多个仓库。

## 核心要点
1. **痛点**：多仓库组织中，skills、工具、AGENTS.md 复制到每个仓库难以同步；放用户目录又不可见、不会更新，且用户目录应留给个人偏好。
2. **方案**：agent 永远在 home repo 内运行，home repo 就是普通仓库，可以通过路径访问并修改 storefront、payments API 等其他仓库，各仓库各自提 PR。
3. **内容**：`.claude/skills` 里的私有 skills、版本化的 settings.json（可在全组织同步）、CLAUDE.md/AGENTS.md、wiki、自定义工具。
4. **仓库导航**：在 AGENTS.md 里列出每个仓库的路径和用途；新机器上如果仓库不存在，agent 会自动 clone；多个 agent 并行时用 worktree，几乎零配置。新增仓库只需编辑 AGENTS.md。
5. **规模**：适合 20–40 个仓库；到 400 个需要渐进披露（按前端/后端/内部工具分组再链接）。
6. **与 monorepo 的关系**：Matt 本人喜欢 monorepo（曾在 Vercel 做 Turborepo DevRel），能合并就合并；但因公开/私有混合、组织政治等原因往往做不到，此时用 home repo。
7. **个人 wiki + 工具**：他的 home repo 就是个人 wiki（Karpathy 风格的 LLM Wiki），还集成了 Gmail、Slack、Discord、YouTube、GitHub、Google Calendar、AI Hero、Cold Turkey 等 CLI 工具，使 agent 能"在 Discord 查消息 → 去仓库改代码 → 用 CVM skill 编辑课程"一气呵成。
8. **上手方式**：他写了一篇 "home repo pattern" 文章，附有提示词，让 agent 访谈你并帮你把内容迁移到 home repo。

## 提到的工具/链接
- Claude Code、AGENTS.md / CLAUDE.md、git worktree、Sandcastle 仓库
- Karpathy 式 LLM Wiki、Turborepo
- "The home repo pattern" 文章（链接在视频描述中）、AI Coding Crash Course
- 值得细看程度：**值得看**——篇幅短（约 10 分钟），对管理多仓库 agent 环境的团队很实用。
