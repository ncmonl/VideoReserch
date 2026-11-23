# ELITE Agentic Engineers Are LEAVING THE LOOP... Here’s why

- 视频链接：https://www.youtube.com/watch?v=52JX83rGPLc
- 频道：IndyDevDan
- 发布日期：2026-10-26
- 字幕：YouTube 原语言英文字幕（en-orig）
- 文字稿：[txt/52JX83rGPLc.txt](../../txt/52JX83rGPLc.txt)

## 一句话概述
作者提出从 in-loop（你写 prompt）到 near-loop（你点击审批）再到 out-loop（cron 自动运行）的演进框架，并展示三个自己正在运行的 near-loop 主动式 agent，同时预告其 Phase 3 产品。

## 核心要点
- **三种状态**：in loop = prompt，near loop = click（响应/审批/反馈），out loop = cron。衡量 agentic engineering 水平的标准是你有多少系统不需要你在场。
- **你是瓶颈**：作者称 80% 以上的工作在有合适系统时可以不靠人运行；关键不是更强的模型，而是让合适的信息触发 agent，而不是靠你来触发。
- **近环系统的三要素**：durable agent（扛得住崩溃、重启、合上电脑）、沙箱（独立算力，始终在线）、触发器 API（cron、日志事件、工单、拖拽图片、其他 CLI agent）。durable agent + 触发器 + 沙箱 = 主动式 agent："先为你工作，再等你"。
- **案例一：值班事故响应 agent**：事件流由 Jev 分类，触发 agent 走 检测→调查→根因→修复→待审，你只负责审核并点部署。
- **案例二：Durable 新闻 agent**：已在 Mac mini 上持续运行约一周半，用 Jev 过滤噪音、归一化信息，作者用点赞给它反馈，形成数据飞轮。
- **案例三：Jev UI replicator**：拖入设计稿，agent 在云沙箱里循环"修复→构建→截图→Jev 比对"直到相似度达标（演示中 Astra 达到 86.1% 匹配，约 30 分钟迭代）。
- **核心四要素**：Context / Model / Prompt / Tools（harness）。作者认为单一默认配置的 agent 优势已饱和，harness engineering 与专用化才是新杠杆，并推荐 Pi；同时强调要理解 tokenomics（订阅补贴不会永远存在）。
- **成功指标**：此刻有多少 agent 在为你做有用的工作。作者称 vibe coding 是"不知道系统做什么"，agentic engineering 是"对系统了解到不用看"。后半段预告 Phase 3（out-loop agentic engineering）产品，预售将至。

## 提到的工具/链接
- Pi coding agent / Pi durable；Jev；exe.dev 沙箱；Mac mini；Opus 5.5、Astra、DeepSeek
- 上周的 durable 新闻 agent 视频；Phase 2 课程 Tactical Agentic Coding；Phase 3 产品预注册（描述区）

**是否值得细看**：概念性内容为主，前半段的 in/near/out loop 框架值得一看；后半段含较多产品推广。具体实现看 Pi Durable 那期更有用。
