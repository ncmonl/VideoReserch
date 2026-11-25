# Ship your first Managed Agent

- 视频链接：https://www.youtube.com/watch?v=19HDQ9HppOA
- 频道：Claude
- 发布日期：2026-05-26
- 字幕：YouTube 原语言英文字幕（en-orig），经 yt-dlp 下载
- 文字稿：[txt/19HDQ9HppOA.txt](../../txt/19HDQ9HppOA.txt)

## 一句话概述
Anthropic Applied AI 团队的 Isabella He 在 Code with Claude London 上做的动手 workshop：先讲 Claude Managed Agents 的架构（服务端 agent loop、"大脑与双手"解耦），再用 Agent / Environment / Session / 事件流 / 本地自定义工具等几个原语，一步步搭出一个能排查线上故障的 SRE 事故响应 Agent，最后介绍 subagents、memory（dreaming）、outcomes、vaults 等进阶功能。

## 核心要点

### 1. 为什么需要 Managed Agents：三代演进
- **Messages API（2023）**：只有 tokens in / tokens out，上下文管理、agent loop、compaction 等原语都要开发者自己实现。模型变强、任务变复杂后，这些原语越来越难做。
- **Agent SDK**：以编程方式调用 Claude Code 的 harness，能力强，但托管、扩缩容和容器安全仍要自己负责。
- **Claude Managed Agents**：Anthropic 托管 harness、沙箱、可观测性、工具运行时和基础设施，开发者只需关注任务、Agent 配置和自定义工具逻辑。官方称客户上线速度快 10–15 倍。
- **harness 应跟着模型演进**：Sonnet 4.5 有"context anxiety"（上下文还有余量就急着收尾），团队在 harness 里做了缓解；Opus 4.5 出来后这个行为消失，那些缓解措施就白做了。维护 harness 很费力，所以交给 Anthropic 处理 compaction、缓存这类问题。

### 2. 三个核心资源
- **Agent（大脑）**：人设和能力，包括模型、系统提示词、工具、MCP servers、skills。
- **Environment（双手）**：Agent 执行动作的容器或空间。
- **Session**：把一个 Agent 和一个 Environment 绑在一起，向用户流式推送事件。
- **agent loop 跑在服务端**：合上电脑或强制刷新页面，会话都不丢，持久性和可靠性不用开发者操心。

### 3. 关键设计：agent loop 与工具执行解耦
- 传统 harness（例如 Claude Code）把 agent loop 和工具执行放在同一个容器里，适合需要直接操作文件系统的场景。
- 解耦后的好处：
  - **安全**：Agent 无法直接拿到明文凭证，沙箱边界更清楚。
  - **延迟**：不必为每个 session 预先启动容器，P95 首 token 时间（TTFT）降低 90% 以上。
  - **可靠**：容器挂了只需重启容器，不用重启整个 agent loop。

### 4. 动手 workshop：搭一个 SRE 事故响应 Agent
场景：模拟凌晨 3 点被 on-call 叫醒处理线上故障，交给 Agent 查 metrics、日志和部署记录。项目用 Streamlit 做前端（`streamlit run app.py`），讲者把 `agent_complete` 里的代码逐段复制到 `agent.py`。大致步骤如下：

1. **定义 Agent**：模型用 Claude Opus 4.7，系统提示词很短（"你是 SRE agent，负责排查事故"），工具包括 get metrics、get recent deploys、get diff、拉取日志等。原则是给 Agent 和人类工程师同样的工具。
2. **定义 Environment**：运行在 Anthropic cloud，网络设为不受限。networking 是一个 allow list，可以收紧到只允许访问特定站点。
   - 新发布：**自带容器/算力（bring your own compute）**，工具可以在你自己的基础设施里执行。
   - 新发布：**Claude MCP tunnels**，可以在私有网络里运行 MCP server。
3. **挂载数据**：用 Files API 上传 metrics 和日志，Agent 可以写代码处理这些文件。讲者强调上下文工程是开发者花时间最多的地方，给的数据越充分，Agent 越强。
4. **创建 Session**：传入 agent ID、environment ID 和 resources（挂载的日志文件）。
5. **流式事件**：Session 里交互的单位是**事件**而不是 token，包括用户消息、工具调用、Agent 回复等。事件既能实时推给用户，也会进可观测性控制台。
6. **接入本地工具**：Agent 定义已经在服务端生效，但工具调用要由本地代码响应。不接的话 Agent 只能聊天，没法调用 get metrics。
7. **删除会话**：从安全角度主动管理数据，删除后相关日志也会一并清除。

**运行结果**：Agent 在沙箱里跑 bash 分析日志，调用 get recent deploys 和 metrics，发现 P99 延迟比基线高 10 倍。根因是**数据库连接池耗尽**，由 Alice 一次重构 order summary builder 的提交引入了有问题的查询。Agent 还排除了其他可能原因，并给出修复建议。
- 进一步的方向：给 Agent 加一个 runbook skill，让它参考过往 runbook 和事后复盘；再接上 Claude Code，让它直接改代码、提 PR，人只负责监督。
- 本地 JSON 模拟的工具可以用同一套 wire protocol 换成 Datadog 等真实生产系统。

### 5. 会话状态与持久化
- 强制刷新页面后，会话列表和历史全部保留，不需要自己建数据库。
- Session 状态：**idle → running**，需要重试时进入 **rescheduling**，失败则 **terminated**。idle 的会话可以随时继续对话。
- 可以通过 **webhook** 让外部事件唤醒或恢复会话，事件驱动的 Agent 很容易组合出来。

### 6. 进阶功能（开箱即用）
- **Subagents / 多 Agent**：编排 Agent 把任务分派给子 Agent，每个子 Agent 有自己的上下文窗口，能并行，也减轻主 Agent 的上下文压力。
- **Memory + Dreaming**：Agent 回看自己的记忆日志，决定保留什么、怎样整理，从而记住用户偏好和纠正，实现自我改进（同场活动有专门的 dreaming 讲座）。
- **Outcomes**：为任务定义评分标准（rubric），Agent 围绕目标结果自己决定调用哪些工具，而不是只执行调用。
- **Vaults**：凭证加密存放在独立端点，可以按用户、按会话管理，不用自建密钥存储。这依赖于前面讲的"大脑与双手"解耦架构。
- 其他：webhooks、细粒度权限策略、新的 MCP server 管控、Console 里的 Agent Builder 和可观测性面板。

## 提到的工具/链接
- Claude Managed Agents（Agent / Environment / Session 三个资源，Files API）
- Claude Agent SDK、Claude Code、Messages API
- Claude Opus 4.7（demo 用的模型）；Sonnet 4.5 / Opus 4.5（context anxiety 的例子）
- Bring your own compute / 自带容器、Claude MCP tunnels（Code with Claude London 期间发布）
- Streamlit（demo 前端）、Datadog（生产环境中替换本地工具数据源的例子）
- workshop 仓库中的 `ship your first managed agent` 目录（视频里只在幻灯片上显示 URL，字幕和简介都没给出具体链接）
