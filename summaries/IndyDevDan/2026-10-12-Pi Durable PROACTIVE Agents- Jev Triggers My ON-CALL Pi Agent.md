# Pi Durable PROACTIVE Agents: Jev Triggers My ON-CALL Pi Agent

- 视频链接：https://www.youtube.com/watch?v=DNDYYHsypZg
- 频道：IndyDevDan
- 发布日期：2026-10-12
- 字幕：YouTube 原语言英文字幕（en-orig）
- 文字稿：[txt/DNDYYHsypZg.txt](../../txt/DNDYYHsypZg.txt)

## 一句话概述
介绍 Pi coding agent 作者发布的实验性 Pi Durable（持久化 agent），演示 Jev 分类日志触发主动式值班 agent，以及跨设备的 durable agent 网络、共享状态、任务、热切换工具与扩展。

## 核心要点
- **什么是 durable agent**：agent 与客户端解耦，能跨崩溃、重启、关电脑持续存在；可通过浏览器、TUI、curl 等多个客户端连接同一个 agent，结构为 设备→工作区→agent。
- **主动式事故响应演示**：模拟的市场应用事件流由 Jev 逐条分类，发现事故（checkout API 优惠计算中的空值 `!` 误用）后触发 Pi durable agent 走 检测→调查→根因→修复→待审；人在浏览器里审核 diff 后批准部署，部署工具只允许调用一次（不可重放）。约 6000 条事件花费 16 美分。
- **共享应用状态**：同一设备上所有 agent 会话共享一个持久化 JSON 状态对象，有 read/update state 工具，多个 agent 可协作。
- **Tasks（持久任务）**：可重复、分阶段、可从失败阶段续跑的任务，可纯代码也可带子 agent；演示了需要人工审批的 release check（human near the loop）和循环的 change watch。
- **运行中热切换**：每次模型调用与工具执行都是 task，可以在会话中途切到只读模式并换工具集；agent 会察觉工具变化并自我纠正。
- **扩展与其他能力**：后台自动 compact（可设标记位）、fork 会话、handoff 命令；演示启用 "fix smartass Opus" 系统提示扩展和 Jev damage control（`rm -rf` 被判 0.99 不可逆并拦截，切到 dangerous mode 可放行）。
- **为什么要用 durable agent**：主动式 agent、多客户端、多人协作、长时运行、human near the loop。作者之后的产品类工作默认使用 durable agent（如客服聊天机器人可恢复会话）。
- **自主性与注意事项**：强调要自己掌握 agent 与 harness，不要全靠租用；Pi Durable 目前仍是实验性，作者暂不用于生产，等待稳定版。

## 提到的工具/链接
- Pi coding agent / Pi Durable（Mario、Armin、Rendell 的文档与博客）；Jev；exe.dev 云沙箱；Claude Sonnet 5.5；`just` 命令集
- 提到 Anthropic/OpenAI 的类似产品（dots、Claude 经 Slack 等）也基于 durable agent 原语
- 描述区有 Pi Durable 网络 demo 与主动式 agent demo；Phase 3 产品预注册

**是否值得细看**：值得，尤其是想自建长时运行/主动式 agent 的人。重点看事故响应演示、共享状态、tasks 与工具热切换。时长较长，且含部分产品推广。
