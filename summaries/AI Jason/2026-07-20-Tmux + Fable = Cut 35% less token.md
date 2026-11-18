# Tmux + Fable = Cut 35% less token

- 视频链接：https://www.youtube.com/watch?v=wCSPgHpcxdc
- 频道：AI Jason
- 发布日期：2026-07-20
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/wCSPgHpcxdc.txt](../../txt/wCSPgHpcxdc.txt)

## 一句话概述
用 Fable 5 做协调者/规划者、Sonnet 5 做执行者可明显省额度；作者演示在 Claude Code 里用 agent team、Codex 插件，以及用 tmux 实现“跨任意编码 agent 的 agent team”，并推荐 Orca 作为带界面的编排方案。

## 核心要点
1. 前沿模型（Fable 5、GPT-5.6 Max）强但贵且慢；Sonnet 5 价格约 Fable 5 的 20%，性能接近当时最强的 Opus 4.8。官方推荐两种搭配：Sonnet 做主执行、必要时请 Fable 当 advisor；或 Fable 做主 agent 并派小模型 worker。
2. Devin 的 Fusion harness 本质是 Claude Code 的 Fable 5 orchestrator + Sonnet 5 worker，宣称效果相当或更好、成本低 35%。其对比结论：orchestrator 方案更优，因为 advisor 要读完整对话历史，成本更高，而缓存 token 只有新输入的约 10%。
3. 关键是 “sidekick”：子 agent 要是持久会话，主 agent 追加反馈时发 follow-up 消息，继承已缓存上下文；普通一次性 sub-agent 再次调用就是全新会话，重复浪费 token。Claude Code 的 agent team + SendMessage 即这种模式，可指定模型。
4. 在 CLAUDE.md 加“委派规则”即可：主 agent 负责设计/规划/架构/微小修改，其余交给 Sonnet 执行者；复杂任务先写“冻结的 spec”到任务文件夹；并声明子 agent 身份，防止嵌套再派 agent。规则文件放在其 AI Builder Club GitHub 仓库。
5. Claude Code 中使用 Codex：安装 Codex 的 Claude Code 插件，提供 codex rescue、review、result、cancel、transfer 等命令；也可通过 resume 对同一 Codex 会话继续发消息。
6. 跨任意 agent 的方案是 tmux：split-window 开新终端，send-keys 输入并回车，capture-pane 读屏；用 tmux wait-for -s/信号让后台命令在子 agent 完成时通知主 agent。
7. 作者封装了 “open agent teams” skill：脚本提供启动会话、发消息、等待、读结果等动作，带 Claude Code/Codex/Grok/Pi/OpenCode 等适配；演示由 Codex 写笑话、Pi 评审、Haiku 查语法并行，且能处理权限确认界面与自我修复。
8. 想要“成品体验”可用 Orca 或 Herd：Orca 自带 orchestration skill（CLI + 界面），子会话并排显示、层级树、可进入子会话继续对话，还有移动端、看板、token 用量统计，开源免费，作者称是近几周的日常主力。（注：该工作目录本身就位于 orca 工作区。）

## 提到的工具/链接
- Fable 5 / Sonnet 5 / Opus 4.8 / GPT-5.6 Max / Gemini CLI / Kimi 等模型、Devin Fusion、Claude Code agent team、Codex plugin for Claude Code、tmux、open agent teams skill 与委派规则（AI Builder Club GitHub）、Orca、Herd、Pi agent

## 是否值得细看
值得。委派规则 + 持久子会话的省钱逻辑清晰，tmux 跨 agent 编排可直接套用。“省 35%”实为 Devin 的数据，非作者实测；Orca 部分有推荐成分。约 15 分钟。
