# Lessons from building agents on the Claude Platform

- 视频链接：https://www.youtube.com/watch?v=8Aoq6mJeAXI
- 频道：Claude
- 发布日期：2026-11-24
- 字幕：YouTube 原语言英文字幕（en-orig），经 yt-dlp 下载
- 文字稿：[txt/8Aoq6mJeAXI.txt](../../txt/8Aoq6mJeAXI.txt)

## 一句话概述
Managed Agents 的 PM Jess Yan、工程师 Michael Cohen 和 Claude Platform 的 Lance Martin 对谈：Anthropic 内部把同一套 Agent 基础设施重建了三次才做成产品。他们讲了跟上模型迭代与控制成本、让 Claude 在运行时自己编排多 Agent 工作流（flows）、"大脑与双手"解耦架构的来由，以及用 dreaming 离线整理 Agent 记忆的做法。

## 核心要点

### 1. 为什么要做 Managed Agents（0:20）
- Managed Agents 是一套开发者 API 和界面，在原始 token 之上直接提供可定制的 Agent 能力。
- Anthropic 内部先为提升自身效率做了一版，接着为 Claude 应用从零又做了一版，然后又做了第三版。团队意识到在重复造轮子，同时发现外部客户也卡在同一个地方：手里有 Messages API、Claude Code、Agent SDK，却没法大规模地、连续几小时地跑 Agent。
- "Agent 本质就是一个 while 循环"，但原语是随着模型变强自然长出来的：
  - Claude 擅长用终端、跑 bash、改文件，所以要有**沙箱**。
  - 可复用的流程很有价值，所以要有 **skills**。
  - 规模化之后，又需要沙箱安全和 MCP 凭证不泄露等基础设施。
- 过去跟上前沿模型的维护成本都压在开发者身上，平台要把这部分抽象掉。

### 2. 跟上模型与控制成本（1:50）
- 平台内置 prompt caching 等优化。
- 常见路径：开发阶段全程用最强模型，规模化以后改成**多 Agent 编排**，由最强模型当协调者，把子任务派给更便宜的基础模型。
- 长时间运行的异步任务越来越多，**预算和成本优化**会作为内置原语来做。

### 3. 动态工作流与多 Agent harness（4:50）
- 多个 Agent 协作能明显提高任务完成率。
- 第一版比较简单：一个协调者和若干长期存活的 Agent 互相发消息，通信方式很基础。
- 规模化场景需要更复杂的编排，包括分支逻辑、让 Agent 跑循环、并行搜集信息再汇总成一个结果（map-reduce）。
- **Flows（动态工作流）**：平台不规定固定的编排方式，而是让 Claude 在运行时**自己写代码**，把多个 Agent 和它们的结果串起来。在需要长程思考的前沿任务上效果很好。
- 以后希望用户也能自己定义工作流交给平台运行，并针对特定 harness 持续优化（hill climb）。
- **Outcomes 和多 Agent 编排其实是一回事**：outcome 让 Claude 对照"什么算好"反复迭代，迭代的对象除了 prompt，也可以是 harness 本身。Flows 让 harness 变成 Claude 可以在循环中调整的对象，包括让 Claude 自己决定每个子 Agent 用什么模型，这也有助于控制成本。

### 4. 大脑与双手解耦（8:10）
- 原语之间不强耦合，一个 session 可以完全不用沙箱、MCP 或 skills，只挑需要的部分来用，团队上新功能也因此更快。
- **第一版**直接把 harness 塞进沙箱容器，又慢又不可靠。容器本来是短生命周期的，却被逼着连续跑几个小时；如果没有把状态 checkpoint 到数据库，容器一挂整个 session 就没了。
- 改进思路是 **"infrastructure as cattle, not pets"**（基础设施要当牲口养，别当宠物供着）：沙箱崩了或闲置被回收，就从 checkpoint 低成本地恢复一个新实例。这样 Claude 能继续工作、联网、使用其他原语，不再被某一个沙箱绑住。

### 5. 客户案例（10:30）
- 客户看重原语通用，能快速上线、快速试验。例如用沙箱为自己的客户隔离运行代码做应用分析，有的用 memory，有的用 outcomes。
- 一家法律科技创业公司把 Managed Agents 开放给全体员工，非开发者也很快成了 builder，几小时内人人都有了按自己工作流定制的"幕僚长" Agent。
- 由此得出的观点：企业推不动员工用 AI，往往是因为**给员工的界面不对**。Agent 要去员工所在的地方，平台也要尽量简单易懂地教会大家。

### 6. 记忆与 Dreaming（12:15）
- 难点：Agent 在执行任务时会把自认为重要的东西**贪心地**写进记忆，不同任务写下的记忆之间互不对齐，也不和旧记忆去冲突。如果只有写入（encoding）这一步，记忆库会变得越来越不连贯。
- 他们引用了克尔凯郭尔的话："生活只能向后理解，却必须向前过。"
- 做法类比人脑做梦时整合白天的记忆：运行时由 Agent 把记忆写进文件存储；另有一个**离线、独立运行的 dreaming 过程**，对照**历史 session 日志**和记忆库，对记忆去冲突、合并、纠错。
- **Pokémon 实验**（Lance）：没有 dreaming 时，Claude 记错某个地点后会被这条错误记忆"锁死"，每次都在同一处掉进陷阱，游戏进度停滞。开启 dreaming 后，它能比对日志修正这条记忆，稳定越过卡点。实验里 dreaming 由 cron 每隔若干轮离线触发。
- 平台设计有前瞻性：memory 一开始就做了**版本管理和审计记录**，默认记忆会随时间演化，所以后来加 dreaming（一种"主动触发的演化"）时很自然就接上了。
- 状态：Managed Agents 和 dynamic workflows 处于 beta，dreaming 是 research preview。

## 提到的工具/链接
- Claude Managed Agents：sandbox、skills、MCP、outcomes、memory（file store）、Dreaming API、flows / dynamic workflows
- Messages API、Claude Code、Agent SDK
- Claude Plays Pokemon（记忆实验场景）
- Claude Platform：https://claude.com/platform/api
- ClaudeDevs（X 账号）：https://x.com/ClaudeDevs
