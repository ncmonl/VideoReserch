# Tiny Software Factories: Agentic Engineering DONE WRONG

- 视频链接：https://www.youtube.com/watch?v=1v7ldJiyH-Y
- 频道：IndyDevDan
- 发布日期：2026-11-02
- 字幕：YouTube 原语言英文字幕（en-orig）
- 文字稿：[txt/1v7ldJiyH-Y.txt](../../txt/1v7ldJiyH-Y.txt)

## 一句话概述
Tiny Software Factories 第一课：介绍"微型软件工厂"（一个为单一问题服务、带主动式 agent、在 durable 环境中 24 小时运行、让人处于 near-loop 的小系统），并逐个演示空工厂模板的基础特性。

## 核心要点
- **定位**：这门课是"故意用不规范做法换速度"的压缩版 near-loop agentic engineering（作者称是快速止痛，不是长期方案）；更高杠杆的 out-loop 内容放在另一门课（IA3）。
- **定义**：为解决一个具体问题而建、含主动式 agent、持续运行于 durable 环境、人处于 near-loop 的软件工厂。主动式 agent = durable agent + 触发器 + 沙箱。
- **价值**：你不再卡在 loop 里，而是通过反馈、决策、审批形成数据飞轮；一个 meta skill 加一条命令就能把工厂挂到代码库旁，几分钟内从零跑起来；设计上可扩展，可全面定制。
- **空工厂特性**：右侧常驻 durable agent、左侧页面列表、中间 focus 区（markdown 页面/artifact）。演示让 agent 生成 Python/TypeScript/Rust 的嵌套页面。
- **Agent access parity**：UI 里每个控件都有对应 agent 工具；agent 能列出页面工具、禁用编码工具、调高思考级别，即对自身做"反射"式修改（提醒这个能力有风险需控制）。
- **Core four 可控**：设置里能看到并改 Context（200K 自动 compact、500K 强制 compact）、Model（分档位、思考级别）、Prompt、Tools；harness 由 factory、coding tools、page、image generation、factory controls 等切片组合。
- **可定制 DX/UX**：主题、导航栏、热键、动画都可让 agent 直接改；cron prompts 是按计划运行的 prompt（名称+计划+prompt），演示每隔一分钟自动给各语言页面补一个新概念，刷新或关闭浏览器也继续运行。

## 提到的工具/链接
- Tiny Software Factories 课程 / TSF 模板；feature map（effort / value / skill 三维）
- 同样依赖 durable agent、cron、图片生成 harness；链接字幕中未给出

**是否值得细看**：一般偏低。字幕在 cron 部分中断，后续内容未包含；主要是课程入门演示，了解 TSF 概念即可，不必逐段看。
