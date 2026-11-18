# Why I switched to Pi...

- 视频链接：https://www.youtube.com/watch?v=MsPhMhfvgD4
- 频道：AI Jason
- 发布日期：2026-07-14
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/MsPhMhfvgD4.txt](../../txt/MsPhMhfvgD4.txt)

## 一句话概述
讲解 Pi agent（OpenClaw 的底层）为何值得用：它是极简、可被用户或 agent 自己随时改写的 harness，并演示如何写扩展，以及如何基于 Pi 的 SDK 构建本地或 Web 托管的 agent 产品。

## 核心要点
1. 作者观点：Claude Code 与 Codex 已无本质差别，但都无法改动 harness 内部；hooks 只能追加信息，难以改写工具结果。Pi 的理念是“harness 适应用户”。
2. Pi 默认只有四个工具（bash/read/write/edit），没有子 agent、agent team、MCP；一切通过“扩展”增加，扩展可改工具、上下文、hooks、会话管理、命令、UI、模型提供方。
3. 扩展可由 agent 自己写：让它加天气组件，它读文档、写扩展，再 /reload 即生效。社区包目录已覆盖 /goal、MCP 适配、Chrome 访问、ask-user、子 agent、plan mode、dynamic workflow、computer use，甚至“把 Pi 变成 Claude Code/Codex”的包。
4. 例子 Pi hyper：拦截 bash 等工具结果做预处理，只返回必要信息，如 git log 约减少 96% 的输出，其他测试中 token 省 80–90%；这在 Claude Code/Codex 的 pre-tool hook 下难做到。
5. 扩展写法：在 .pi/extensions 放 TypeScript 文件。示例①pi.on(before_agent_start) 往系统提示追加 git 分支/变更摘要；②pi.registerTool 增加读剪贴板工具；③“权限闸门”：用 Haiku 这类小模型根据 permission.md 在每条用户消息前判断放行/拒绝，拒绝则直接跳过 agent。
6. Pi 仓库含五个包：ai（统一 LLM 调用 + OAuth，可接订阅）、agent（agent 循环）、coding-agent（读写改/bash、会话、压缩、扩展、SDK，相当于可定制且可接任意模型的 Claude Code agent SDK）、tui、以及实验性的调度/委派包。
7. 构建产品：本地 agent 可直接用 coding-agent SDK（如 oh-my-pi 增强版，含会话分享二维码）；Web 托管需自行把会话存数据库、让 bash/读写工具在用户专属沙箱里执行（与 Claude Agent SDK 同样要处理）。通过 resource loader 给每个会话加载指定扩展/skills，用 createAgentSession 传入自定义工具。
8. 作者用该 SDK 复刻了“Polsia”式自主经营公司的 agent：11 个 agent + 以任务为核心的编排、持久状态与工具代理，详细教程在 AI Builder Club；其常用扩展放进 skills 仓库。

## 提到的工具/链接
- Pi agent / pi-coding-agent / pi-ai、OpenClaw、oh-my-pi、Pi hyper、dynamic workflow 包、MCP adapter、HubSpot 免费 Claude Code Playbook（赞助）、Haiku、Polsia（字幕写作 “Post AI”，应为该产品）

## 是否值得细看
值得，尤其想定制 harness 或基于 SDK 做 agent 产品的人；前 2 分钟是赞助口播可跳过。“Pi hyper 省 96%”等数字是单一场景示例，需自测。约 18 分钟。
