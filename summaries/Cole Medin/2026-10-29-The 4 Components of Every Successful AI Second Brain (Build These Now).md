# The 4 Components of Every Successful AI Second Brain (Build These Now)

- 视频链接：https://www.youtube.com/watch?v=qIWB1yMsqRo
- 频道：Cole Medin
- 发布日期：2026-10-29
- 字幕：en-orig（原语言自动字幕，已完整获取）
- 文字稿：[txt/qIWB1yMsqRo.txt](../../txt/qIWB1yMsqRo.txt)

## 一句话概述
Cole 用"4 个 C"（Context 上下文、Connections 连接、Capabilities 能力、Cadence 节奏）讲清 AI 第二大脑的基础框架，并为每一项给出一个简单的自测审计方法，强调保持简单、与底层模型/框架无关。

## 核心要点
1. **总原则：别过度复杂化**。第二大脑应像"自己的延伸"，不需要翻查就知道你的业务。他的系统只是"几个工具 + 一个 markdown 文件夹"，却每周节省 25–30 小时（最初约 10 小时）。
2. **4C 框架来自 Nate Herk**，适用于任何底座（Claude Code、Codex、Hermes、OpenClaw、甚至换成 Kimi 测试），关键是上下文，而不是模型。
3. **Context（上下文）**：两层结构——每次会话都加载的核心文件 `soul.md`（行为/风格）、`user.md`（你和业务）、`memory.md`（提炼出的重要记忆），通过 Claude Code hook 注入；底层是 Karpathy 式 LLM Wiki 知识库，每次对话生成摘要进入每日日志，并为每个视频/公司/人维护实体文档。**审计**：新开会话问"我的业务做什么、谁在团队里"，应像队友一样直接回答。
4. **Connections（连接）**：接入工作所在的所有平台（Gmail、Google Calendar、Asana、GitHub、Google Drive、Slack 等），没有 MCP 就让第二大脑自己写小 CLI。他还在 API/MCP 外包了一层 wrapper，精确控制每个集成暴露哪些工具（如只能起草邮件、不能发送）。**审计**：让它做"周一早晨 catch-up"，应能快速汇总优先事项和待回复事项。
5. **Capabilities（能力）**：把你的工作流固化为 skills（编辑视频、做图表、PPT、网页研究、AI 新闻筛选、写脚本、管理收件箱等）。**经验法则：同一流程解释超过 3 次就做成 skill**。**审计**：给一个每周都做的任务的简短指令，应直接产出可用结果，不需要大量澄清或重新发明流程。
6. **用能力清单当回归评测**：换模型（如 Opus 5 → 5.5）或做大改动时，把常用任务（如用 edit video skill 剪一段 3 分钟旧视频）当成 eval suite 跑一遍，避免在真实工作中踩坑。
7. **Cadence（节奏）**：主动式工作。他的"heartbeat"每 30 分钟在云端 VPS（约 $20/月，DigitalOcean/Hostinger）上跑一次，扫描 Asana、Gmail，自动给大量邮件起草回复（每天省 30–60 分钟），并通过 Slack 简报做了什么。**先手动用顺、建立信任，再上调度；必须汇报，不能静默执行**。
8. **用第二大脑改进第二大脑**：每天告诉它"哪里好用/不好用"，一起调整 context 和 skills。起步建议：先写 soul.md/user.md → 建 LLM Wiki → 接几个 MCP → 做 1–2 个最重复的 skill → 最后再加 heartbeat。
9. **技术栈**：Claude Code（曾用 Codex）、Obsidian（含 Excalidraw 插件做图）、OpenRouter（图片与其他模型）、VPS、Slack 远程控制。他提供了免费 GitHub 仓库和一个 skill，可复刻他的系统。

## 提到的工具/链接
- Claude Code、Codex、Obsidian（+ Excalidraw 插件）、OpenRouter、Notion（备选）
- Karpathy LLM Wiki 风格知识库；Nate Herk 的 4C 框架
- 赞助商 Arcade（MCP runtime，8000+ 工具，"tool recommendation"按任务动态推荐工具，避免一次性加载消耗约 175 万 token；每人用自己账号登录，凭据不到模型）
- Hostinger / DigitalOcean（VPS）
- Cole 免费的第二大脑 GitHub 仓库与相关视频（描述中）

## 是否值得细看
**值得看**。框架清晰、每项都带可执行的审计问题，适合搭建或体检自己的 Obsidian + Claude Code 第二大脑；想要具体实现细节需要再看他的仓库和相关视频。
