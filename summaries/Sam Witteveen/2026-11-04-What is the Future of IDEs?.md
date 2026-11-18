# What is the Future of IDEs?

- 视频链接：https://www.youtube.com/watch?v=I5VxMzaBD6s
- 频道：Sam Witteveen
- 发布日期：2026-11-04
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/I5VxMzaBD6s.txt](../../txt/I5VxMzaBD6s.txt)
- 备注：本视频由 JetBrains 赞助（对应其博客文章，非单一产品推广）

## 一句话概述
在 coding agent 时代，IDE 不再是“写代码”的地方，而是“读、查、验、决定能否上线”的地方，因为实现变便宜了，瓶颈已转移到评审和验证。

## 核心要点
1. 立场：IDE 仍然重要，但必须大变；开发者仍需知道代码到底在做什么，不能全部交给 AI。
2. 瓶颈转移：agent 几分钟就能产出改动（常常触及 10–15 个文件），评审耗时远超生成；JetBrains 调研的团队发现引入 agent 后 PR 时间反而上升，Sam 认为这是健康的，评审时间降为零才该担心。
3. 责任归属：如 Google，任何人都能借 agent 提 PR，但必须由工程师签字负责；“让另一个 agent 审查”不能取代理解系统意图的人。
4. IDE 的四个用途：①diff——看 agent 改了什么、文件结构、文档是否到位；②导航——查找引用、实现关系，判断改动是否安全（如是否产生大量数据库调用）；③验证——跑测试、检查、必要时用调试器，确认测试不是“return true”；④文档——审阅 agent 写的文档、约束和“为什么存在”，并反馈给 agent 形成更好的上下文。
5. 技巧：让 agent 生成 HTML 文档和架构图（来自 Anthropic 的人），并引用具体文件名，便于在 IDE 里对照查看；多 agent（Claude Code、Codex、Open Code、自定义 harness、开源模型）改同一代码库时尤其需要。
6. IDE 正变成运行 agent 的地方：GitHub Copilot 较早做了 agent 面板；Sam 试过 cmux、Herd、T3 Code，JetBrains Air 也支持在 IDE 中编排多个 agent；关键是能从高层概览快速下钻到底层代码。
7. IDE 智能对 agent 也有用：只会 grep 的 agent 近乎“盲人摸象”，借助 IDE 的语义搜索等能力可提高准确度并节省 token；若订阅制 token 额度收紧，这点会更重要。
8. 结论：写代码变便宜，验证没有；IDE 的价值在于帮你判断是否发布。

## 提到的工具/链接
- JetBrains IDEs / JetBrains Air、IntelliJ IDEA、GitHub Copilot、Claude Code、Codex、Open Code、cmux、Herd、T3 Code；JetBrains 博客文章链接在描述区

## 是否值得细看
一般。偏观点性和赞助内容，干货集中在“评审是新瓶颈”及 IDE 的四个用途，读一遍要点即可，不必看完整视频。
